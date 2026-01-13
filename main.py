import os
from datetime import datetime
from pathlib import Path
from downloader.utils import read_urls,download_youtube_audio_list,download_youtube_audio_one
from strengthen.utils import ensure_ffmpeg,normalize_audio

BASE_DIR = Path("/Users/prince_lego/Documents/program/YouTube_to_MP3")   
TARGET_LOUDNESS = "-14"       


def main_download(now):
    output_dir = BASE_DIR / f"SwimAudio_{now}"
    urls_file = "urls.txt"

    urls = read_urls(urls_file)
    download_youtube_audio_list(urls, output_dir)
    #download_youtube_audio_one(urls, output_dir)

    mp3_files = list(output_dir.glob("*.mp3"))
    print(
        f"\n全部下載完成。\n"
        f"{len(urls)} 個項目共 {len(mp3_files)} 個 MP3 檔。\n"
        f"檔案在 {output_dir}"
    )

def main_strengthen(now):
    ensure_ffmpeg()
    output_dir = BASE_DIR / f"SwimAudio_strengthen_{now}"
    input_dir = BASE_DIR / f"SwimAudio_{now}"


    output_dir.mkdir(exist_ok=True)
    mp3_files = sorted(input_dir.glob("*.mp3"))

    total = len(mp3_files)

    if total == 0:
        print("找不到 mp3 檔案")
        return

    print(f"開始強化共 {total} 個檔案\n")

    for i, mp3 in enumerate(mp3_files, start=1):
        out_file = output_dir / mp3.name
        print(f"處理中 {i}/{total}：{mp3.name}")
        normalize_audio(mp3, out_file, TARGET_LOUDNESS)

    print(f"\n強化後檔案存在：{output_dir}/")

if __name__ == "__main__":
    now = datetime.now().strftime("%Y%m%d_%H%M%S")
    main_download(now)
    main_strengthen(now)