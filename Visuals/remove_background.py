#!/usr/bin/env python3
"""إزالة خلفية الصور باستخدام rembg (MIT).

الاستخدام:
    python Visuals/remove_background.py --input photos/ --out output/cutouts/
"""
import argparse
import os
import sys

EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def main() -> int:
    p = argparse.ArgumentParser(description="إزالة خلفية صورة أو مجلد صور")
    p.add_argument("--input", required=True, help="ملف صورة أو مجلد")
    p.add_argument("--out", required=True, help="مجلد المخرجات")
    p.add_argument("--model", default="u2net", help="u2net / isnet-general-use / birefnet-general")
    args = p.parse_args()

    try:
        from rembg import remove
        from PIL import Image
    except ImportError:
        print("ثبّت المكتبات:  python -m pip install rembg pillow", file=sys.stderr)
        return 1

    os.makedirs(args.out, exist_ok=True)
    files = ([args.input] if os.path.isfile(args.input)
             else [os.path.join(args.input, f) for f in sorted(os.listdir(args.input))
                   if os.path.splitext(f)[1].lower() in EXTS])
    if not files:
        print("مفيش صور في المسار ده.", file=sys.stderr)
        return 1

    for path in files:
        with Image.open(path) as img:
            result = remove(img.convert("RGBA"), model_name=args.model)
            name = os.path.splitext(os.path.basename(path))[0] + ".png"
            result.save(os.path.join(args.out, name))
            print(f"تم: {name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
