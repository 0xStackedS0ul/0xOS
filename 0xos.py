import os
import subprocess
import sys

def print_banner():
    print("\n🧠  0xOS — Stacked Tools Terminal\n")

def install_requirements():
    print("📦 Checking requirements...")

    try:
        import yt_dlp
    except ImportError:
        print("⬇️ Installing yt-dlp...")
        subprocess.call([sys.executable, "-m", "pip", "install", "yt-dlp"])

def menu():
    print("\n🛠️  Available Tools:\n")
    print("1) 🎧 Downloader (YouTube audio/video)")
    print("0) ❌ Exit")

    return input("\n🔢 Your choice: ")

def run_downloader():
    repo = "https://github.com/0xStackedS0ul/downloader_audio-video.git"
    folder = "downloader_audio-video"

    if not os.path.exists(folder):
        print("⬇️ Cloning downloader repository...")
        subprocess.call(["git", "clone", repo])
    os.chdir(folder)
    subprocess.call(["python", "downloader_audio-video.py"])

def main():
    print_banner()
    install_requirements()

    while True:
        choice = menu()
        if choice == "1":
            run_downloader()
        elif choice == "0":
            print("👋 Bye!")
            break
        else:
            print("❗ Unknown option. Try again.")

if __name__ == "__main__":
    main()
