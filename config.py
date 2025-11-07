"""
Configuration settings for AI Meeting Summarizer
"""
import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).parent

# Whisper settings
WHISPER_MODEL_DEFAULT = "small"
WHISPER_MODELS = ["tiny", "base", "small", "medium", "large"]

# Ollama settings
OLLAMA_URL_DEFAULT = "http://localhost:11434"
OLLAMA_MODEL_DEFAULT = "llama3"
OLLAMA_TIMEOUT = 300  # seconds

# Zoom API settings
ZOOM_API_BASE_URL = "https://api.zoom.us/v2"
ZOOM_OAUTH_URL = "https://zoom.us/oauth/token"

# File upload settings
ALLOWED_EXTENSIONS = [".mp4", ".m4a", ".wav", ".mp3", ".avi", ".mov"]
MAX_FILE_SIZE_MB = 500

# Email settings
EMAIL_SUBJECT_TEMPLATE = "Meeting Summary - {title}"

# UI settings
APP_TITLE = "AI Meeting Summarizer"
APP_ICON = "🎯"
PAGE_LAYOUT = "wide"

# Temp directory for processing
TEMP_DIR = BASE_DIR / "temp"
TEMP_DIR.mkdir(exist_ok=True)
