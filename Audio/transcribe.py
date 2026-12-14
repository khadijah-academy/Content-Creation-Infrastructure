#!/usr/bin/env python3
"""تحويل الصوت إلى نص + ملف ترجمة .srt باستخدام faster-whisper (MIT).

الاستخدام:
    python Audio/transcribe.py --input voice.wav --out output/voice --language ar

المخرجات: <out>.srt و <out>.txt و <out>.vtt
"""
import argparse
import os
import sys


def fmt_time(seconds: float) -> str:
    """تنسيق الوقت لصيغة SRT: 00:00:01,250"""
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main() -> int:
    p = argparse.ArgumentParser(description="تفريغ صوتي مع توقيتات")
    p.add_argument("--input", required=True, help="ملف الصوت أو الفيديو")
    p.add_argument("--out", required=True, help="مسار المخرجات بدون امتداد، مثال output/voice")
    p.add_argument("--model", default="small", help="tiny / base / small / medium / large-v3")
    p.add_argument("--language", default=None, help="مثال: ar أو en (فاضي = اكتشاف تلقائي)")
    p.add_argument("--compute-type", default="int8", help="int8 على المعالج، float16 على كرت الشاشة")
    args = p.parse_args()

    if not os.path.exists(args.input):
        print(f"الملف غير موجود: {args.input}", file=sys.stderr)
        return 1

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        print("ثبّت المكتبة أولًا:  python -m pip install faster-whisper", file=sys.stderr)
        return 1

    model = WhisperModel(args.model, device="cpu", compute_type=args.compute_type)
    segments, info = model.transcribe(args.input, language=args.language, vad_filter=True)

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    srt_lines, txt_lines, vtt_lines = [], [], ["WEBVTT", ""]
    for i, seg in enumerate(segments, start=1):
        text = seg.text.strip()
        if not text:
            continue
        srt_lines.append(f"{i}\n{fmt_time(seg.start)} --> {fmt_time(seg.end)}\n{text}\n")
        vtt_lines.append(f"{fmt_time(seg.start).replace(',', '.')} --> "
                         f"{fmt_time(seg.end).replace(',', '.')}\n{text}\n")
        txt_lines.append(text)

    with open(args.out + ".srt", "w", encoding="utf-8") as f:
        f.write("\n".join(srt_lines))
    with open(args.out + ".vtt", "w", encoding="utf-8") as f:
        f.write("\n".join(vtt_lines))
    with open(args.out + ".txt", "w", encoding="utf-8") as f:
        f.write(" ".join(txt_lines) + "\n")

    print(f"تم. اللغة المكتشفة: {info.language} (ثقة {info.language_probability:.2f})")
    print(f"المخرجات: {args.out}.srt / .vtt / .txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
