# 🚀 Deployment Guide

This guide covers different deployment options for the AI Meeting Summarizer.

## 📋 Table of Contents

1. [Local Deployment](#local-deployment)
2. [Streamlit Cloud](#streamlit-cloud)
3. [Docker Deployment](#docker-deployment)
4. [Render.com](#rendercom)
5. [Hugging Face Spaces](#hugging-face-spaces)

---

## 🏠 Local Deployment

### Windows

1. **Quick Start (Recommended)**
   ```bash
   # Double-click run.bat or execute:
   run.bat
   ```

2. **Manual Start**
   ```bash
   # Create virtual environment
   python -m venv venv
   venv\Scripts\activate
   
   # Install dependencies
   pip install -r requirements.txt
   
   # Run app
   streamlit run app.py
   ```

### macOS/Linux

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run app
streamlit run app.py
```

### Prerequisites

- Python 3.8+
- FFmpeg installed
- Ollama running locally (`ollama serve`)
- Model downloaded (`ollama pull llama3`)

---

## ☁️ Streamlit Cloud

### Setup

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin <your-repo-url>
   git push -u origin main
   ```

2. **Deploy**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with GitHub
   - Click "New app"
   - Select your repository
   - Set main file: `app.py`
   - Click "Deploy"

3. **Add Secrets** (Optional for Zoom)
   - In Streamlit Cloud dashboard
   - Go to App Settings → Secrets
   - Add:
   ```toml
   ZOOM_ACCOUNT_ID = "your_account_id"
   ZOOM_CLIENT_ID = "your_client_id"
   ZOOM_CLIENT_SECRET = "your_client_secret"
   ```

### Limitations

- **No Ollama**: Streamlit Cloud doesn't support running Ollama
- **Solution**: Use OpenAI API or other cloud LLM services
- **Whisper**: Works but limited by compute resources

### Alternative: Use OpenAI API

Update `services/ollama_service.py` to support OpenAI:

```python
import openai

class OllamaService:
    def __init__(self):
        self.use_openai = os.getenv("USE_OPENAI", "false").lower() == "true"
        if self.use_openai:
            openai.api_key = os.getenv("OPENAI_API_KEY")
    
    def summarize(self, transcript):
        if self.use_openai:
            # Use OpenAI API
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": f"Summarize: {transcript}"}]
            )
            return response.choices[0].message.content
        else:
            # Use Ollama (local)
            return self.generate(prompt)
```

---

## 🐳 Docker Deployment

### Create Dockerfile

```dockerfile
FROM python:3.10-slim

WORKDIR /app

# Install FFmpeg
RUN apt-get update && apt-get install -y ffmpeg && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy app
COPY . .

# Expose port
EXPOSE 8501

# Health check
HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

# Run app
ENTRYPOINT ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Build and Run

```bash
# Build image
docker build -t meeting-summarizer .

# Run container
docker run -p 8501:8501 meeting-summarizer
```

### Docker Compose (with Ollama)

Create `docker-compose.yml`:

```yaml
version: '3.8'

services:
  app:
    build: .
    ports:
      - "8501:8501"
    environment:
      - OLLAMA_URL=http://ollama:11434
    depends_on:
      - ollama
  
  ollama:
    image: ollama/ollama
    ports:
      - "11434:11434"
    volumes:
      - ollama_data:/root/.ollama

volumes:
  ollama_data:
```

Run:
```bash
docker-compose up
```

---

## 🌐 Render.com

### Setup

1. **Create `render.yaml`**
   ```yaml
   services:
     - type: web
       name: meeting-summarizer
       env: python
       buildCommand: pip install -r requirements.txt
       startCommand: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
       envVars:
         - key: PYTHON_VERSION
           value: 3.10.0
   ```

2. **Deploy**
   - Push to GitHub
   - Go to [render.com](https://render.com)
   - New → Web Service
   - Connect repository
   - Deploy

3. **Add Environment Variables**
   - In Render dashboard
   - Add Zoom credentials if needed

### Limitations

- Free tier has limited resources
- Ollama not supported (use OpenAI alternative)

---

## 🤗 Hugging Face Spaces

### Setup

1. **Create Space**
   - Go to [huggingface.co/spaces](https://huggingface.co/spaces)
   - New Space → Streamlit
   - Name your space

2. **Add Files**
   ```
   .
   ├── app.py
   ├── requirements.txt
   ├── services/
   ├── ui/
   └── utils/
   ```

3. **Create `README.md`** (Space config)
   ```yaml
   ---
   title: AI Meeting Summarizer
   emoji: 🎯
   colorFrom: blue
   colorTo: purple
   sdk: streamlit
   sdk_version: 1.31.0
   app_file: app.py
   pinned: false
   ---
   
   # AI Meeting Summarizer
   
   Transform meetings into actionable insights!
   ```

4. **Push to Space**
   ```bash
   git remote add space https://huggingface.co/spaces/<username>/<space-name>
   git push space main
   ```

### Limitations

- No Ollama support
- Limited compute on free tier
- Use smaller Whisper models

---

## 🔧 Production Considerations

### Security

1. **Environment Variables**
   - Never commit `.env` file
   - Use secrets management
   - Rotate API keys regularly

2. **API Rate Limiting**
   - Implement rate limiting
   - Add authentication if public

3. **File Upload Security**
   - Validate file types
   - Scan for malware
   - Limit file sizes

### Performance

1. **Caching**
   - Cache Whisper models
   - Cache processed transcripts
   - Use Redis for session storage

2. **Async Processing**
   - Use Celery for background tasks
   - Queue long-running jobs
   - Send email notifications

3. **Scaling**
   - Use load balancer
   - Multiple app instances
   - Separate Ollama server

### Monitoring

1. **Logging**
   ```python
   import logging
   logging.basicConfig(level=logging.INFO)
   logger = logging.getLogger(__name__)
   ```

2. **Error Tracking**
   - Sentry integration
   - Custom error pages
   - User feedback forms

3. **Analytics**
   - Track usage metrics
   - Monitor processing times
   - User behavior analysis

---

## 📊 Comparison Table

| Platform | Cost | Ollama | Whisper | Ease | Best For |
|----------|------|--------|---------|------|----------|
| Local | Free | ✅ | ✅ | Easy | Development |
| Streamlit Cloud | Free | ❌ | ⚠️ | Easy | Demos |
| Docker | Variable | ✅ | ✅ | Medium | Production |
| Render | $7+/mo | ❌ | ⚠️ | Easy | Small teams |
| HF Spaces | Free | ❌ | ⚠️ | Easy | Sharing |

**Legend:**
- ✅ Full support
- ⚠️ Limited support
- ❌ Not supported

---

## 🆘 Troubleshooting

### Port Already in Use
```bash
# Find process using port 8501
netstat -ano | findstr :8501

# Kill process (Windows)
taskkill /PID <process_id> /F

# Or use different port
streamlit run app.py --server.port=8502
```

### Ollama Connection Failed
```bash
# Check if Ollama is running
curl http://localhost:11434/api/tags

# Start Ollama
ollama serve

# Pull model
ollama pull llama3
```

### Memory Issues
- Use smaller Whisper model (tiny/base)
- Limit file upload size
- Increase Docker memory limit

---

## 📞 Support

For deployment issues:
1. Check logs: `streamlit run app.py --logger.level=debug`
2. Open GitHub issue
3. Check documentation

---

**Happy Deploying! 🚀**
