import os
import sys
import subprocess
from urllib.parse import urlparse, parse_qs, urlencode, urlunparse

def clean_youtube_url(url: str) -> str:
    """清理 YouTube 影片或播放列表 URL"""
    parsed = urlparse(url)
    query = parse_qs(parsed.query)

    # 影片 URL
    if "v" in query and "list" not in query:
        return urlunparse(parsed._replace(query=urlencode({"v": query["v"][0]})))
    
    # 播放列表 URL
    if "list" in query:
        return urlunparse(parsed._replace(query=urlencode({"list": query["list"][0]})))
    
    return url

def read_urls(file_path: str):
    with open(file_path, "r") as f:
        return [clean_youtube_url(line.strip()) for line in f if line.strip()]
    
def download_youtube_audio_list(urls, output_dir):
    
    os.makedirs(output_dir, exist_ok=True)
    for url in urls:
        print(f"\n開始下載: {url}")
        cmd = [
            sys.executable, "-m", "yt_dlp",
            "--yes-playlist",
            "-f", "bestaudio",
            "-x",
            "--audio-format", "mp3",
            "--audio-quality", "192k",
            "--newline",
            "--output", f"{output_dir}/%(title)s.%(ext)s",
            url
        ]
        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1
        )

        for line in process.stdout:
            line = line.rstrip()
            if line.startswith("[download] Downloading item"):
                print()
                print(line)
                continue
            if line.startswith("[download]"):
                if "Destination:" in line:
                    continue
                print(f"\r{line}   ", end="", flush=True)
        process.wait()
        if process.returncode != 0:
            print(f"下載失敗: {url}")
        print()

def download_youtube_audio_one(urls, output_dir):

    os.makedirs(output_dir, exist_ok=True)
    for i, url in enumerate(urls, 1):
        print(f"\n🎧 正在下載第 {i}/{len(urls)} 首: {url}")

        cmd = [
            sys.executable, "-m", "yt_dlp",
            "--no-playlist",
            "-f", "bestaudio",
            "-x",
            "--audio-format", "mp3",
            "--audio-quality", "192k",
            "--newline",  # 確保每個進度都換行
            "--output", f"{output_dir}/%(title)s.%(ext)s",
            url
        ]

        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1
        )

        last_line = ""
        for line in process.stdout:
            line = line.rstrip()
            if line.startswith("[download]"):
                # 用 '\r' 回到行首覆蓋，並 flush
                if "Destination:" in line:
                    continue  # 不印出檔案名稱
                print(f"\r{line}   ", end="", flush=True)
                last_line = line
        process.wait()
        if process.returncode != 0:
            print(f"下載失敗: {url}")
        print()  # 下載完成後換行