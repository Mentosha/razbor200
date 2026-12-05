"""Read a local atlas image, one timestamped video frame, or a short audio excerpt."""

import array
import contextlib
from dataclasses import dataclass
import io
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import threading
import wave

from PIL import Image, ImageDraw, ImageOps, UnidentifiedImageError


_FORMATS = {".webm": "matroska", ".mp4": "mov", ".opus": "ogg", ".mp3": "mp3", ".wav": "wav"}
_IMAGE_TYPES = {".jpg": "JPEG", ".jpeg": "JPEG", ".png": "PNG", ".webp": "WEBP"}
_SLOT = threading.BoundedSemaphore(1)
_PIXELS = 16_777_216
_BYTES = 256 * 1024 * 1024
_SAMPLE_RATE = 16000
_IMAGE_BYTES = 5 * 1024 * 1024
_OUTPUT_SECONDS = 18


class MediaError(Exception):
    def __init__(self, code: str, message: str):
        super().__init__(message)
        self.code = code


@dataclass(frozen=True)
class MediaResult:
    data: bytes
    mime_type: str
    metadata: dict
    waveform_png: bytes | None = None


@contextlib.contextmanager
def _slot():
    if not _SLOT.acquire(timeout=2):
        raise MediaError("busy", "Декодер занят другим фрагментом.")
    try:
        yield
    finally:
        _SLOT.release()


def _number(value, name, minimum, maximum):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise MediaError("invalid_argument", f"Недопустимое значение {name}.")
    if not (minimum <= value <= maximum):
        raise MediaError("invalid_argument", f"{name} должно быть от {minimum} до {maximum}.")
    return value


def _width(value):
    if not isinstance(value, int):
        raise MediaError("invalid_argument", "Ширина должна быть целым числом.")
    return _number(value, "max_width", 96, 1600)


def _float_or_none(value):
    try:
        result = float(value)
    except (TypeError, ValueError):
        return None
    return result if math.isfinite(result) else None


def _run(command, stdout_limit, stderr_limit=192 * 1024):
    """Bound both pipes while the decoder is running, including its diagnostic output."""
    try:
        proc = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, shell=False)
    except OSError as exc:
        raise MediaError("decoder_unavailable", "Не удалось запустить FFmpeg или ffprobe.") from exc
    over = threading.Event()
    buffers = [bytearray(), bytearray()]

    def read(stream, buffer, limit):
        with stream:
            while chunk := stream.read(16384):
                if len(buffer) + len(chunk) > limit:
                    over.set()
                    with contextlib.suppress(OSError):
                        proc.kill()
                    return
                buffer.extend(chunk)

    readers = [threading.Thread(target=read, args=(stream, buffer, limit), daemon=True)
               for stream, buffer, limit in zip((proc.stdout, proc.stderr), buffers, (stdout_limit, stderr_limit))]
    for reader in readers:
        reader.start()
    try:
        proc.wait(timeout=_OUTPUT_SECONDS)
    except subprocess.TimeoutExpired as exc:
        proc.kill()
        proc.wait()
        raise MediaError("timeout", "Декодирование превысило лимит времени.") from exc
    finally:
        for reader in readers:
            reader.join()
    if over.is_set():
        raise MediaError("limit_exceeded", "Ответ декодера превышает лимит размера.")
    if proc.returncode:
        raise MediaError("decode_error", "FFmpeg не смог прочитать локальный медиафайл.")
    return bytes(buffers[0]), buffers[1].decode("utf-8", "replace")


def _binary(name):
    # These are deployment settings. API callers can only supply an asset ID and numeric bounds.
    configured = os.environ.get(name.upper() + "_BINARY", name)
    executable = shutil.which(configured)
    if not executable:
        raise MediaError("decoder_unavailable", f"Не найден {name}.")
    return executable


def _input(path):
    return ["-protocol_whitelist", "file", "-probesize", "5000000", "-analyzeduration", "5000000",
            "-f", _FORMATS[path.suffix.lower()]]


def _dimensions(width, height):
    if min(width, height) <= 0 or max(width,height) > 8192 or width * height > _PIXELS:
        raise MediaError("limit_exceeded", "Размер изображения превышает лимит декодера.")


