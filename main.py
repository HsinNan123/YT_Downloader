import yt_dlp
import whisper
import subprocess
import re
import os
import translators as ts
import requests
import argparse

def sanitize_filename(filename):
    """
    Sanitizes a string to be used as a valid filename by removing or replacing invalid characters.
    """
    # Remove all non-alphanumeric characters
    sanitized = re.sub(r'[^a-zA-Z0-9\s]', '', filename)
    # Replace spaces with underscores
    sanitized = re.sub(r'\s+', '_', sanitized)
    return sanitized

def get_video_info(url):
    """
    Gets the video title, sanitized filename, thumbnail URL, and description from a YouTube URL.
    """
    ydl_opts = {'quiet': True}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info_dict = ydl.extract_info(url, download=False)
        title = info_dict.get('title', 'video')
        sanitized_title = sanitize_filename(title)
        return sanitized_title, info_dict.get('thumbnail'), info_dict.get('description')

def translate_title(title):
    """
    Translates a title to English.
    """
    try:
        translated_title = ts.translate_text(title, to_language='en')
        sanitized_translated_title = sanitize_filename(translated_title)
        return sanitized_translated_title
    except Exception as e:
        print(f"Could not translate title: {e}")
        return "translated_video"

def save_metadata(folder_path, description):
    """
    Saves the description to a metadata.md file.
    """
    with open(os.path.join(folder_path, "metadata.md"), "w", encoding="utf-8") as f:
        f.write(f"# Description\n\n")
        f.write(f"{description}")

def download_thumbnail(thumbnail_url, folder_path, filename):
    """
    Downloads the thumbnail image and saves it as a JPG file.
    """
    print(f"Downloading thumbnail: {filename}.jpg")
    try:
        response = requests.get(thumbnail_url, stream=True)
        response.raise_for_status()  # Raise an exception for bad status codes
        with open(os.path.join(folder_path, f"{filename}.jpg"), 'wb') as out_file:
            for chunk in response.iter_content(chunk_size=8192):
                out_file.write(chunk)
        print("Thumbnail download complete.")
    except requests.exceptions.RequestException as e:
        print(f"Error downloading thumbnail: {e}")

def download_video(url, folder_path, filename):
    """
    Downloads a YouTube video in 720p.
    """
    print(f"Downloading video: {filename}.mp4")
    ydl_opts = {
        'format': 'bestvideo[height<=720][ext=mp4][vcodec^=avc1]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'outtmpl': os.path.join(folder_path, f'{filename}.mp4'),
        'verbose': True,
        'overwrites': True,
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
    print("Video download complete.")

def extract_audio(folder_path, video_filename, audio_filename):
    """
    Extracts audio from a video file and saves it as an MP3.
    """
    print(f"Extracting audio: {audio_filename}.mp3")
    command = [
        'ffmpeg',
        '-i', os.path.join(folder_path, f'{video_filename}.mp4'),
        '-q:a', '0',
        '-map', 'a',
        os.path.join(folder_path, f'{audio_filename}.mp3')
    ]
    subprocess.run(command, check=True)
    print("Audio extraction complete.")

def transcribe_audio(folder_path, audio_filename, transcript_filename):
    """
    Transcribes an audio file with timestamps and saves it as a Markdown file.
    """
    print(f"Transcribing audio: {transcript_filename}.md")
    try:
        model = whisper.load_model("medium")
        result = model.transcribe(os.path.join(folder_path, f"{audio_filename}.mp3"), language='zh', verbose=True)
        
        with open(os.path.join(folder_path, f"{transcript_filename}.md"), "w", encoding="utf-8") as f:
            for segment in result["segments"]:
                start_time = segment["start"]
                end_time = segment["end"]
                text = segment["text"]
                f.write(f"[{start_time:.2f} - {end_time:.2f}] {text}\n")
        
        print(f"Transcription complete. Saved to {transcript_filename}.md")
        
    except Exception as e:
        print(f"An error occurred during transcription: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Download YouTube video, extract audio, and transcribe.")
    parser.add_argument("youtube_url", help="The URL of the YouTube video to process.")
    args = parser.parse_args()

    youtube_url = args.youtube_url
    
    try:
        sanitized_original_title, thumbnail_url, video_description = get_video_info(youtube_url)
        
        translated_title = translate_title(sanitized_original_title)
        
        os.makedirs(translated_title, exist_ok=True)
        
        save_metadata(translated_title, video_description)
        download_thumbnail(thumbnail_url, translated_title, translated_title)
        
        download_video(youtube_url, translated_title, translated_title)
        extract_audio(translated_title, translated_title, translated_title)
        transcribe_audio(translated_title, translated_title, translated_title)
        
        print("\nAll processes complete!")
        
    except Exception as e:
        print(f"\nAn error occurred: {e}")