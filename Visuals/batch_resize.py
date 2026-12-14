#!/usr/bin/env python3
"""تجهيز الصور بمقاس موحّد مع خلفية بيضاء (Pillow).

الاستخدام:
    python Visuals/batch_resize.py --input photos/ --out output/slides/ --width 1920 --height 1080
"""
import argparse
import os
import sys

EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def main() -> int:
    p = argparse.ArgumentParser(description="قص/تصغير الصور لمقاس موحّد")
    p.add_argument("--input", required=True, help="مجلد الصور")
    p.add_argument("--out", required=True, help="مجلد المخرجات")
    p.add_argument("--width", type=int, default=1920)
    p.add_argument("--height", type=int, default=1080)
    p.add_argument("--bg", default="white", help="لون الخلفية: white أو أسود #000000")
    args = p.parse_args()

    try:
        from PIL import Image
    except ImportError:
        print("ثبّت:  python -m pip install pillow", file=sys.stderr)
        return 1

    os.makedirs(args.out, exist_ok=True)
    files = [f for f in sorted(os.listdir(args.input))
             if os.path.splitext(f)[1].lower() in EXTS]
    if not files:
        print("مفيش صور في المجلد.", file=sys.stderr)
        return 1

    for name in files:
        with Image.open(os.path.join(args.input, name)) as img:
            img = img.convert("RGBA")
            ratio = min(args.width / img.width, args.height / img.height)
            new_size = (max(1, int(img.width * ratio)), max(1, int(img.height * ratio)))
            img = img.resize(new_size, Image.LANCZOS)
            canvas = Image.new("RGBA", (args.width, args.height), args.bg)
            canvas.paste(img, ((args.width - new_size[0]) // 2,
                               (args.height - new_size[1]) // 2), img)
            out_name = os.path.splitext(name)[0] + ".png"
            canvas.convert("RGB").save(os.path.join(args.out, out_name), quality=92)
            print(f"تم: {out_name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
