"""Resolve immutable atlas IDs and fetch exactly one GitHub Release asset."""
import hashlib
import json
import os
import re
import tempfile
import urllib.request
import zipfile
from pathlib import Path, PurePosixPath
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "catalog" / "release.json"
ID = re.compile(r"[0-9a-f]{20}")
REPO = re.compile(r"[\w.-]+/[\w.-]+", re.ASCII)


def ident(relative):
    return hashlib.sha256(relative.encode("utf-8")).hexdigest()[:20]


def kind(relative):
    ext = PurePosixPath(relative).suffix.lower()
    if ext in {".jpg",".jpeg",".png",".webp"}: return "image"
    if ext in {".mp4",".webm"}: return "video"
    if ext in {".mp3",".ogg",".opus",".wav"}: return "audio"
    return "document"


def copy_checked(source, dest, length, digest):
    h=hashlib.sha256();size=0
    with dest.open("wb") as file:
        while chunk:=source.read(1024*1024):
            size+=len(chunk)
            if size>length:raise ValueError("Размер данных превышает размер в каталоге.")
            h.update(chunk);file.write(chunk)
    if size!=length or h.hexdigest()!=digest:raise ValueError("Размер или SHA-256 не совпадает с каталогом релиза.")


class ReleaseRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        parsed=urlsplit(newurl)
        if parsed.scheme!="https" or parsed.username or parsed.password or not (parsed.hostname or "").endswith(".githubusercontent.com"):
            raise ValueError("Неожиданный адрес скачивания файла из GitHub Releases.")
        forwarded=super().redirect_request(req,fp,code,msg,headers,newurl)
        # A GitHub-issued signed URL supplies its own authorization.
        if forwarded is not None:forwarded.remove_header("Authorization")
        return forwarded


def download_asset(repository, tag, asset_name, target, info):
    token=os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not token or not REPO.fullmatch(repository or ""):
        raise ValueError("Нужны GITHUB_REPOSITORY и автоматически выданный заданию GITHUB_TOKEN.")
    if not re.fullmatch(r"[a-zA-Z0-9._-]+",tag):raise ValueError("Некорректный тег релиза.")
    api=f"https://api.github.com/repos/{repository}/releases"
    opener=urllib.request.build_opener(ReleaseRedirect())
    def request(url,accept):
        return opener.open(urllib.request.Request(url,headers={"Authorization":"Bearer "+token,
            "User-Agent":"slot-feel-atlas","Accept":accept,"X-GitHub-Api-Version":"2022-11-28"}),timeout=45)
    with request(f"{api}/tags/{tag}","application/vnd.github+json") as response:
        release=json.load(response)
    match=next((x for x in release.get("assets",[]) if x["name"]==asset_name),None)
    if match is None:
        for page in range(1,11):
            with request(f"{api}/{int(release['id'])}/assets?per_page=100&page={page}","application/vnd.github+json") as response:
                page_assets=json.load(response)
            match=next((x for x in page_assets if x["name"]==asset_name),None)
            if match or len(page_assets)<100:break
    if not match or match["size"]!=info["size"]:raise ValueError("Файл отсутствует в релизе или его размер изменился.")
    with request(f"{api}/assets/{int(match['id'])}","application/octet-stream") as response:
        copy_checked(response,target,info["size"],info["sha256"])


def obtain_media(media_id, cache_dir):
    if not ID.fullmatch(media_id):raise ValueError("Некорректный идентификатор медиа.")
    manifest=json.loads(MANIFEST.read_text(encoding="utf-8"))
    record=manifest["files"].get(media_id)
    if not record:raise KeyError(media_id)
    rel=record["path"]; file_kind=kind(rel)
    if file_kind=="document":raise ValueError("Выбранный объект не является медиафайлом.")
    if ident(rel)!=media_id or ".." in PurePosixPath(rel).parts or PurePosixPath(rel).is_absolute() or "\\" in rel:
        raise ValueError("Повреждён манифест.")
    local=os.getenv("ATLAS_LOCAL_DIR")
    if local:
        root=Path(local).resolve(strict=True);path=(root/rel).resolve(strict=True)
        if not path.is_relative_to(root) or not path.is_file():raise ValueError("Локальный файл недоступен.")
    else:
        cache=Path(cache_dir).resolve();cache.mkdir(parents=True,exist_ok=True)
        path=cache/(media_id+PurePosixPath(rel).suffix.lower())
        with tempfile.TemporaryDirectory(dir=cache) as tmp:
            asset_name=record["asset"]
            info=manifest["assets"][asset_name]
            asset=Path(tmp)/"source.bin"
            offline=os.getenv("ATLAS_LOCAL_RELEASE")
            if offline:
                with (Path(offline)/asset_name).open("rb") as src:
                    copy_checked(src,asset,info["size"],info["sha256"])
            else:
                download_asset(os.getenv("GITHUB_REPOSITORY"),manifest["tag"],asset_name,asset,info)
            if info["zip"]:
                decoded=Path(tmp)/"member"
                with zipfile.ZipFile(asset) as z, z.open(rel) as src:
                    copy_checked(src,decoded,record["size"],record["sha256"])
            else:
                if (record["sha256"],record["size"])!=(info["sha256"],info["size"]):raise ValueError("Повреждён манифест.")
                decoded=asset
            os.replace(decoded,path)
    return {"path":path,"kind":file_kind,"relative":rel,"media_id":media_id}
