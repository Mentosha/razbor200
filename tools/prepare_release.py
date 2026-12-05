"""Prepare private Release assets. Media files are read in a single sequential pass."""
import argparse
import hashlib
import json
import os
import sys
import time
import zipfile
from pathlib import Path

PROJECT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(PROJECT))
from release_store import ident, kind


def feed(src,dest=None):
    h=hashlib.sha256();size=0
    with src.open("rb") as stream:
        while chunk:=stream.read(1024*1024):
            h.update(chunk);size+=len(chunk)
            if dest is not None:dest.write(chunk)
    return {"size":size,"sha256":h.hexdigest()}


def prepare(atlas,project,tag,guard=lambda:None):
    atlas=atlas.resolve(strict=True);project=project.resolve()
    if not (atlas/"references/catalog-data.js").is_file():raise ValueError("Укажите распакованный атлас.")
    if project.is_relative_to(atlas):raise ValueError("Сборку нужно хранить вне исходного атласа.")
    target=project/"release-assets";target.mkdir(parents=True,exist_ok=True)
    catalog=project/"catalog";catalog.mkdir(parents=True,exist_ok=True)
    inputs=sorted(p for p in atlas.rglob("*") if p.is_file() and "__pycache__" not in p.parts)
    files={};assets={};packs=[];group=[];weight=0
    tick=0
    def available():
        nonlocal tick
        if time.monotonic()-tick>4:guard();tick=time.monotonic()
    for path in inputs:
        available()
        if not path.resolve().is_relative_to(atlas):raise ValueError("Файл вне дерева атласа.")
        rel=path.relative_to(atlas).as_posix()
        if kind(rel) in ("audio","video"):
            key=ident(rel);name=key+path.suffix.lower()
            temp=target/(name+".new")
            with temp.open("wb") as out:obj=feed(path,out)
            os.replace(temp,target/name)
            assets[name]={**obj,"zip":False}
            if key in files:raise ValueError("ID collision")
            files[key]={**obj,"path":rel,"asset":name}
        else:
            size=path.stat().st_size
            if group and weight+size>16_000_000:packs.append(group);group=[];weight=0
            group.append(path);weight+=size
    if group:packs.append(group)
    for i,paths in enumerate(packs,1):
        name=f"atlas-files-{i:03}.zip";temp=target/(name+".new")
        with zipfile.ZipFile(temp,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=2) as z:
            for path in paths:
                available()
                rel=path.relative_to(atlas).as_posix()
                info=zipfile.ZipInfo(rel);info.compress_type=zipfile.ZIP_STORED if kind(rel)=="image" else zipfile.ZIP_DEFLATED
                with z.open(info,"w") as out:obj=feed(path,out)
                key=ident(rel)
                if key in files:raise ValueError("ID collision")
                files[key]={**obj,"path":rel,"asset":name}
        os.replace(temp,target/name);assets[name]={**feed(target/name),"zip":True}
    if len(assets)>1000 or any(a["size"]>=2**31 for a in assets.values()):raise ValueError("Release exceeds GitHub's file limits.")
    if len(files)!=len(inputs):raise ValueError("Incomplete manifest.")
    manifest={"schema":1,"tag":tag,"files":files,"assets":assets}
    out=catalog/"release.new";out.write_text(json.dumps(manifest,ensure_ascii=False,separators=(",",":")),encoding="utf-8")
    os.replace(out,catalog/"release.json")
    return manifest


if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("atlas",type=Path)
    cli.add_argument("--tag",default="atlas-2026-12-v1")
    args=cli.parse_args()
    result=prepare(args.atlas,PROJECT,args.tag)
    print("Source files:",len(result["files"]),"release assets:",len(result["assets"]))
