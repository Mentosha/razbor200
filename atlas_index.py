"""Поиск в опубликованном медиа-атласе. Работает без сети и внешних пакетов."""
import argparse
import copy
import gzip
import hashlib
import json
import os
import re
import stat
import sys
import unicodedata
from collections import Counter
from pathlib import Path, PurePosixPath


class AssetNotFound(KeyError):
    """Запрошенная запись или её разрешённый локальный файл недоступны."""


MIME = {".jpg":"image/jpeg",".jpeg":"image/jpeg",".png":"image/png",".webp":"image/webp",
        ".webm":"video/webm",".mp4":"video/mp4",".mp3":"audio/mpeg",".opus":"audio/ogg"}
MEDIA_DIRS = {"observed","replay-scenes","atlas-media","published-scenes","review-scenes",
              "examples","gallery","studio-media","rig-previews"}
CLOCK = {
    "replay-opening":"Интервал захвата от открытия окна этого повтора. Приблизительный ориентир для видео, не PTS.",
    "demo-opening":"Интервал захвата от открытия этого демосеанса. Приблизительный ориентир для видео, не PTS.",
    "repeat-opening":"Интервал захвата от открытия этого повторного демосеанса. Приблизительный ориентир для видео, не PTS.",
}


def asset_id(relative):
    return hashlib.sha256(relative.encode("utf-8")).hexdigest()[:20]


def allowed_path(relative):
    if not isinstance(relative,str) or not relative or any(ord(c)<32 or c in "\\:%" for c in relative):
        return False
    parts=relative.split("/")
    return (len(parts)>=3 and parts[0]=="references" and parts[1] in MEDIA_DIRS
            and all(part not in {"",".",".."} for part in parts) and PurePosixPath(relative).suffix.lower() in MIME)


def linklike(st):
    return stat.S_ISLNK(st.st_mode) or bool(getattr(st,"st_file_attributes",0)&getattr(stat,"FILE_ATTRIBUTE_REPARSE_POINT",1024))


def magic_matches(suffix,b):
    if suffix in (".jpg",".jpeg"): return b.startswith(b"\xff\xd8\xff")
    if suffix==".png": return b.startswith(b"\x89PNG\r\n\x1a\n")
    if suffix==".webp": return b[:4]==b"RIFF" and b[8:12]==b"WEBP"
    if suffix==".mp4": return b[4:8]==b"ftyp"
    if suffix==".webm": return b.startswith(b"\x1aE\xdf\xa3")
    if suffix==".opus": return b.startswith(b"OggS") and b"OpusHead" in b
    if suffix==".mp3": return b.startswith(b"ID3") or len(b)>1 and b[0]==255 and b[1]&224==224
    return False


def norm(value):
    return " ".join(re.findall(r"[^\W_]+",unicodedata.normalize("NFKC",str(value or "")).casefold().replace("ё","е"),re.UNICODE))


def token_matches(query,words):
    return any(w==query or len(query)>=4 and (w.startswith(query) or
               re.search("[а-я]",query) and len(w)>=4 and w.startswith(query[:max(4,len(query)-2)])) for w in words)


KEYWORDS = (
  ("бонус фриспины free spins bonus",("бонус","фрисп","бесплатн","free spin","freespin","bonus")),
  ("выигрыш выплата сумма win payout",("выигрыш","выплат","сумм","win","начисл","платеж")),
  ("маскот персонаж герой mascot character",("маскот","персонаж","герой","героин","character","mascot")),
  ("покупка меню buy shop",("покупк","покупа","меню","buy","shop")),
  ("фон задник background idle ожидание",("задн","фон","idle","до ввода")),
  ("звук аудио audio sound",("аудио","звук","audio","sound")),
  ("барабаны вращение спин reels spin",("барабан","вращен","спин","reel","spin")),
)
GAME_ALIASES={"phoenix-1000":"феникс 1000","snake-temple":"змеиный храм храм змеи снейк темпл"}
KIND_WORDS={"image":"изображение кадр скриншот фото image screenshot",
            "video":"видео запись видеозапись ролик video","audio":"аудио звук музыка audio sound"}
