"""Rendu du clip : format vertical 1080x1920, sous-titres dynamiques, titre d'accroche (ffmpeg, gratuit)."""
from __future__ import annotations

import subprocess
from pathlib import Path

ASS_HEADER = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Arial,82,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,6,2,2,60,60,560,1
Style: Hook,Arial,76,&H00000000,&H00000000,&H00FFFFFF,&H00FFFFFF,-1,0,0,0,100,100,0,0,3,18,0,8,80,80,260,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def _t(sec: float) -> str:
    sec = max(sec, 0)
    h, rem = divmod(sec, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def _esc(text: str) -> str:
    return text.replace("\\", "").replace("{", "(").replace("}", ")").replace("\n", " ")


def build_ass(segments: list[dict], start: float, end: float, hook: str) -> str:
    lines = [ASS_HEADER]
    if hook:
        lines.append(f"Dialogue: 1,{_t(0)},{_t(3)},Hook,,0,0,0,,{_esc(hook.upper())}\n")
    words = [w for s in segments for w in s["words"] if w["s"] >= start - 0.05 and w["e"] <= end + 0.05]
    # Groupes de 3 mots, le mot prononcé est surligné en jaune.
    for i in range(0, len(words), 3):
        group = words[i:i + 3]
        for j, w in enumerate(group):
            w_end = group[j + 1]["s"] if j + 1 < len(group) else w["e"]
            text = " ".join(
                ("{\\c&H00E5FF&}" + _esc(x["w"]).upper() + "{\\c&HFFFFFF&}") if k == j else _esc(x["w"]).upper()
                for k, x in enumerate(group)
            )
            lines.append(f"Dialogue: 0,{_t(w['s'] - start)},{_t(w_end - start)},Sub,,0,0,0,,{text}\n")
    return "".join(lines)


def render(video: Path, segments: list[dict], clip: dict, out: Path, layout: str = "blur") -> Path:
    out.parent.mkdir(parents=True, exist_ok=True)
    ass = out.with_suffix(".ass")
    ass.write_text(build_ass(segments, clip["start"], clip["end"], clip.get("hook", "")), encoding="utf-8")
    if layout == "crop":
        vf = f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,ass={ass.name}"
        graph = ["-vf", vf]
    else:
        fc = ("[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=25:5[bg];"
              "[0:v]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,"
              f"ass={ass.name}[v]")
        graph = ["-filter_complex", fc, "-map", "[v]", "-map", "0:a?"]
    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-ss", f"{clip['start']:.2f}", "-i", str(video.resolve()), "-t", f"{clip['end'] - clip['start']:.2f}",
        *graph,
        "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", out.name,
    ]
    # Lancé depuis le dossier du clip : évite les soucis de chemins Windows dans le filtre "ass".
    subprocess.run(cmd, check=True, cwd=out.parent)
    return out
