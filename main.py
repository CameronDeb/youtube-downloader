import os
import sys
from yt_dlp import YoutubeDL
from colorama import Fore, Style, init

init(autoreset=True)

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    banner = f"""
{Fore.CYAN}╔═══════════════════════════════════════╗
║     YouTube Video Downloader          ║
║         Made with Python              ║
╚═══════════════════════════════════════╝{Style.RESET_ALL}
    """
    print(banner)

def download_video(url, quality='best', audio_only=False, output_path='downloads'):
    if not os.path.exists(output_path):
        os.makedirs(output_path)
    
    if audio_only:
        ydl_opts = {
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'outtmpl': f'{output_path}/%(title)s.%(ext)s',
            'progress_hooks': [progress_hook],
        }
    else:
        ydl_opts = {
            'format': f'bestvideo[height<={quality}]+bestaudio/best[height<={quality}]',
            'outtmpl': f'{output_path}/%(title)s.%(ext)s',
            'progress_hooks': [progress_hook],
            'merge_output_format': 'mp4',
        }
    
    try:
        with YoutubeDL(ydl_opts) as ydl:
            print(f"\n{Fore.YELLOW}Fetching video info...{Style.RESET_ALL}")
            info = ydl.extract_info(url, download=False)
            
            if 'entries' in info:
                print(f"{Fore.GREEN}Playlist detected: {info['title']}")
                print(f"Total videos: {len(info['entries'])}{Style.RESET_ALL}\n")
            else:
                print(f"{Fore.GREEN}Video: {info['title']}{Style.RESET_ALL}\n")
            
            ydl.download([url])
            print(f"\n{Fore.GREEN}✓ Download completed successfully!{Style.RESET_ALL}")
            return True
    except Exception as e:
        print(f"\n{Fore.RED}✗ Error: {str(e)}{Style.RESET_ALL}")
        return False

def progress_hook(d):
    if d['status'] == 'downloading':
        percent = d.get('_percent_str', 'N/A')
        speed = d.get('_speed_str', 'N/A')
        eta = d.get('_eta_str', 'N/A')
        print(f"\r{Fore.CYAN}Downloading: {percent} | Speed: {speed} | ETA: {eta}{Style.RESET_ALL}", end='')
    elif d['status'] == 'finished':
        print(f"\n{Fore.YELLOW}Processing file...{Style.RESET_ALL}")

def main():
    clear_screen()
    print_banner()
    
    print(f"{Fore.YELLOW}Enter the YouTube URL (video or playlist):{Style.RESET_ALL}")
    url = input("> ").strip()
    
    if not url:
        print(f"{Fore.RED}No URL provided. Exiting...{Style.RESET_ALL}")
        return
    
    print(f"\n{Fore.YELLOW}Select download type:{Style.RESET_ALL}")
    print("1. Video (best quality)")
    print("2. Video (720p)")
    print("3. Video (480p)")
    print("4. Audio only (MP3)")
    
    choice = input("> ").strip()
    
    if choice == '1':
        download_video(url, quality='2160')
    elif choice == '2':
        download_video(url, quality='720')
    elif choice == '3':
        download_video(url, quality='480')
    elif choice == '4':
        download_video(url, audio_only=True)
    else:
        print(f"{Fore.RED}Invalid choice. Using best quality.{Style.RESET_ALL}")
        download_video(url)
    
    print(f"\n{Fore.CYAN}Files saved to 'downloads' folder{Style.RESET_ALL}")
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()