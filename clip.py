"""Play a source interval and provide a contact sheet with original frame timestamps."""
import io
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps

from media import MediaError, _binary, _input, _number, _run, _slot


def storyboard(reader, path, start, end):
    samples = []
    thumbs = []
    for i in range(6):
        requested = start + (end - start) * i / 6
        try:
            frame = reader.frame(path, requested, max_width=360)
        except MediaError as exc:
            if exc.code == "out_of_range":
                break
            raise
        meta = frame.metadata
        if meta["actual_seconds"] >= end:
            break
        if samples and meta["pts"] == samples[-1]["pts"]:
            continue
        samples.append({key: meta[key] for key in ("requested_seconds", "actual_seconds", "pts", "time_base")})
        with Image.open(io.BytesIO(frame.data)) as img:
            thumbs.append(ImageOps.contain(img.convert("RGB"), (360, 204)))
    if not samples:
        raise MediaError("out_of_range", "В выбранном интервале отсутствует видеокадр.")
    cols = min(3, len(thumbs))
    sheet = Image.new("RGB", (cols * 368, ((len(thumbs) + cols - 1) // cols) * 233), "#15191e")
    draw = ImageDraw.Draw(sheet)
    for i, (thumb, sample) in enumerate(zip(thumbs, samples)):
        x, y = (i % cols) * 368, (i // cols) * 233
        sheet.paste(thumb, (x + (368 - thumb.width) // 2, y + (204 - thumb.height) // 2))
        draw.text((x + 8, y + 208), f'{sample["actual_seconds"]:.3f} s', fill="white")
    output = io.BytesIO()
    sheet.save(output, "JPEG", quality=86)
    return output.getvalue(), samples


def read_clip(reader, path: Path, start, duration):
    start = _number(start, "seconds", 0, 86400)
    duration = _number(duration, "duration", 1, 8)
    path = reader._local(path)
    probe = reader.probe(path)
    if not probe["has_video"]:
        raise MediaError("no_video", "В файле отсутствует видеодорожка.")
    end = start + duration
    if probe["duration_seconds"] is not None:
        end = min(end, probe["duration_seconds"])
    if end <= start:
        raise MediaError("out_of_range", "Интервал начинается за концом видео.")
    sheet, samples = storyboard(reader, path, start, end)
    audio = ["-map", f"0:{probe['audio_index']}", "-c:a", "aac", "-b:a", "96k"] if probe["has_audio"] else ["-an"]
    with _slot():
        mp4, _ = _run([
            _binary("ffmpeg"), "-hide_banner", "-nostdin", "-loglevel", "error", "-filter_threads", "1",
            *_input(path), "-threads", "1", "-ss", f"{start:.8f}", "-i", str(path),
            "-t", f"{end-start:.8f}", "-map", f"0:{probe['video_index']}", *audio, "-sn", "-dn",
            "-vf", "scale=w='min(iw,960)':h='min(ih,960)':force_original_aspect_ratio=decrease:force_divisible_by=2",
            "-fps_mode", "vfr", "-c:v", "libx264", "-threads:v", "1", "-preset", "veryfast",
            "-pix_fmt", "yuv420p", "-bf", "0", "-crf", "22", "-maxrate", "2400k", "-bufsize", "3200k",
            "-map_metadata", "-1", "-map_chapters", "-1", "-write_tmcd", "0",
            "-movflags", "+frag_keyframe+empty_moov+default_base_moof",
            "-f", "mp4", "pipe:1",
        ], 6 * 1024 * 1024)
    if len(mp4) < 12 or mp4[4:8] != b"ftyp":
        raise MediaError("decode_error", "Декодер не вернул запрошенный видеофрагмент.")
    metadata = {
        "kind": "clip", "requested_start_seconds": start, "requested_duration_seconds": duration,
        "source_interval_end_seconds": end, "source_has_audio": probe["has_audio"],
        "selection": "first_frame_at_or_after", "time_basis": "container_start", "samples": samples,
    }
    return mp4, sheet, metadata
