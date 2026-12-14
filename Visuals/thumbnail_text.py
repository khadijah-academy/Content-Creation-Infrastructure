#!/usr/bin/env python3
"""كتابة نص (عربي أو إنجليزي) على صورة لعمل ثمبنيل باستخدام Pillow.

الاستخدام:
    python Visuals/thumbnail_text.py --image cover.jpg --text "الدرس الأول" \
        --out output/thumb.jpg --font fonts/NotoNaskhArabic-Bold.ttf

لو النص عربي ومش ظاهر صح:  python -m pip install arabic-reshaper python-bidi
"""
import argparse
import sys


def main() -> int:
    p = argparse.ArgumentParser(description="نص على صورة")
    p.add_argument("--image", required=True)
    p.add_argument("--text", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--font", required=True, help="مسار ملف خط .ttf يدعم العربية")
    p.add_argument("--size", type=int, default=90, help="حجم الخط")
    p.add_argument("--fill", default="white")
    p.add_argument("--stroke", default="black", help="لون الحد الخارجي (فاضي = بدون)")
    p.add_argument("--position", default="bottom", choices=["top", "center", "bottom"])
    args = p.parse_args()

    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print("ثبّت:  python -m pip install pillow", file=sys.stderr)
        return 1

    text = args.text
    # تشكيل عربي صحيح (اختياري): لو المكتبات مش موجودة، النص يظهر من غير وصل
    try:
        import arabic_reshaper
        from bidi.algorithm import get_display
        if any("\u0600" <= ch <= "\u06FF" for ch in text):
            text = get_display(arabic_reshaper.reshape(text))
    except ImportError:
        pass

    img = Image.open(args.image).convert("RGB")
    draw = ImageDraw.Draw(img)
    font = ImageFont.truetype(args.font, args.size)

    box = draw.textbbox((0, 0), text, font=font, stroke_width=4)
    w, h = box[2] - box[0], box[3] - box[1]
    x = (img.width - w) // 2
    y = {"top": 40, "center": (img.height - h) // 2,
         "bottom": img.height - h - 60}[args.position]

    draw.text((x, y), text, font=font, fill=args.fill,
              stroke_width=4 if args.stroke else 0, stroke_fill=args.stroke or None)
    img.save(args.out, quality=92)
    print(f"تم: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
