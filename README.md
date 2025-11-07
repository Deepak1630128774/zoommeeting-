# 🎯 AI Meeting Summarizer

A powerful AI-powered web application that transforms meeting recordings into actionable insights using Streamlit, Whisper (STT), and Ollama (LLM).

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.31-red)
![License](https://img.shields.io/badge/License-MIT-green)

## ✨ Features

### 🎤 Dual Input Modes
- **Zoom Cloud Recording**: Connect via Zoom API to fetch recordings and transcripts
- **Manual Upload**: Support for `.mp4`, `.m4a`, `.wav`, and `.mp3` files

### 🤖 AI-Powered Analysis
- **Automatic Transcription**: Uses OpenAI's Whisper for accurate speech-to-text
- **Intelligent Summarization**: Leverages Ollama (Llama 3/Mistral) for:
  - Meeting Agenda extraction
  - Key Discussion Highlights
  - Action Items with assignees
  - Key Decisions
  - Executive Summary
  - Attendees Overview

### 📧 Email Integration
- One-click email preview with pre-filled content
- Editable To/CC fields
- Professional formatting

### 🎨 Modern UI
- Beautiful gradient designs
- Responsive layout
- Intuitive navigation
- Real-time status indicators

## 🚀 Quick Start

### Prerequisites

1. **Python 3.8+**
2. **FFmpeg** (for audio processing)
   ```bash
   # Windows (using Chocolatey)
   choco install ffmpeg
   
   # macOS
   brew install ffmpeg
   
   # Linux
   sudo apt install ffmpeg
   ```

3. **Ollama** (for LLM)
   - Download from [ollama.ai](https://ollama.ai)
   - Install and run:
   ```bash
   ollama pull llama3
   ollama serve
   ```

### Installation

1. **Clone the repository**
   ```bash
   cd "d:\Zoom Meeting summerier"
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # Windows
   .\venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment** (optional)
   ```bash
   cp .env.example .env
   # Edit .env with your Zoom API credentials
   ```

### Running the App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## 🔧 Configuration

### Zoom API Setup

1. Go to [Zoom App Marketplace](https://marketplace.zoom.us/)
2. Create a Server-to-Server OAuth app
3. Get your credentials:
   - Account ID
   - Client ID
   - Client Secret
4. Add these in the app's sidebar or `.env` file

### Model Configuration

**Whisper Models** (size vs accuracy):
- `tiny`: Fastest, least accurate
- `base`: Good balance
- `small`: **Recommended** - Good accuracy, reasonable speed
- `medium`: High accuracy, slower
- `large`: Best accuracy, slowest

**Ollama Models**:
- `llama3`: **Recommended** - Fast and accurate
- `mistral`: Good alternative
- `llama2`: Older but stable

## 📁 Project Structure

```
d:\Zoom Meeting summerier\
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── README.md                  # This file
├── services/
│   ├── __init__.py
│   ├── whisper_service.py    # Whisper transcription service
│   ├── ollama_service.py     # Ollama LLM service
│   └── zoom_service.py       # Zoom API integration
├── ui/
│   ├── __init__.py
│   ├── styles.py             # Custom CSS styles
│   └── components.py         # Reusable UI components
└── utils/
    ├── __init__.py
    └── email_generator.py    # Email formatting utilities
```

## 🎯 Usage Guide

### Processing a Zoom Recording

1. Configure Zoom API credentials in the sidebar
2. Go to "📥 Process Meeting" tab
3. Select "🔗 Zoom Link"
4. Paste your Zoom recording link or meeting ID
5. Click "🚀 Process Zoom"
6. View results in "📊 Summary" tab

### Processing an Uploaded File

1. Go to "📥 Process Meeting" tab
2. Select "📁 Upload File"
3. Upload your audio/video file
4. Click "🚀 Process File"
5. View results in "📊 Summary" tab

### Sending Email Summary

1. After processing, go to "📊 Summary" tab
2. Click "📧 Preview Email"
3. Your default email client will open with pre-filled content
4. Edit recipients and send

## 🔒 Security Notes

- Never commit `.env` file with real credentials
- Zoom API credentials are stored only in session
- All processing happens locally
- No data is sent to external servers (except Zoom API)

## 🐛 Troubleshooting

### Ollama Connection Failed
```bash
# Make sure Ollama is running
ollama serve

# Check if model is installed
ollama list

# Pull model if needed
ollama pull llama3
```

### FFmpeg Not Found
```bash
# Verify FFmpeg installation
ffmpeg -version

# Reinstall if needed (Windows)
choco install ffmpeg
```

### Whisper Model Download Issues
- First run downloads the model (can take time)
- Requires stable internet connection
- Models are cached locally after first download

### Zoom API Errors
- Verify credentials are correct
- Check if recording is available (not expired)
- Ensure you have proper permissions

## 🚀 Deployment Options

### Local Deployment
```bash
streamlit run app.py
```

### Streamlit Cloud
1. Push code to GitHub
2. Connect to [Streamlit Cloud](https://streamlit.io/cloud)
3. Deploy with one click
4. Add secrets in dashboard

### Docker (Coming Soon)
```bash
docker build -t meeting-summarizer .
docker run -p 8501:8501 meeting-summarizer
```

## 🛠️ Tech Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| Frontend | Streamlit | Web UI framework |
| Transcription | OpenAI Whisper | Speech-to-text |
| Summarization | Ollama (Llama 3) | Local LLM |
| Meeting Data | Zoom REST API | Cloud recordings |
| Email | mailto protocol | Email integration |

## 📝 License

MIT License - feel free to use for personal or commercial projects

## 🤝 Contributing

Contributions welcome! Please feel free to submit a Pull Request.

## 📧 Support

For issues and questions, please open an issue on GitHub.

## 🎉 Acknowledgments

- OpenAI for Whisper
- Ollama team for local LLM support
- Streamlit for the amazing framework
- Zoom for API access

---

**Made with ❤️ using AI-powered tools**
