# خط الإنتاج الكامل: من الفكرة إلى فيديو جاهز

كل خطوة مستقلة، وتقدر توقفي بعد أي خطوة وتكملي بعدين. الملفات الناتجة تُحفظ في `output/`.

---

## الخطوة ١: الفكرة (Scripts/)
1. املأي `Scripts/templates/01_idea_brief.md`.
2. لو محتاجة أفكار: استخدمي `Scripts/prompts/idea_prompts.md` مع نموذج محلي:
   ```bash
   ollama run qwen2.5:7b
   ```

**الناتج:** فكرة مكتوبة في ورقة واحدة.

---

## الخطوة ٢: السكريبت والمشاهد
1. اكتبي السكريبت في `Scripts/templates/02_script.md`.
2. حوّليه لمشاهد في `Scripts/templates/03_shot_list.md`.

**الناتج:** نص منطوق + عدد المشاهد + نص الشاشة لكل مشهد.

---

## الخطوة ٣: الصوت
- **بصوتك:** سجّلي الموبايل أو أي برنامج تسجيل، واحفظي `output/voice.wav`.
- **بتعليق صوتي مولَّد (Piper):**
  ```bash
  python -m piper --model ar_JO-kareem-medium.onnx -f output/voice.wav -- "النص هنا"
  ```

---

## الخطوة ٤: التوقيتات والترجمة
```bash
python Audio/transcribe.py --input output/voice.wav --out output/voice --language ar --model small
```

**الناتج:** `output/voice.srt` (التوقيتات) و`output/voice.txt` (النص).

---

## الخطوة ٥: الصور والشرائح
```bash
python Visuals/batch_resize.py --input photos/ --out output/slides/ --width 1920 --height 1080
python Visuals/thumbnail_text.py --image output/slides/01.png --text "الحروف العربية" \
  --out output/thumb.jpg --font fonts/NotoNaskhArabic-Bold.ttf
```
سمّي الشرائح بالأرقام بنفس ترتيب المشاهد: `01.png`, `02.png` ...

---

## الخطوة ٦: التركيب النهائي
```bash
python Video_Automation/assemble.py \
  --images output/slides --audio output/voice.wav \
  --srt output/voice.srt --burn-subs --out output/lesson.mp4
```

أو كل حاجة في أمر واحد:
```bash
python Video_Automation/run_pipeline.py \
  --images output/slides --audio output/voice.wav --out output/lesson.mp4 --language ar
```

---

## الخطوة ٧: اللمسات الأخيرة
```bash
# ضغط مناسب للواتساب
ffmpeg -i output/lesson.mp4 -vf "scale=-2:720" -c:v libx264 -crf 28 -c:a aac -b:a 128k output/lesson_share.mp4

# توحيد مستوى الصوت
ffmpeg -i output/lesson.mp4 -af "loudnorm=I=-16:TP=-1.5:LRA=11" -c:v copy output/lesson_final.mp4
```

---

## قائمة تحقق قبل النشر
- [ ] الصوت واضح ومستواه موحّد.
- [ ] الترجمة مظبوطة ومقروءة (حجم الخط مناسب).
- [ ] كل شريحة لها معنى، مفيش شريحة فاضية.
- [ ] الثمبنيل فيه كلمة واحدة كبيرة وواضحة.
- [ ] المدة مناسبة للموضوع (٢–٥ دقائق للدروس القصيرة).
