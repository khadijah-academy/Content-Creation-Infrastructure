# الرخص والملاحظات القانونية

كل الأدوات في هذا المستودع **برامج حرة مفتوحة المصدر**. الجدول مبني على الرخصة الرسمية لكل مشروع
(تم التحقق منها من ملف LICENSE في مستودع المشروع على GitHub).

| الأداة | المشروع | الرخصة | ملاحظة |
|---|---|---|---|
| Whisper (تفريغ صوتي) | openai/whisper | MIT | الأوزان (weights) متاحة للاستخدام العام |
| faster-whisper | SYSTRAN/faster-whisper | MIT | نفس أوزان Whisper، أسرع على المعالج |
| whisper.cpp | ggml-org/whisper.cpp | MIT | نسخة C++ تعمل بدون Python |
| WhisperX | m-bain/whisperX | BSD-2-Clause | توقيتات على مستوى الكلمة |
| Piper (TTS) | OHF-Voice/piper1-gpl | GPL-3.0 | الأصوات لها رخص منفصلة (غالبًا CC-BY أو ملك عام) |
| Piper (النسخة القديمة) | rhasspy/piper | MIT | المستودع متوقف (archived) لكنه يعمل |
| Kokoro (TTS) | hexgrad/kokoro | Apache-2.0 | نموذج Kokoro-82M صغير وسريع |
| Coqui TTS (TTS) | coqui-ai/TTS | MPL-2.0 | **تنبيه:** بعض النماذج الجاهزة (مثل XTTS) لها رخصة CPML غير تجارية. راجع رخصة النموذج قبل الاستخدام التجاري |
| eSpeak NG (TTS) | espeak-ng/espeak-ng | GPL-3.0 | صوت آلي بسيط، خفيف جدًا |
| edge-tts | rany2/edge-tts | LGPL-3.0 | **تنبيه:** يستخدم خدمة مايكروسوفت على الإنترنت، فاقرأ شروط الخدمة قبل الاستخدام |
| rembg (إزالة خلفية) | danielgatis/rembg | MIT | النماذج مرفقة مع المكتبة |
| Pillow (صور) | python-pillow/Pillow | HPND (MIT-like) | معالجة الصور الأساسية |
| ImageMagick | ImageMagick/ImageMagick | ImageMagick License (Apache-like) | سطر أوامر قوي للصور |
| OpenCV | opencv/opencv | Apache-2.0 | معالجة فيديو وصور |
| Real-ESRGAN | xinntao/Real-ESRGAN | BSD-3-Clause | تكبير الصور بجودة عالية |
| Tesseract (OCR) | tesseract-ocr/tesseract | Apache-2.0 | قراءة نص من الصور |
| FFmpeg | FFmpeg/FFmpeg | LGPL-2.1+ (GPL-2.0+ لو بُني بـ --enable-gpl) | عمود المونتاج الأساسي |
| MoviePy | Zulko/moviepy | MIT | مونتاج برمجي بـ Python |
| auto-editor | WyattBlue/auto-editor | Unlicense | قص الصمت تلقائيًا |
| yt-dlp | yt-dlp/yt-dlp | Unlicense | تنزيل وسائط (احترم حقوق المحتوى) |
| Ollama | ollama/ollama | MIT | تشغيل نماذج لغوية محليًا |
| llama.cpp | ggml-org/llama.cpp | MIT | تشغيل النماذج بدون واجهة |
| Argos Translate | argosopentech/argos-translate | MIT | ترجمة بدون إنترنت |
| LibreTranslate | LibreTranslate/LibreTranslate | AGPL-3.0 | خدمة ترجمة مستقلة |
| Pandoc | jgm/pandoc | GPL-2.0 | تحويل المستندات |
| Marp CLI | marp-team/marp-cli | MIT | تحويل Markdown لعروض |
| ComfyUI | comfyanonymous/ComfyUI | GPL-3.0 | توليد صور بنماذج مفتوحة |
| Stable Diffusion WebUI | AUTOMATIC1111/stable-diffusion-webui | AGPL-3.0 | **تنبيه:** رخصة أوزان Stable Diffusion (CreativeML OpenRAIL) ليست رخصة برمجيات حرة، ولها قيود استخدام |

## قواعد سريعة

1. **البرنامج ≠ النموذج.** غالبًا البرنامج MIT، لكن النموذج (صوت، صورة، ترجمة) له رخصة مختلفة. راجع رخصة النموذج.
2. **GPL/AGPL**: لو وزّعت نسخة معدّلة من البرنامج، لازم تلتزم بشروط الرخصة (فتح الكود). الاستخدام الداخلي لا يفرض ذلك.
3. **الاستخدام التجاري**: تجنّب النماذج المقيّدة (CPML، OpenRAIL) في المحتوى المدفوع إلا بعد قراءة شروطها.
4. **حقوق المحتوى**: أدوات التنزيل (yt-dlp) للوسائط التي تملك حق استخدامها فقط.