def _waveform(samples):
    width, height = 640, 144
    middle = height // 2
    image = Image.new("RGB", (width, height), "#11242b")
    draw = ImageDraw.Draw(image)
    for y in (middle // 2, middle, middle + middle // 2):
        draw.line((0, y, width - 1, y), fill="#39525a")
    scale = (middle - 4) / 32768
    for x in range(width):
        first = x * len(samples) // width
        last = min(len(samples), max(first + 1, (x + 1) * len(samples) // width))
        window = samples[first:last]
        top, bottom = middle - round(max(window) * scale), middle - round(min(window) * scale)
        draw.line((x, top, x, bottom), fill="#80dfd8")
    out = io.BytesIO()
    image.save(out, "PNG")
    return out.getvalue()


def _audio_timeline(raw, log, start, duration):
    """Keep clock gaps from a captured Opus track. Never manufacture a missing track or tail."""
    blocks = re.findall(r"\[Parsed_ashowinfo_[^\n]*?\bn:\d+\s+pts:(-?\d+)\s+pts_time:"
                        r"[^\n]*?\bnb_samples:(\d+)", log)
    if not blocks or sum(int(n) for _, n in blocks) * 2 != len(raw):
        raise MediaError("decode_error", "Не удалось сверить временные метки аудиосэмплов.")
    first = max(round(start * _SAMPLE_RATE), int(blocks[0][0]))
    limit = round((start + duration) * _SAMPLE_RATE)
    cursor, offset, gaps = first, 0, 0
    result = bytearray()
    recorded = 0
    for frame_pts, block_size in blocks:
        pts, size = int(frame_pts), int(block_size)
        lo, hi = max(pts, cursor), min(pts + size, limit)
        if hi > lo:
            gap = lo - cursor
            if gap:
                # Playback of the source advances across this recorded timestamp gap.
                result.extend(bytes(gap * 2))
                gaps += 1
            result.extend(raw[offset + (lo - pts) * 2:offset + (hi - pts) * 2])
            recorded += hi - lo
            cursor = hi
        offset += size * 2
    if not recorded:
        raise MediaError("out_of_range", "В выбранном интервале нет записанных аудиосэмплов.")
    return bytes(result), first / _SAMPLE_RATE, recorded, gaps


class MediaReader:
    def __init__(self, root: Path):
        self.root = Path(root).resolve(strict=True)
        if not self.root.is_dir():
            raise MediaError("invalid_path", "Корень медиа должен быть каталогом.")

    def _local(self, path):
        try:
            raw = Path(path)
            if not raw.is_absolute():
                raise ValueError()
            local = raw.resolve(strict=True)
            local.relative_to(self.root)
            if not local.is_file() or local.suffix.lower() not in (_FORMATS | _IMAGE_TYPES):
                raise ValueError()
            if local.stat().st_size > _BYTES:
                raise MediaError("limit_exceeded", "Медиафайл превышает лимит размера.")
            return local
        except (OSError, ValueError, TypeError, RuntimeError) as exc:
            raise MediaError("invalid_path", "Путь не указывает на разрешённый локальный файл атласа.") from exc

    def _image(self, local, max_width=None):
        try:
            with Image.open(local, formats=[_IMAGE_TYPES[local.suffix.lower()]]) as im:
                _dimensions(*im.size)
                metadata = {"kind": "image", "format": im.format, "width": im.width, "height": im.height,
                            "has_video": False, "has_audio": False, "duration_seconds": None}
                if max_width is None:
                    return metadata
                if im.format == "JPEG":
                    im.draft("RGB", (max_width, max_width))
                displayed = ImageOps.exif_transpose(im)
                displayed.thumbnail((max_width, max_width), Image.Resampling.LANCZOS)
                if "A" in displayed.getbands() or "transparency" in displayed.info:
                    rgba = displayed.convert("RGBA")
                    displayed = Image.new("RGB", rgba.size, "#15171a")
                    displayed.paste(rgba, mask=rgba.getchannel("A"))
                else:
                    displayed = displayed.convert("RGB")
                output = io.BytesIO()
                displayed.save(output, "JPEG", quality=86)
                metadata.update(width=displayed.width, height=displayed.height)
                return MediaResult(output.getvalue(), "image/jpeg", metadata)
        except (UnidentifiedImageError, OSError, Image.DecompressionBombError, SyntaxError) as exc:
            raise MediaError("decode_error", "Не удалось прочитать изображение.") from exc

    def _inspect(self, local):
        if local.suffix.lower() in _IMAGE_TYPES:
            return self._image(local)
        output, _ = _run([_binary("ffprobe"), "-v", "error", *_input(local), "-threads", "1",
                          "-show_entries", "format=duration,start_time:stream=index,codec_type,codec_name,width,height,"
                          "sample_rate,channels,duration,start_time:stream_disposition=attached_pic", "-of", "json",
                          "-i", str(local)], 256 * 1024)
        try:
            raw = json.loads(output)
            streams = raw["streams"]
            video = next((s for s in streams if s["codec_type"] == "video"
                          and not s.get("disposition",{}).get("attached_pic")), None)
            audio = next((s for s in streams if s["codec_type"] == "audio"), None)
            if not (video or audio):
                raise MediaError("decode_error", "В файле нет поддерживаемого аудио- или видеопотока.")
            if video:
                _dimensions(int(video["width"]), int(video["height"]))
            file_info = raw.get("format", {})
            return {"kind": "video" if video else "audio", "has_video": bool(video), "has_audio": bool(audio),
                    "duration_seconds": _float_or_none(file_info.get("duration")),
                    "container_start_seconds": _float_or_none(file_info.get("start_time")),
                    "video_index": video["index"] if video else None, "audio_index": audio["index"] if audio else None,
                    "video_codec": video.get("codec_name") if video else None,
                    "audio_codec": audio.get("codec_name") if audio else None,
                    "width": video["width"] if video else None, "height": video["height"] if video else None,
                    "source_audio_channels": audio.get("channels") if audio else None}
        except (ValueError, KeyError, TypeError) as exc:
            raise MediaError("decode_error", "Некорректные данные о потоках медиафайла.") from exc

    def probe(self, path: Path) -> dict:
        with _slot():
            return self._inspect(self._local(path))

    def image(self, path: Path, max_width: int = 960) -> MediaResult:
        width = _width(max_width)
        with _slot():
            local = self._local(path)
            if local.suffix.lower() not in _IMAGE_TYPES:
                raise MediaError("invalid_argument", "Для этой операции нужен файл изображения.")
            return self._image(local, width)

    @staticmethod
    def _decoder(local, seek):
        return [_binary("ffmpeg"), "-hide_banner", "-nostdin", "-nostats", "-loglevel", "info",
                "-copyts", "-start_at_zero", "-filter_threads", "1", *_input(local),
                "-threads", "1", "-max_pixels", str(_PIXELS), "-ss", f"{seek:.8f}", "-i", str(local)]

    def frame(self, path: Path, seconds: float, max_width: int = 960) -> MediaResult:
        seconds = _number(seconds, "seconds", 0, 86400)
        width = _width(max_width)
        with _slot():
            local = self._local(path)
            probe = self._inspect(local)
            if not probe["has_video"]:
                raise MediaError("no_video", "В файле отсутствует видеодорожка.")
            duration = probe["duration_seconds"]
            if duration is not None and seconds >= duration:
                raise MediaError("out_of_range", "Запрошенная точка находится за последним кадром.")
            # Keep source-relative timestamps through input seeking and the exact start trim.
            # A second trim makes showinfo report only the single picture encoded below.
            filters = (f"trim=start={seconds:.8f},trim=end_frame=1,showinfo=checksum=0,"
                       f"scale=w='min(iw,{width})':h='min(ih,{width})':force_original_aspect_ratio=decrease")
            jpeg, log = _run([*self._decoder(local, max(0, seconds - .1)), "-map", f"0:{probe['video_index']}",
                              "-an", "-sn", "-dn", "-vf", filters, "-fps_mode", "passthrough", "-frames:v", "1",
                              "-threads", "1", "-c:v", "mjpeg", "-q:v", "3", "-f", "image2pipe", "pipe:1"],
                             _IMAGE_BYTES)
            if not jpeg:
                raise MediaError("out_of_range", "В этой точке или после неё отсутствует кадр.")
            timing = re.search(r"config in time_base:\s*(\d+)/(\d+)",log)
            stamp = re.search(r"\bn:\s*0\s+pts:\s*(-?\d+)\s+pts_time:",log)
            if not (timing and stamp):
                raise MediaError("decode_error", "Декодер не подтвердил PTS выдаваемого кадра.")
            pts, numerator, denominator = int(stamp[1]), int(timing[1]), int(timing[2])
            actual = pts * numerator / denominator
            if actual + .000001 < seconds:
                raise MediaError("decode_error", "Декодер вернул кадр раньше запрошенной точки.")
            with Image.open(io.BytesIO(jpeg), formats=["JPEG"]) as preview:
                w, h = preview.size
            return MediaResult(jpeg, "image/jpeg", {
                "kind": "frame", "requested_seconds": seconds, "actual_seconds": actual,
                "pts": pts, "time_base": f"{numerator}/{denominator}",
                "selection": "first_frame_at_or_after", "time_basis": "container_start",
                "width": w, "height": h, "source_has_audio": probe["has_audio"],
            })

    def audio(self, path: Path, start: float, duration: float = 4.0, waveform: bool = False) -> MediaResult:
        start = _number(start, "start", 0, 86400)
        duration = _number(duration, "duration", 1, 8)
        with _slot():
            local = self._local(path)
            probe = self._inspect(local)
            if not probe["has_audio"]:
                raise MediaError("no_audio", "В этом файле нет звуковой дорожки.")
            length = probe["duration_seconds"]
            if length is not None and start >= length:
                raise MediaError("out_of_range", "Начало фрагмента находится за пределами записи.")
            filters = (f"atrim=start={start:.8f}:end={start + duration:.8f},"
                       f"aformat=sample_fmts=s16:sample_rates={_SAMPLE_RATE}:channel_layouts=mono,ashowinfo")
            pcm, log = _run([*self._decoder(local, max(0, start - .1)), "-map", f"0:{probe['audio_index']}",
                             "-vn", "-sn", "-dn", "-af", filters, "-threads", "1", "-c:a", "pcm_s16le",
                             "-f", "s16le", "pipe:1"], 2 * math.ceil(_SAMPLE_RATE * duration) + 32)
            if not pcm:
                raise MediaError("out_of_range", "В выбранном интервале нет записанных аудиосэмплов.")
            pcm, actual_start, recorded, gaps = _audio_timeline(pcm, log, start, duration)
            samples = array.array("h")
            samples.frombytes(pcm)
            if sys.byteorder != "little":
                samples.byteswap()
            if len(samples) < _SAMPLE_RATE:
                raise MediaError("out_of_range", "В выбранной точке осталось меньше секунды звука.")
            peak = max(abs(v) for v in samples)
            rms = math.sqrt(sum(v * v for v in samples) / len(samples)) / 32768
            db = round(20 * math.log10(rms), 2) if rms > 0 else None
            out = io.BytesIO()
            with wave.open(out, "wb") as wav:
                wav.setnchannels(1)
                wav.setsampwidth(2)
                wav.setframerate(_SAMPLE_RATE)
                wav.writeframes(pcm)
            metadata = {
                "kind":"audio", "requested_start_seconds":start, "requested_duration_seconds":duration,
                "actual_start_seconds":actual_start, "actual_duration_seconds":len(samples) / _SAMPLE_RATE,
                "partial":len(samples) < round(duration * _SAMPLE_RATE),
                "recorded_sample_seconds":recorded / _SAMPLE_RATE, "source_gap_count":gaps,
                "source_gap_seconds":(len(samples) - recorded) / _SAMPLE_RATE,
                "time_basis":"container_start", "sample_rate":_SAMPLE_RATE, "channels":1,
                "source_audio_channels":probe["source_audio_channels"], "peak_pcm16":peak, "rms_dbfs":db,
                "silent":peak == 0, "quiet":peak > 0 and rms < .001,
                "level_basis":"decoded_mono_excerpt",
                "level_note": "Цифровая тишина в выбранном монофрагменте." if not peak else
                              "Тихий монофрагмент, RMS ниже −60 dBFS." if rms < .001 else
                              "В монофрагменте есть ненулевые аудиосэмплы.",
            }
            if waveform:
                metadata["waveform_scale"] = "linear_full_scale_pcm"
            if gaps:
                metadata["gap_note"] = "В разрывах временных меток записанных сэмплов сохранены паузы исходной длины."
            return MediaResult(out.getvalue(), "audio/wav", metadata, _waveform(samples) if waveform else None)
