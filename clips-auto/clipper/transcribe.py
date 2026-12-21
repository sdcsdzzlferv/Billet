"""Transcription locale et gratuite (faster-whisper), avec l'horodatage de chaque mot."""
from __future__ import annotations

import json
from pathlib import Path

_model = None


def transcribe(video: Path, model_size: str = "small", language: str | None = None) -> list[dict]:
    cache = video.with_suffix(".transcript.json")
    if cache.exists():
        return json.loads(cache.read_text(encoding="utf-8"))
    global _model
    if _model is None:
        from faster_whisper import WhisperModel
        _model = WhisperModel(model_size, device="auto", compute_type="int8")
    segments, _ = _model.transcribe(str(video), language=language, word_timestamps=True, vad_filter=True)
    out = []
    for s in segments:
        words = [{"s": round(w.start, 2), "e": round(w.end, 2), "w": w.word.strip()} for w in (s.words or [])]
        out.append({"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip(), "words": words})
    cache.write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
    return out
