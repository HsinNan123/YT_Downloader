# YouTube Video Downloader and Transcriber

## 1. Purpose

This application downloads a YouTube video, extracts its audio, and transcribes the audio to a text file. It also downloads the video's thumbnail and saves the video's description to a metadata file. The application is designed to be run from the command line and takes a YouTube video URL as input.

## 2. Tools

### Code base
*   Python

### Libraries and Dependencies
*   **`yt-dlp`**: For downloading YouTube videos.
*   **`openai-whisper`**: For transcribing audio.
*   **`translators`**: For translating text.
*   **`requests`**: For downloading the thumbnail.
*   **`ffmpeg`**: For extracting audio from video.

### Pre-installation
1.  Install Python from [python.org](https://www.python.org/).
2.  Install the required Python libraries using pip:
    ```bash
    pip install yt-dlp openai-whisper translators requests
    ```
3.  Install `ffmpeg` from [ffmpeg.org](https://ffmpeg.org/) and ensure it is in your system's PATH.

## 3. Playbook

### Input
A YouTube video URL.

### Output
A folder named after the sanitized and translated title of the video, containing:
*   The video file (`.mp4`).
*   The thumbnail image (`.jpg`).
*   The audio file (`.mp3`).
*   The transcript file (`.md`).
*   A metadata file with the video's description (`metadata.md`).

### How to run
```bash
python main.py <youtube_video_url>
```
**Example:**
```bash
python main.py https://www.youtube.com/watch?v=jGhobd9nGoU
```

### Key Parameters
*   **`youtube_url`**: The URL of the YouTube video to process. This is a required command-line argument.
*   **`language` in `transcribe_audio`**: The language of the audio to be transcribed. Currently set to `'zh'` (Chinese). To change this, modify the `language` parameter in the `transcribe_audio` function in `main.py`.
*   **`to_language` in `translate_title`**: The language to translate the title to. Currently set to `'en'` (English). To change this, modify the `to_language` parameter in the `translate_title` function in `main.py`.
