# ⚡ Quick Start Guide

Get your AI Meeting Summarizer running in 5 minutes!

## 🎯 Prerequisites Checklist

Before starting, ensure you have:

- [ ] **Python 3.8+** installed
- [ ] **FFmpeg** installed
- [ ] **Ollama** installed and running
- [ ] **Git** (optional, for cloning)

---

## 🚀 Installation Steps

### Step 1: Install FFmpeg

**Windows (using Chocolatey):**
```bash
choco install ffmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

**Linux:**
```bash
sudo apt update
sudo apt install ffmpeg
```

Verify installation:
```bash
ffmpeg -version
```

### Step 2: Install Ollama

1. Download from [ollama.ai](https://ollama.ai)
2. Install the application
3. Open terminal and run:
```bash
ollama serve
```

4. In another terminal, pull the model:
```bash
ollama pull llama3
```

Verify Ollama is running:
```bash
curl http://localhost:11434/api/tags
```

### Step 3: Set Up the Application

**Option A: Quick Start (Windows)**
```bash
# Simply double-click run.bat
# Or in terminal:
run.bat
```

**Option B: Manual Setup**

1. **Navigate to project directory:**
   ```bash
   cd "d:\Zoom Meeting summerier"
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment:**
   
   **Windows:**
   ```bash
   venv\Scripts\activate
   ```
   
   **macOS/Linux:**
   ```bash
   source venv/bin/activate
   ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   
   This will install:
   - Streamlit (web framework)
   - OpenAI Whisper (transcription)
   - PyTorch (ML backend)
   - Requests (API calls)

5. **Run the application:**
   ```bash
   streamlit run app.py
   ```

6. **Open your browser:**
   - The app will automatically open at `http://localhost:8501`
   - If not, manually navigate to that URL

---

## 🎬 First Run

### Test with File Upload

1. **Go to "📥 Process Meeting" tab**

2. **Select "📁 Upload Meeting File"**

3. **Upload a test file:**
   - Use any `.mp4`, `.m4a`, or `.wav` file
   - Even a short 30-second recording works!

4. **Click "🚀 Process File"**

5. **Wait for processing:**
   - Transcription: 1-5 minutes (depends on file length)
   - Summarization: 10-30 seconds

6. **View results in "📊 Summary" tab**

### Test with Zoom (Optional)

1. **Configure Zoom API** (in sidebar):
   - Get credentials from [Zoom Marketplace](https://marketplace.zoom.us/)
   - Create a Server-to-Server OAuth app
   - Copy Account ID, Client ID, and Client Secret

2. **Paste credentials** in sidebar

3. **Enter Zoom meeting link** in Process Meeting tab

4. **Process and view results**

---

## 🎨 UI Overview

### Sidebar
- **Zoom API Settings**: Configure Zoom credentials
- **Model Settings**: Choose Whisper and Ollama models
- **Service Status**: Check if services are running

### Process Meeting Tab
- **Input Method**: Choose Zoom link or file upload
- **Process Button**: Start transcription and summarization
- **Status Updates**: Real-time progress tracking

### Summary Tab
- **Meeting Agenda**: Extracted agenda
- **Key Highlights**: Important discussion points
- **Action Items**: Tasks and assignments
- **Key Decisions**: Decisions made
- **Executive Summary**: Overall summary
- **Attendees**: List of participants (Zoom only)
- **Email Button**: Send summary via email
- **Transcript**: View full transcript

---

## 🔧 Configuration

### Whisper Models

Choose based on your needs:

| Model | Speed | Accuracy | Use Case |
|-------|-------|----------|----------|
| tiny | ⚡⚡⚡⚡⚡ | ⭐⭐ | Quick tests |
| base | ⚡⚡⚡⚡ | ⭐⭐⭐ | Fast processing |
| small | ⚡⚡⚡ | ⭐⭐⭐⭐ | **Recommended** |
| medium | ⚡⚡ | ⭐⭐⭐⭐⭐ | High accuracy |
| large | ⚡ | ⭐⭐⭐⭐⭐ | Best quality |

**Recommendation**: Start with `small` for best balance.

### Ollama Models

Available models:
- **llama3** (Recommended): Fast and accurate
- **mistral**: Good alternative
- **llama2**: Stable, older version

Change model in sidebar or run:
```bash
ollama pull mistral
```

---

## 📧 Email Integration

The app uses `mailto:` protocol to open your default email client.

**Supported email clients:**
- Outlook
- Gmail (desktop app)
- Apple Mail
- Thunderbird
- Windows Mail

**How it works:**
1. Click "📧 Open Email Client"
2. Your email app opens with pre-filled content
3. Edit recipients and send

**Note**: Web-based email (Gmail in browser) may not work. Use desktop app or copy the summary manually.

---

## 🐛 Common Issues

### Issue: "Ollama connection failed"

**Solution:**
```bash
# Start Ollama in a separate terminal
ollama serve

# Verify it's running
curl http://localhost:11434/api/tags
```

### Issue: "FFmpeg not found"

**Solution:**
```bash
# Install FFmpeg
# Windows:
choco install ffmpeg

# macOS:
brew install ffmpeg

# Linux:
sudo apt install ffmpeg

# Restart terminal after installation
```

### Issue: "Module not found"

**Solution:**
```bash
# Ensure virtual environment is activated
# Windows:
venv\Scripts\activate

# Then reinstall
pip install -r requirements.txt
```

### Issue: "Port 8501 already in use"

**Solution:**
```bash
# Use different port
streamlit run app.py --server.port=8502

# Or kill existing process
# Windows:
netstat -ano | findstr :8501
taskkill /PID <process_id> /F
```

### Issue: Slow transcription

**Solutions:**
- Use smaller Whisper model (tiny/base)
- Use shorter audio files for testing
- Ensure GPU is available (if you have one)
- Close other applications

---

## 💡 Tips & Tricks

### 1. Speed Up Processing
- Use `tiny` or `base` Whisper model for quick tests
- Process shorter clips first
- Keep Ollama running in background

### 2. Better Summaries
- Use clear audio recordings
- Ensure speakers are audible
- Longer meetings = better context for AI

### 3. Zoom Integration
- Cloud recordings work best
- Ensure recording has transcript enabled
- Check Zoom API permissions

### 4. Email Formatting
- Preview summary before sending
- Edit action items if needed
- Add custom notes in email body

---

## 📊 Example Workflow

1. **Morning standup recorded** (15 min)
2. **Upload to app** (30 seconds)
3. **Transcribe** (2-3 minutes)
4. **Generate summary** (20 seconds)
5. **Email to team** (10 seconds)

**Total time**: ~4 minutes vs 15+ minutes manual notes!

---

## 🎓 Next Steps

- [ ] Process your first meeting
- [ ] Customize Whisper model
- [ ] Set up Zoom API (optional)
- [ ] Share summaries with team
- [ ] Explore deployment options (see DEPLOYMENT.md)

---

## 📚 Additional Resources

- **Full Documentation**: See README.md
- **Deployment Guide**: See DEPLOYMENT.md
- **Whisper Docs**: [OpenAI Whisper](https://github.com/openai/whisper)
- **Ollama Docs**: [Ollama.ai](https://ollama.ai)
- **Streamlit Docs**: [Streamlit.io](https://streamlit.io)

---

## 🆘 Need Help?

1. Check the troubleshooting section above
2. Review error messages carefully
3. Check service status in sidebar
4. Open GitHub issue with:
   - Error message
   - Steps to reproduce
   - System info (OS, Python version)

---

**You're all set! 🎉 Start summarizing meetings now!**

Run: `streamlit run app.py` or `run.bat`
