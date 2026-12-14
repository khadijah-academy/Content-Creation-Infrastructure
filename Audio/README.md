# Audio — الصوت: تفريغ وتوليد

## الأدوات

| الأداة | تعمل إيه | الرخصة | تحتاج إنترنت؟ |
|---|---|---|---|
| **faster-whisper** | تحويل الكلام إلى نص + توقيتات (`.srt`) | MIT | لا (بعد تنزيل النموذج أول مرة) |
| **Whisper** (الأصلي) | نفس الوظيفة، أبطأ وأثقل | MIT | لا |
| **whisper.cpp** | نفس الوظيفة بدون Python | MIT | لا |
| **Piper** | تعليق صوتي من نص (TTS) | GPL-3.0 | لا |
| **Kokoro** | تعليق صوتي خفيف وسريع | Apache-2.0 | لا |
| **Coqui TTS** | TTS متقدم وأصوات متعددة | MPL-2.0 | لا |
| **edge-tts** | TTS أصوات مايكروسوفت | LGPL-3.0 | نعم (خدمة أونلاين) |

## ١) تفريغ صوت إلى نص وتوقيتات

```bash
python Audio/transcribe.py --input voice.wav --out output/voice --language ar
```

يطلع:
- `voice.srt` — الترجمة بالتوقيتات (تُستخدم في الفيديو)
- `voice.txt` — النص الكامل
- `voice.vtt` — نسخة للويب

خيارات مفيدة:
- `--model small` أسرع، `--model medium` أدق للعربي.
- `--language ar` يحدد اللغة (أسرع وأدق من الاكتشاف التلقائي).

## ٢) تعليق صوتي (TTS)

**Piper** (محلي ومجاني، وفيه أصوات عربية `ar_JO-kareem`):

```bash
python -m pip install piper-tts
# نزّل الصوت من: https://huggingface.co/rhasspy/piper-voices/tree/main/ar/ar_JO/kareem/medium
python -m piper --model ar_JO-kareem-medium.onnx -f output/voice.wav -- "السلام عليكم، أهلاً بكم في درس اليوم"
```

**Kokoro** (سريع، أصوات إنجليزية أساسًا):

```bash
python Audio/tts_kokoro.py --text "Welcome to today's lesson" --out output/voice.wav --voice af_heart
```

## نصيحة جودة
- سجّلي بصوتك لو الوقت يسمح: صوت المعلمة يبني ثقة أكتر من أي TTS.
- لو استخدمت TTS: اكتب النص بجمل قصيرة، وحط نقطة بعد كل جملة (النموذج بيقرأ النقطة كوقفة).
