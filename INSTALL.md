# التثبيت خطوة بخطوة (مرة واحدة)

هذا الملف مكتوب لشخص لا يعرف البرمجة. اتبع الخطوات بالترتيب.

## ١) Python (اللغة التي تعمل بها السكربتات)

1. افتح https://www.python.org/downloads/
2. نزّل أحدث إصدار Python 3.11 أو 3.12.
3. **مهم على Windows**: في أول شاشة من التثبيت علّم على `Add python.exe to PATH` ثم `Install Now`.
4. للتأكد: افتح Terminal (أو PowerShell) واكتب:
   ```bash
   python --version
   ```
   لازم يظهر رقم إصدار، مثل `Python 3.12.4`.

## ٢) FFmpeg (أساس المونتاج)

- **Windows**: نزّل النسخة من https://www.gyan.dev/ffmpeg/builds/ (اختر `ffmpeg-release-essentials.zip`)،
  فك الضغط في `C:\ffmpeg`، وأضف `C:\ffmpeg\bin` إلى PATH:
  ابحث في ويندوز عن "Environment Variables" → `Path` → `Edit` → `New` → الصق `C:\ffmpeg\bin`.
- **macOS**: `brew install ffmpeg`
- **Linux**: `sudo apt install ffmpeg`

للتأكد:
```bash
ffmpeg -version
```

## ٣) git (اختياري لكن مفيد)

https://git-scm.com/downloads — ثم `git --version`.

## ٤) مكتبات Python المطلوبة

```bash
python -m pip install --upgrade pip
python -m pip install faster-whisper moviepy pillow rembg
```

اختياري حسب الاستخدام:
```bash
python -m pip install kokoro soundfile        # تعليق صوتي
python -m pip install arabic-reshaper python-bidi   # كتابة نص عربي على الصور
```

## ٥) تجربة سريعة

```bash
python Audio/transcribe.py --input examples/voice.wav --out examples/voice
```
لو طلع ملف `voice.srt` و`voice.txt`، يبقى كل حاجة شغالة.

## ٦) ملاحظة عن سرعة المعالج

- التفريغ الصوتي وTTS يعملون على المعالج (CPU) لكن أبطأ من كرت الشاشة.
- أول تشغيل لـ Whisper ينزّل النموذج (مئات الميجابايت) مرة واحدة، بعدها يشتغل بدون إنترنت.
