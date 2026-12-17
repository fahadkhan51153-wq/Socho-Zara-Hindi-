#!/usr/bin/env python3
"""Assemble a cinematic episode from locally available stills/audio using FFmpeg.

No AI credits or cloud generation are used. Requirements: Python 3.9+ and FFmpeg
installed and available on PATH. Put shot_01.jpg ... shot_12.jpg in assets/shots/.
Optional: assets/audio/voiceover.wav and assets/audio/music.mp3.
"""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SHOTS = ROOT / "assets" / "shots"
AUDIO = ROOT / "assets" / "audio"
OUT = ROOT / "exports"
FPS = 25
DURATION = 20
COUNT = 12


def run(cmd):
    print("+", " ".join(map(str, cmd)))
    subprocess.run(list(map(str, cmd)), check=True)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    if not shutil_which("ffmpeg"):
        sys.exit("FFmpeg not found. Install FFmpeg and add it to PATH.")
    missing = [SHOTS / f"shot_{i:02d}.jpg" for i in range(1, COUNT + 1) if not (SHOTS / f"shot_{i:02d}.jpg").exists()]
    if missing:
        print("Missing visual files:")
        for p in missing:
            print(" -", p.relative_to(ROOT))
        sys.exit("Add all 12 shot images, then run again. No video was rendered.")

    clips = []
    frames = DURATION * FPS
    for i in range(1, COUNT + 1):
        src = SHOTS / f"shot_{i:02d}.jpg"
        dst = OUT / f"clip_{i:02d}.mp4"
        # Gentle Ken Burns push-in; image is scaled to fill 1920x1080.
        vf = ("scale=2200:1238:force_original_aspect_ratio=increase,"
              "crop=2200:1238,"
              f"zoompan=z='min(zoom+0.00035,1.07)':d={frames}:s=1920x1080:fps={FPS},"
              "format=yuv420p")
        run(["ffmpeg", "-y", "-loop", "1", "-i", src, "-vf", vf,
             "-t", DURATION, "-r", FPS, "-an", "-c:v", "libx264",
             "-preset", "medium", "-crf", "20", dst])
        clips.append(dst)

    concat_file = OUT / "concat.txt"
    concat_file.write_text("".join(f"file '{p.as_posix()}'\n" for p in clips), encoding="utf-8")
    silent = OUT / "episode_silent.mp4"
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", concat_file,
         "-c", "copy", silent])

    voice = AUDIO / "voiceover.wav"
    music = AUDIO / "music.mp3"
    final = OUT / "kamra_number_13_part_01.mp4"
    inputs = ["ffmpeg", "-y", "-i", silent]
    if voice.exists() and music.exists():
        inputs += ["-i", voice, "-stream_loop", "-1", "-i", music,
                   "-filter_complex", "[1:a]volume=1.0[v];[2:a]volume=0.12[m];[v][m]amix=inputs=2:duration=first:dropout_transition=2[a]",
                   "-map", "0:v", "-map", "[a]"]
    elif voice.exists():
        inputs += ["-i", voice, "-map", "0:v", "-map", "1:a"]
    else:
        inputs += ["-map", "0:v"]
        print("NOTE: voiceover.wav not found; exporting silent video. Add narration and rerun.")
    inputs += ["-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", final]
    run(inputs)
    print(f"Done: {final}")
    print("Add subtitles with: ffmpeg -i exports/kamra_number_13_part_01.mp4 -vf subtitles=episodes/episode-01.en.srt -c:a copy exports/part01_subtitled.mp4")


def shutil_which(name):
    import shutil
    return shutil.which(name)


if __name__ == "__main__":
    main()