STOP={"из","в","во","у","с","на","из","и","the","of","a","and"}


class AtlasIndex:
    """AtlasIndex(папка_атласа) или AtlasIndex(путь_к_scenes.json.gz)."""
    def __init__(self, atlas_root=None, *, manifest=None):
        here=Path(__file__).resolve().parent
        location=Path(atlas_root) if atlas_root is not None else here
        self.root=None
        if location.is_file():
            path=location
        elif location.is_dir():
            if (location/"references"/"catalog-data.js").is_file() and (location/"Каталог.html").is_file():
                self.root=location.resolve(strict=True)
            path=Path(manifest) if manifest else location/"scenes.json.gz"
            if not path.is_file() and self.root:path=here/"scenes.json.gz"
        else: raise FileNotFoundError("Не найдена папка атласа или scenes.json.gz")
        if manifest:path=Path(manifest)
        if path.name!="scenes.json.gz" or not path.is_file():
            raise FileNotFoundError("Рядом со скриптом нужен опубликованный scenes.json.gz")
        with gzip.open(path,"rt",encoding="utf8") as file:
            data=json.load(file)
        if data.get("schema")!=1: raise ValueError("Неподдерживаемая версия индекса")
        self._data=data
        if self.root:
            cat=self.root/"references/catalog-data.js"
            if any(linklike(p.lstat()) for p in (cat.parent,cat)) or not cat.resolve(strict=True).is_relative_to(self.root):
                raise ValueError("Каталог должен быть обычным файлом в папке атласа")
            if hashlib.sha256(cat.read_bytes()).hexdigest()!=data["catalog_sha256"]:
                raise ValueError("Версия каталога отличается от scenes.json.gz")
        self._assets=data["assets"];self._games=data["games"];self._scenes=data["scenes"]
        self._by_id={};self._games_by_key={};self._game_words=[];self._lookups=[]
        self._counts=[Counter() for g in self._games]
        self._scene_words=[]
        for title,ev,src,tags in self._scenes:
            label=norm(" ".join([title,ev,*tags]))
            extra=" ".join(expansion for expansion,keys in KEYWORDS if any(k in label for k in keys))
            self._scene_words.append(label+" "+extra)
        for i,g in enumerate(self._games):
            aliases=GAME_ALIASES.get(g["slug"].rsplit("/",1)[-1],"")
            words=norm(" ".join([g["name"],g["studio"],g["slug"],aliases]))
            self._game_words.append(words)
            for name in (g["slug"],g["name"],g["rank"] if g["rank"] else None):
                if name is not None:self._games_by_key.setdefault(norm(name),[]).append(i)
        for idx,a in enumerate(self._assets):
            key,rel,size,game,scene_refs,video,window=a
            if not allowed_path(rel) or asset_id(rel)!=key or key in self._by_id:
                raise ValueError("Некорректный или дублированный идентификатор медиа")
            if not scene_refs or not 0<=game<len(self._games) or int(size)<=0:
                raise ValueError("Неполная запись медиа")
            self._by_id[key]=idx
            kind=self._kind(rel);self._counts[game][kind]+=1
            label=" ".join(self._scene_words[sn]+" "+norm(caption) for sn,caption in scene_refs)
            self._lookups.append(frozenset((self._game_words[game]+" "+label+" "+KIND_WORDS[kind]).split()))

    @staticmethod
    def _kind(rel):return MIME[PurePosixPath(rel).suffix.lower()].split("/",1)[0]

    def _asset_no(self,key):
        if not isinstance(key,str) or key not in self._by_id:raise AssetNotFound("Неизвестный идентификатор медиа")
        return self._by_id[key]

    def _game_result(self,i):
        result=dict(self._games[i]);result["kinds"]=dict(self._counts[i]);result["asset_count"]=sum(self._counts[i].values())
        return result

    def game(self,slug):
        choices=self._games_by_key.get(norm(slug),[])
        if len(choices)!=1:raise AssetNotFound("Название не найдено или принадлежит нескольким студиям. Используйте slug.")
        return self._game_result(choices[0])

    def games(self,query="",*,limit=20,offset=0):
        terms=norm(query).split()
        found=[i for i,g in enumerate(self._games) if g["rank"] and all(token_matches(t,self._game_words[i].split()) for t in terms)]
        return [self._game_result(i) for i in self._slice(found,limit,offset)]

    @staticmethod
    def _slice(values,limit,offset):
        if isinstance(limit,bool) or isinstance(offset,bool) or not isinstance(limit,int) or not isinstance(offset,int) or offset<0 or limit<0:
            raise ValueError("limit и offset должны быть неотрицательными целыми числами")
        return values[offset:offset+min(limit,500)]

    def get(self,asset_id):
        return self._public(self._asset_no(asset_id))

    def _public(self,i,chosen=None):
        key,rel,size,gi,refs,video,window=self._assets[i]
        g=self._games[gi]
        scenes=[]
        for n,label in refs:
            title,evidence,src,tags=self._scenes[n]
            scenes.append(dict(title=title,evidence=evidence,source_url=src or None,label=label,tags=list(tags)))
        first=scenes[chosen or 0]
        result=dict(id=key,relative_path=rel,kind=self._kind(rel),mime=MIME[PurePosixPath(rel).suffix.lower()],size=size,
                    name=g["name"],studio=g["studio"],slug=g["slug"],rank=g["rank"],global_rank=g["global_rank"],
                    scope=g["scope"],profile_url=g["source_url"],scene=first["title"],evidence=first["evidence"],
                    source_url=first["source_url"],label=first["label"],scenes=scenes)
        if video is not None:
            result["video_id"]=self._assets[video][0]
            result["video_relation"]="Кадр из того же записанного сеанса."
        if window:
            result.update(time_start=window[0]/1000,time_end=window[1]/1000,
                          time_basis=CLOCK[window[2]],time_basis_code=window[2],time_exact=False)
        if g["global_rank"]==97 and rel.startswith("references/observed/097/"):
            result["identity_note"]="По адресу профиля Deadwood клиент показывает название DEADSHOT. Идентичность сцены Deadwood не подтверждена."
        return result

    def search(self,query="",*,game=None,kind=None,limit=20,offset=0):
        if kind is not None and kind not in KIND_WORDS:raise ValueError("kind: image, video или audio")
        game_filter=None
        if game is not None:
            k=norm(game)
            game_filter=set(self._games_by_key.get(k,[]))
            if not game_filter:
                terms=k.split()
                game_filter={i for i,s in enumerate(self._game_words) if terms and all(token_matches(t,s.split()) for t in terms)}
        terms=[t for t in norm(query).split() if t not in STOP][:25]
        matched=[]
        for i,(key,rel,size,gi,refs,vid,win) in enumerate(self._assets):
            if game_filter is not None and gi not in game_filter or kind and self._kind(rel)!=kind:continue
            words=self._lookups[i]
            if not all(token_matches(t,words) for t in terms):continue
            specific=[t for t in terms if not token_matches(t,self._game_words[gi].split())]
            best_score=-1;best=0
            for ri,(sn,lab) in enumerate(refs):
                title=norm(self._scenes[sn][0]).split()
                scene_words=self._scene_words[sn].split()
                sc=sum(5*token_matches(t,title)+2*token_matches(t,scene_words) for t in specific)
                if sc>best_score:best_score,best=sc,ri
            title,ev,_,_=self._scenes[refs[best][0]]
            priority=2 if title.startswith(("Архивный файл","Медиафайл","Кадры контрольного сеанса","Раскадровка записи","Запись экрана официального","После команды спина")) else 0
            if self._games[gi]["scope"]!="ranking":priority+=3
            matched.append((-best_score,priority,self._games[gi]["rank"] or 999,rel,i,best))
        matched.sort()
        return [self._public(i,best) for _,_,_,_,i,best in self._slice(matched,limit,offset)]

    def info(self):
        return copy.deepcopy(self._data["info"])

    def _safe_components(self,relative):
        if self.root is None:raise AssetNotFound("Индекс автономный. Файл доступен в пакете медиа по его идентификатору.")
        p=self.root
        try:
            for part in relative.split("/"):
                p=p/part
                if linklike(p.lstat()):raise AssetNotFound("Ссылка или точка повторной обработки исключена")
            if not p.resolve(strict=True).is_relative_to(self.root) or not p.is_file():raise AssetNotFound("Файл отсутствует в атласе")
        except OSError as exc:raise AssetNotFound("Файл отсутствует в атласе") from exc
        return p

    def open_asset(self,asset_id):
        """Открывает только неизменный по размеру файл из манифеста. Вызывающий закрывает поток."""
        _,rel,size,*_=self._assets[self._asset_no(asset_id)]
        p=self._safe_components(rel)
        try:
            if os.open in getattr(os,"supports_dir_fd",set()) and hasattr(os,"O_NOFOLLOW"):
                flags=os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW
                directory=os.open(self.root,flags)
                try:
                    parts=rel.split("/")
                    for part in parts[:-1]:
                        nxt=os.open(part,flags,dir_fd=directory);os.close(directory);directory=nxt
                    fd=os.open(parts[-1],os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=directory)
                finally:os.close(directory)
                stream=os.fdopen(fd,"rb")
            else:
                stream=p.open("rb")
            try:
                st=os.fstat(stream.fileno())
                if (not stat.S_ISREG(st.st_mode) or st.st_size!=size or not os.path.samestat(p.stat(),st)
                        or not magic_matches(p.suffix.lower(),stream.read(128))):
                    raise AssetNotFound("Содержимое или размер файла не совпадают с опубликованным форматом")
                stream.seek(0)
                return stream
            except BaseException:
                stream.close()
                raise
        except OSError as exc:raise AssetNotFound("Не удалось открыть опубликованный файл") from exc

    def resolve(self,asset_id):
        """Путь для локального декодера на неизменяемом томе. Для чтения байтов используйте open_asset."""
        with self.open_asset(asset_id):pass
        return self._safe_components(self._assets[self._asset_no(asset_id)][1])


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--atlas",help="Папка атласа или путь к scenes.json.gz; по умолчанию рядом со скриптом.")
    commands=parser.add_subparsers(dest="action",required=True)
    for name in ("search","games"):
        p=commands.add_parser(name);p.add_argument("query",nargs="*",help="Слова названия и сцены")
        p.add_argument("--limit",type=int,default=10);p.add_argument("--offset",type=int,default=0)
        if name=="search":
            p.add_argument("--game");p.add_argument("--kind",choices=sorted(KIND_WORDS))
    for name in ("get","game"):commands.add_parser(name).add_argument("key")
    commands.add_parser("info")
    args=parser.parse_args(argv)
    try:
        idx=AtlasIndex(args.atlas)
        if args.action=="search":result=idx.search(" ".join(args.query),game=args.game,kind=args.kind,limit=args.limit,offset=args.offset)
        elif args.action=="games":result=idx.games(" ".join(args.query),limit=args.limit,offset=args.offset)
        elif args.action=="get":result=idx.get(args.key)
        elif args.action=="game":result=idx.game(args.key)
        else:result=idx.info()
        if hasattr(sys.stdout,"reconfigure"):sys.stdout.reconfigure(encoding="utf8")
        print(json.dumps(result,ensure_ascii=False,indent=2))
    except (OSError,ValueError,AssetNotFound) as exc:parser.exit(2,str(exc)+"\n")


if __name__=="__main__":main()
