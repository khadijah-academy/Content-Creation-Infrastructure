# وصفات FFmpeg جاهزة

انسخ الأمر كما هو. استبدل أسماء الملفات بأسماء ملفاتك.
(كل الأوامر تفترض أنك في مجلد الملفات.)

## ١) حرق ترجمة على فيديو
```bash
ffmpeg -i lesson.mp4 -vf "subtitles=voice.srt:force_style='FontName=Arial,FontSize=22,Outline=2'" \
  -c:v libx264 -crf 20 -c:a aac -b:a 192k lesson_subbed.mp4
```
> على ويندوز: شغّل الأمر من داخل مجلد الترجمة واستخدم اسم الملف فقط، لتجنّب مشاكل المسارات.

## ٢) ضغط فيديو للحجم (مناسب للواتساب)
```bash
ffmpeg -i lesson_subbed.mp4 -vf "scale=-2:720" -c:v libx264 -crf 28 -preset medium \
  -c:a aac -b:a 128k lesson_small.mp4
```

## ٣) تحويل لمقاس ريلز/شورتس (٩:١٦)
```bash
ffmpeg -i lesson_subbed.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color=black" \
  -c:v libx264 -crf 20 -c:a aac lesson_vertical.mp4
```

## ٤) دمج أكثر من مقطع في فيديو واحد
```bash
# اكتب أسماء المقاطع في ملف list.txt كل مقطع في سطر:
# file 'part1.mp4'
# file 'part2.mp4'
ffmpeg -f concat -safe 0 -i list.txt -c copy lesson_full.mp4
```
لو المقاطع مختلفة في المقاس أو الترميز، أعد ترميزها:
```bash
ffmpeg -f concat -safe 0 -i list.txt -c:v libx264 -crf 20 -c:a aac lesson_full.mp4
```

## ٥) توحيد مستوى الصوت (مهم للدروس)
```bash
ffmpeg -i lesson.mp4 -af "loudnorm=I=-16:TP=-1.5:LRA=11" -c:v copy lesson_loud.mp4
```

## ٦) استخراج الصوت من فيديو
```bash
ffmpeg -i lesson.mp4 -vn -acodec pcm_s16le -ar 16000 voice.wav
```
(معدل 16000 مناسب للتفريغ الصوتي.)

## ٧) إضافة موسيقى خلفية خفيفة
```bash
ffmpeg -i voice.wav -i music.mp3 -filter_complex \
  "[1:a]volume=0.12[m];[0:a][m]amix=inputs=2:duration=first:dropout_transition=2[a]" \
  -map "[a]" -c:a aac voice_music.m4a
```

## ٨) صورة ثابتة + صوت = فيديو (أسرع من MoviePy)
```bash
ffmpeg -loop 1 -i slide.png -i voice.wav -c:v libx264 -tune stillimage \
  -c:a aac -b:a 192k -pix_fmt yuv420p -shortest lesson_still.mp4
```

## ٩) قص الصمت تلقائيًا (auto-editor)
```bash
auto-editor lesson.mp4 --no-open
```
