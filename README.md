# YouTube Video Downloader

a simple command-line tool to download youtube videos and playlists with ease.

## features

- download single videos or entire playlists
- multiple quality options (best, 720p, 480p)
- audio-only downloads (mp3 format)
- progress tracking with speed and eta
- clean terminal interface with colors
- automatic organization in downloads folder

## installation

1. clone this repository
```bash
git clone https://github.com/yourusername/youtube-downloader.git
cd youtube-downloader
```

2. install dependencies
```bash
pip install -r requirements.txt
```

note: ffmpeg is required for audio conversion. download from https://ffmpeg.org/download.html

## usage

run the script:
```bash
python main.py
```

follow the prompts:
1. paste youtube url (video or playlist)
2. choose quality/format
3. wait for download to complete

downloaded files will be in the `downloads` folder.

## requirements

- python 3.7+
- yt-dlp
- colorama
- ffmpeg (for audio extraction)

## disclaimer

this tool is for personal use only. respect youtube's terms of service and copyright laws.

## license

mit license - feel free to use and modify
```

**.gitignore:**
```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/

# Downloads
downloads/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db"# youtube-downloader" 
