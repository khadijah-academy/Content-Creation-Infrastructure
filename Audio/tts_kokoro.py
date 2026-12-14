#!/usr/bin/env python3
"""تعليق صوتي من نص باستخدام Kokoro (Apache-2.0).

الاستخدام:
    python Audio/tts_kokoro.py --text "Welcome to today's lesson" --out output/voice.wav --voice af_heart

ملاحظة: أصوات Kokoro الجاهزة إنجليزية أساسًا. للعربي استخدمي Piper (Audio/README.md).
"""
import argparse
import sys


def main() -> int:
    p = argparse.ArgumentParser(description="تحويل نص إلى صوت بـ Kokoro")
    p.add_argument("--text", required=True, help="النص المطلوب قراءته")
    p.add_argument("--out", required=True, help="ملف الصوت الناتج .wav")
    p.add_argument("--voice", default="af_heart", help="اسم الصوت، مثال af_heart / am_michael")
    p.add_argument("--lang", default="a", help="a=إنجليزي أمريكي، b=بريطاني (حسب توثيق Kokoro)")
    args = p.parse_args()

    try:
        import numpy as np
        import soundfile as sf
        from kokoro import KPipeline
    except ImportError:
        print("ثبّت المكتبات:  python -m pip install kokoro soundfile", file=sys.stderr)
        return 1

    pipeline = KPipeline(lang_code=args.lang)
    chunks = []
    for _, _, audio in pipeline(args.text, voice=args.voice):
        chunks.append(audio)
    if not chunks:
        print("لم يتم توليد صوت.", file=sys.stderr)
        return 1

    audio = np.concatenate(chunks)
    sf.write(args.out, audio, 24000)
    print(f"تم: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
