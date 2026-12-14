# Visuals — الصور والثمبنيل

| الأداة | تعمل إيه | الرخصة |
|---|---|---|
| **rembg** | إزالة خلفية الصور تلقائيًا | MIT |
| **Pillow** | قص، تصغير، كتابة نص على الصور | MIT-like (HPND) |
| **ImageMagick** | تحويل ودفعات صور من سطر الأوامر | ImageMagick License |
| **Real-ESRGAN** | تكبير الصور بجودة عالية | BSD-3 |
| **ComfyUI / SD WebUI** | توليد صور بنماذج مفتوحة | GPL-3.0 / AGPL-3.0 (راجع رخصة النموذج) |

## الاستخدامات الجاهزة

### إزالة الخلفية
```bash
python Visuals/remove_background.py --input photos/ --out output/cutouts/
```

### تجهيز شرائح بمقاس واحد (١٩٢٠×١٠٨٠)
```bash
python Visuals/batch_resize.py --input photos/ --out output/slides/ --width 1920 --height 1080
```

### ثمبنيل بنص عربي
```bash
python Visuals/thumbnail_text.py --image cover.jpg --text "الدرس الأول: الحروف العربية" \
  --out output/thumb.jpg --font fonts/NotoNaskhArabic-Bold.ttf
```
(لتشكيل الحروف العربية بشكل صحيح: `python -m pip install arabic-reshaper python-bidi`)

## قواعد بصرية
- مقاس واحد لكل الشرائح في الفيديو الواحد.
- تباين عالي: نص غامق على خلفية فاتحة، أو العكس.
- ٣–٧ كلمات على الشاشة كحد أقصى.
- الثمبنيل: وجه أو رمز كبير + كلمة واحدة كبيرة.
