#!/usr/bin/env python3
"""تركيب فيديو من صور + ملف صوت (+ ترجمة) باستخدام MoviePy و FFmpeg.

مثال:
    python Video_Automation/assemble.py --images output/slides --audio output/voice.wav \
        --srt output/voice.srt --burn-subs --out output/lesson1.mp4

ملاحظة: يعمل مع MoviePy 1.x و2.x.
"""
import argparse
import os
import shutil
import subprocess
import sys
import tempfile

EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def _with_duration(clip, seconds):
    """توافق بين MoviePy 2.x (with_duration) و1.x (set_duration)."""
    return clip.with_duration(seconds) if hasattr(clip, "with_duration") else clip.set_duration(seconds)


def _with_audio(clip, audio):
    return clip.with_audio(audio) if hasattr(clip, "with_audio") else clip.set_audio(audio)


def load_images(folder):
    files = [os.path.join(folder, f) for f in sorted(os.listdir(folder))
             if os.path.splitext(f)[1].lower() in EXTS]
    if not files:
        raise SystemExit(f"مفيش صور في المجلد: {folder}")
    return files


def burn_subtitles(video_path, srt_path, out_path, font_name="Arial", font_size=22):
    """حرق الترجمة بـ FFmpeg (يعمل من مجلد الترجمة لتجنّب مشاكل المسارات في ويندوز)."""
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise SystemExit("FFmpeg غير مثبت أو غير موجود في PATH. راجع INSTALL.md")
    srt_dir = os.path.dirname(os.path.abspath(srt_path)) or "."
    srt_name = os.path.basename(srt_path)
    style = (f"FontName={font_name},FontSize={font_size},PrimaryColour=&H00FFFFFF,"
             "OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,MarginV=40")
    cmd = [ffmpeg, "-y", "-i", os.path.abspath(video_path),
           "-vf", f"subtitles={srt_name}:force_style='{style}'",
           "-c:v", "libx264", "-preset", "medium", "-crf", "20",
           "-c:a", "aac", "-b:a", "192k", os.path.abspath(out_path)]
    subprocess.run(cmd, check=True, cwd=srt_dir)


def main() -> int:
    p = argparse.ArgumentParser(description="صور + صوت → فيديو")
    p.add_argument("--images", required=True, help="مجلد الصور مرتبة أبجديًا")
    p.add_argument("--audio", required=True, help="ملف الصوت (wav/mp3/m4a)")
    p.add_argument("--out", required=True, help="ملف الفيديو الناتج .mp4")
    p.add_argument("--srt", default=None, help="ملف ترجمة .srt (اختياري)")
    p.add_argument("--burn-subs", action="store_true", help="حرق الترجمة داخل الفيديو")
    p.add_argument("--size", default="1920x1080", help="المقاس، مثال 1920x1080 أو 1080x1920")
    p.add_argument("--fps", type=int, default=30)
    p.add_argument("--seconds-per-image", type=float, default=None,
                   help="مدة ثابتة لكل صورة (افتراضي: توزيع مدة الصوت بالتساوي)")
    args = p.parse_args()

    try:
        try:
            from moviepy import AudioFileClip, ImageClip, concatenate_videoclips
        except ImportError:
            from moviepy.editor import AudioFileClip, ImageClip, concatenate_videoclips
    except ImportError:
        print("ثبّت MoviePy:  python -m pip install moviepy", file=sys.stderr)
        return 1

    width, height = (int(x) for x in args.size.lower().split("x"))
    images = load_images(args.images)
    audio = AudioFileClip(args.audio)
    per_image = args.seconds_per_image or max(1.0, audio.duration / len(images))

    clips = []
    for path in images:
        clip = ImageClip(path)
        clip = clip.resized((width, height)) if hasattr(clip, "resized") else clip.resize((width, height))
        clips.append(_with_duration(clip, per_image))

    video = concatenate_videoclips(clips, method="chain")
    video = _with_audio(video, audio)
    video = _with_duration(video, audio.duration)

    os.makedirs(os.path.dirname(os.path.abspath(args.out)) or ".", exist_ok=True)
    if args.burn_subs and args.srt:
        tmp = os.path.join(tempfile.mkdtemp(), "silent_render.mp4")
        video.write_videofile(tmp, fps=args.fps, codec="libx264", audio_codec="aac")
        print("تم الرندر، جاري حرق الترجمة...")
        burn_subtitles(tmp, args.srt, args.out)
    else:
        video.write_videofile(args.out, fps=args.fps, codec="libx264", audio_codec="aac")

    print(f"تم: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
