"""Produce one evidence artifact from an indexed atlas source. Inputs are supplied by the workflow."""
import hashlib
import json
import math
import os
import re
import sys
import tempfile
import uuid
from pathlib import Path, PurePosixPath


class RequestError(ValueError):
    """Public validation error containing a field name only."""


def numeric_input(env, key, default, minimum, maximum):
    raw = env.get(key) or default
    try:
        if len(raw) > 32:
            raise ValueError
        value = float(raw)
        if not math.isfinite(value) or not minimum <= value <= maximum:
            raise ValueError
    except ValueError:
        raise RequestError(key) from None
    return value


def parse_request(env):
    request_id = env.get("ATLAS_REQUEST_ID", "")
    try:
        if str(uuid.UUID(request_id)) != request_id.lower() or len(request_id) != 36:
            raise ValueError
    except ValueError:
        raise RequestError("ATLAS_REQUEST_ID") from None
    media_id = env.get("ATLAS_MEDIA_ID", "")
    if not re.fullmatch(r"[a-f0-9]{20}", media_id):
        raise RequestError("ATLAS_MEDIA_ID")
    action = env.get("ATLAS_ACTION", "")
    if action not in {"image", "frame", "audio", "clip"}:
        raise RequestError("ATLAS_ACTION")
    return {
        "request_id": request_id,
        "media_id": media_id,
        "action": action,
        "seconds": numeric_input(env, "ATLAS_SECONDS", "0", 0, 86400),
        "duration": numeric_input(env, "ATLAS_DURATION", "4", 1, 8),
    }


def output_file(directory, name, mime, data):
    limit = 6 * 1024 * 1024 if mime == "video/mp4" else 4_000_000
    if not isinstance(data, bytes) or not 0 < len(data) <= limit:
        raise ValueError("Invalid media output")
    (directory / name).write_bytes(data)
    return {"name": name, "mime_type": mime, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}


def verified_source(asset, media_id, root):
    relative = asset["relative"]
    if not isinstance(relative, str):
        raise ValueError("Invalid asset path")
    relative_path = PurePosixPath(relative)
    if (asset["media_id"] != media_id
        or relative_path.is_absolute() or ".." in relative_path.parts
        or "\\" in relative or re.match(r"^[A-Za-z]:", relative)
        or hashlib.sha256(relative.encode("utf8")).hexdigest()[:20] != media_id):
        raise ValueError("Asset identity mismatch")
    path = Path(asset["path"]).resolve(strict=True)
    if not path.is_file() or not path.is_relative_to(root) or asset["kind"] not in {"image", "video", "audio"}:
        raise ValueError("Invalid asset")
    return path, {"relative": relative, "kind": asset["kind"], "media_id": media_id}


def produce(request, directory, cache, result):
    from media import MediaError, MediaReader
    from release_store import obtain_media

    media_id = request["media_id"]
    try:
        asset = obtain_media(media_id, cache)
    except KeyError as exc:
        if exc.args == (media_id,):
            return "not_found"
        raise
    root = Path(os.environ.get("ATLAS_LOCAL_DIR") or cache).resolve(strict=True)
    path, source = verified_source(asset, media_id, root)
    result["source"] = source
    kind, action = source["kind"], request["action"]
    accepted_kinds = {"image": {"image"}, "frame": {"video"}, "clip": {"video"}, "audio": {"audio", "video"}}
    if kind not in accepted_kinds[action]:
        return "wrong_media_kind"
    reader = MediaReader(root)
    try:
        if action == "clip":
            from clip import read_clip

            video, sheet, result["metadata"] = read_clip(reader, path, request["seconds"], request["duration"])
            result["files"] = [output_file(directory, "clip.mp4", "video/mp4", video),
                               output_file(directory, "storyboard.jpg", "image/jpeg", sheet)]
            return "ok"
        if action == "image":
            decoded = reader.image(path, max_width=960)
        elif action == "frame":
            decoded = reader.frame(path, request["seconds"], max_width=960)
        else:
            decoded = reader.audio(path, request["seconds"], request["duration"], waveform=True)
    except MediaError as exc:
        public_codes = {"no_audio", "no_video", "out_of_range", "invalid_argument", "invalid_path",
                        "decoder_unavailable", "decode_error", "timeout", "busy", "limit_exceeded"}
        return exc.code if exc.code in public_codes else "decode_error"
    expected_mime = "audio/wav" if action == "audio" else "image/jpeg"
    if decoded.mime_type != expected_mime or not decoded.data:
        return "decode_error"
    filename = "audio.wav" if action == "audio" else f"{action}.jpg"
    files = [output_file(directory, filename, expected_mime, decoded.data)]
    if action == "audio" and decoded.waveform_png is not None:
        files.append(output_file(directory, "waveform.png", "image/png", decoded.waveform_png))
    result["metadata"] = decoded.metadata
    result["files"] = files
    return "ok"


def main():
    try:
        request = parse_request(os.environ)
    except RequestError as exc:
        print(f"Invalid atlas request field: {exc}", file=sys.stderr)
        return 2
    if sys.argv[1:] == ["--validate-only"]:
        print("Atlas request fields are valid.")
        return 0
    if sys.argv[1:]:
        print("Usage: python runner.py [--validate-only]", file=sys.stderr)
        return 2
    directory = Path(os.environ.get("ATLAS_RESULT_DIR") or Path("out") / request["request_id"])
    directory.mkdir(parents=True, exist_ok=True)
    if any(directory.iterdir()):
        print("Atlas result directory already contains files.", file=sys.stderr)
        return 2
    result = {"schema_version": 1, **request, "ok": False, "status": "media_unavailable",
              "source": None, "metadata": {}, "files": []}
    try:
        with tempfile.TemporaryDirectory(prefix="atlas-read-", dir=os.environ.get("RUNNER_TEMP")) as cache:
            result["status"] = produce(request, directory, Path(cache), result)
    except Exception as exc:
        # A release transport error can contain credentials or a signed download URL.
        # Only the exception class is recorded in the job log.
        print(f"Atlas request failed ({type(exc).__name__}).", file=sys.stderr)
    result["ok"] = result["status"] == "ok"
    if not result["ok"]:
        for name in ("image.jpg", "frame.jpg", "audio.wav", "waveform.png", "clip.mp4", "storyboard.jpg"):
            (directory / name).unlink(missing_ok=True)
        result["files"] = []
    (directory / "result.json").write_text(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False)+"\n", encoding="utf8")
    print(f"Atlas result {request['request_id']}: {result['status']}")
    expected = {"ok", "not_found", "wrong_media_kind", "no_audio", "no_video", "out_of_range"}
    return 0 if result["status"] in expected else 1


if __name__ == "__main__":
    raise SystemExit(main())
