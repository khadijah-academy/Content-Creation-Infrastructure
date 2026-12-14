#!/usr/bin/env python3
"""خطوة واحدة: تفريغ الصوت + تركيب الفيديو بالترجمة.

مثال:
    python Video_Automation/run_pipeline.py \
        --images output/slides --audio output/voice.wav --out output/lesson1.mp4 --language ar
"""
import argparse
import os
import subprocess
import sys


def main() -> int:
    p = argparse.ArgumentParser(description="تفريغ + تركيب فيديو")
    p.add_argument("--images", required=True)
    p.add_argument("--audio", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--language", default=None, help="مثال: ar")
    p.add_argument("--model", default="small")
    p.add_argument("--size", default="1920x1080")
    p.add_argument("--no-subs", action="store_true", help="بدون ترجمة")
    args = p.parse_args()

    work = os.path.dirname(os.path.abspath(args.out)) or "."
    os.makedirs(work, exist_ok=True)
    base = os.path.join(work, "voice")

    if not args.no_subs:
        cmd = [sys.executable, os.path.join(os.path.dirname(__file__), "..", "Audio", "transcribe.py"),
               "--input", args.audio, "--out", base, "--model", args.model]
        if args.language:
            cmd += ["--language", args.language]
        print("١) تفريغ الصوت...")
        subprocess.run(cmd, check=True)

    cmd = [sys.executable, os.path.join(os.path.dirname(__file__), "assemble.py"),
           "--images", args.images, "--audio", args.audio, "--out", args.out, "--size", args.size]
    if not args.no_subs:
        cmd += ["--srt", base + ".srt", "--burn-subs"]
    print("٢) تركيب الفيديو...")
    subprocess.run(cmd, check=True)
    print(f"خلص: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
