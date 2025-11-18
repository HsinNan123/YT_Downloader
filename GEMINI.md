# YouTube Video Processing Pipeline

## 1. Project Objective

The primary goal of this repository is to download a YouTube video and process it into several formats. The core script `main.py` automates the following workflow:

1.  Fetches video metadata (title, description, thumbnail) from a given YouTube URL.
2.  Translates the video title into English.
3.  Creates a new directory named after the translated title.
4.  Saves the video's description into a `metadata.md` file within the new directory.
5.  Downloads the video's thumbnail and saves it as a JPG file.
6.  Downloads the video itself (up to 720p resolution).
7.  Extracts the audio from the video into an MP3 file using `ffmpeg`.
8.  Transcribes the audio into a timestamped Markdown file using `whisper`.

## 2. Core Components & Key Libraries

-   **Entry Point**: `main.py` is the single script that orchestrates the entire pipeline.
-   **Key Libraries**:
    -   `yt_dlp`: For downloading the YouTube video and extracting its metadata.
    -   `whisper`: For audio transcription (specifically OpenAI's Whisper model).
    -   `translators`: For translating text.
    -   `requests`: For downloading the thumbnail.
    -   `subprocess`: To execute external commands, specifically `ffmpeg`.

## 3. Dependencies & Installation

The script requires several Python libraries and an external program (`ffmpeg`).

### Python Libraries

Install the required Python packages using pip:

```bash
pip install yt-dlp openai-whisper translators requests
```

### External Programs

-   **ffmpeg**: This script calls `ffmpeg` to extract audio. You must have `ffmpeg` installed and available in your system's PATH. You can download it from [ffmpeg.org](https://ffmpeg.org/download.html).

## 4. How to Execute

The script is designed to be run directly from the command line.

**To run the pipeline:**

```bash
python main.py <youtube_video_url>
```

**Example:**
```bash
python main.py https://www.youtube.com/watch?v=jGhobd9nGoU
```

## 5. Agent Task Workflow

As an LLM agent, your primary tasks will involve modifying and running this script.

### Example Task: Process a new YouTube video.

1.  **Identify the target URL**: The user will provide a new YouTube URL.
2.  **Execute the script**: Use `run_shell_command` to run `python main.py <youtube_video_url>`.
3.  **Report the outcome**: Inform the user that the process is complete and list the created files in the new directory.

### Example Task: Change the transcription language.

1.  **Identify the target language**: The user will specify a new language (e.g., 'en' for English).
2.  **Read `main.py`**: Use `read_file` to get the script content.
3.  **Modify the `transcribe_audio` call**: Locate the `model.transcribe(...)` call and change the `language` parameter.
    -   **From**: `result = model.transcribe(..., language='zh', ...)`
    -   **To**: `result = model.transcribe(..., language='en', ...)`
4.  **Execute and report**: Run the script and inform the user of the result.

## 6. Important Considerations

-   **Dependencies**: The script requires `yt-dlp`, `openai-whisper`, `translators`, `requests`, and `ffmpeg`. Ensure these are installed in the environment.
-   **File System Operations**: The script creates directories and files. Be aware of the output path, which is based on the translated video title.
-   **Parameters**: The `youtube_url` is now passed as a command-line argument. Other parameters like output format and transcription language can be modified directly in `main.py`.