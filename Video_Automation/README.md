# Video_Automation — التركيب والمونتاج البرمجي

| الأداة | تعمل إيه | الرخصة |
|---|---|---|
| **FFmpeg** | العمود الفقري: قص، دمج، ضغط، حرق ترجمة، تحويل صيغ | LGPL-2.1+ |
| **MoviePy** | مونتاج بـ Python: شرائح صور + صوت + توقيتات | MIT |
| **auto-editor** | قص فترات الصمت تلقائيًا | Unlicense |

## الملفات

| الملف | استخدامه |
|---|---|
| `assemble.py` | صور + صوت (+ ترجمة) → فيديو MP4 بترجمة محروقة |
| `run_pipeline.py` | يفريغ الصوت ثم يركّب الفيديو في خطوة واحدة |
| `ffmpeg_recipes.md` | وصفات FFmpeg جاهزة (ضغط، دمج، حرق ترجمة، صوت) |
| `pipeline.md` | خريطة العمل الكاملة من الفكرة للفيديو النهائي |

## أسرع طريقة: فيديو من صور وصوت

```bash
python Video_Automation/assemble.py \
  --images output/slides \
  --audio  output/voice.wav \
  --out    output/lesson1.mp4
```

لو عندك ملف ترجمة جاهز وأردت حرقها على الفيديو:

```bash
python Video_Automation/assemble.py \
  --images output/slides --audio output/voice.wav \
  --srt output/voice.srt --burn-subs --out output/lesson1.mp4
```

## ملاحظات
- ترتيب الصور أبجدي (`01.png`, `02.png` ...). سمّيها بالأرقام.
- الفيديو يخرج بمقاس ١٩٢٠×١٠٨٠ و٣٠ إطار/ثانية. تقدر تغيّره بـ `--size 1080x1920` للريلز.
- حرق الترجمة يحتاج FFmpeg مثبت في PATH (راجع `INSTALL.md`).
