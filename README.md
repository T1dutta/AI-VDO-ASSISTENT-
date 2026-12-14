# AI-VDO-ASSISTENT-

An AI-powered video and meeting assistant built with Python, Streamlit, OpenAI Whisper, Sarvam AI, LangChain, Mistral AI, and ChromaDB.

## Features

- **Media Ingestion:** Download audio from YouTube URLs (`yt-dlp`) or convert local audio/video files (`pydub` + `ffmpeg`).
- **Transcription:** Local English transcription with OpenAI Whisper or Hinglish-to-English speech translation with Sarvam AI.
- **Meeting Intelligence:** Automatic title generation, map-reduce summarization, and extraction of action items, key decisions, and open questions via Mistral (`mistral-small-latest`).
- **RAG Q&A Chat:** Semantic search over the transcript with `all-MiniLM-L6-v2` embeddings and ChromaDB.

## Setup

1. **Create and activate a Python 3.12 virtual environment, then install dependencies:**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\pip.exe install -r Requirements.txt
   ```
2. **Install FFmpeg** (required for `yt-dlp`, `pydub`, and `whisper`):
   ```powershell
   winget install Gyan.FFmpeg
   ```
3. **Configure environment variables:**
   ```powershell
   Copy-Item .env.example .env
   ```
   Set `MISTRAL_API_KEY` (and `SARVAM_API_KEY` if using Hinglish) in `.env`.

## Run

- **Streamlit UI:**
  ```powershell
  .\.venv\Scripts\streamlit.exe run app.py
  ```
- **CLI:**
  ```powershell
  .\.venv\Scripts\python.exe main.py
  ```
