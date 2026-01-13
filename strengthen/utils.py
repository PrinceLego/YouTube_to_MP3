import subprocess
from pathlib import Path

def ensure_ffmpeg():
    try:
        subprocess.run(
            ["ffmpeg", "-version"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=True
        )
    except Exception:
        print("找不到 ffmpeg，brew install ffmpeg")

def normalize_audio(input_mp3: Path, output_mp3: Path,target_loudness: str):
    cmd = [
        "ffmpeg",
        "-y",
        "-i", str(input_mp3),
        "-af", f"loudnorm=I={target_loudness}:TP=-1.5:LRA=11",
        "-vn",
        "-acodec", "mp3",
        "-ab", "192k",
        str(output_mp3)
    ]

    subprocess.run(
        cmd,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
