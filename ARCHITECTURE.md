# 🏗️ Architecture Overview

Visual guide to the AI Meeting Summarizer architecture.

## 🎯 System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE                           │
│                        (Streamlit App)                           │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │   Sidebar    │  │ Process Tab  │  │ Summary Tab  │         │
│  │              │  │              │  │              │         │
│  │ • Zoom API   │  │ • Zoom Link  │  │ • Agenda     │         │
│  │ • Models     │  │ • File Upload│  │ • Highlights │         │
│  │ • Status     │  │ • Process Btn│  │ • Actions    │         │
│  └──────────────┘  └──────────────┘  │ • Decisions  │         │
│                                       │ • Email      │         │
│                                       └──────────────┘         │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      APPLICATION LAYER                           │
│                          (app.py)                                │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  Session State Management                                 │  │
│  │  • summary, transcript, meeting_title, attendees         │  │
│  └──────────────────────────────────────────────────────────┘  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  Event Handlers                                           │  │
│  │  • Button clicks, file uploads, form submissions         │  │
│  └──────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                       SERVICE LAYER                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │   Whisper    │  │    Ollama    │  │     Zoom     │         │
│  │   Service    │  │   Service    │  │   Service    │         │
│  │              │  │              │  │              │         │
│  │ • Load Model │  │ • Connect    │  │ • Auth       │         │
│  │ • Transcribe │  │ • Generate   │  │ • Get Data   │         │
│  │ • Timestamps │  │ • Summarize  │  │ • Download   │         │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
└─────────────────────────────────────────────────────────────────┘
         │                    │                    │
         ▼                    ▼                    ▼
┌─────────────────────────────────────────────────────────────────┐
│                     EXTERNAL SERVICES                            │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │   Whisper    │  │    Ollama    │  │   Zoom API   │         │
│  │   (Local)    │  │  (localhost) │  │   (Cloud)    │         │
│  │              │  │              │  │              │         │
│  │ Port: N/A    │  │ Port: 11434  │  │ HTTPS        │         │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
└─────────────────────────────────────────────────────────────────┘
         │                    │                    │
         ▼                    ▼                    ▼
┌─────────────────────────────────────────────────────────────────┐
│                        DATA LAYER                                │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │ Audio Files  │  │   Models     │  │  API Tokens  │         │
│  │ (Temporary)  │  │  (Cached)    │  │  (Session)   │         │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🔄 Request Flow

### Scenario 1: File Upload

```
User uploads file
       │
       ▼
┌─────────────────┐
│ app.py          │
│ File Upload     │
│ Handler         │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Save to temp    │
│ file            │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ WhisperService  │
│ .transcribe()   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Whisper Model   │
│ (Local)         │
└────────┬────────┘
         │
         ▼ (transcript)
┌─────────────────┐
│ OllamaService   │
│ .summarize()    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Ollama LLM      │
│ (localhost)     │
└────────┬────────┘
         │
         ▼ (summary JSON)
┌─────────────────┐
│ Session State   │
│ Store results   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ UI Components   │
│ Render summary  │
└─────────────────┘
```

### Scenario 2: Zoom Link

```
User enters Zoom link
       │
       ▼
┌─────────────────┐
│ app.py          │
│ Zoom Handler    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ ZoomService     │
│ .extract_id()   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ ZoomService     │
│ .get_transcript()│
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Zoom API        │
│ (Cloud)         │
└────────┬────────┘
         │
         ├─► Transcript found?
         │   YES → Use transcript
         │   NO  → Download recording
         │
         ▼ (if no transcript)
┌─────────────────┐
│ ZoomService     │
│ .download()     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ WhisperService  │
│ .transcribe()   │
└────────┬────────┘
         │
         ▼ (transcript)
┌─────────────────┐
│ OllamaService   │
│ .summarize()    │
└────────┬────────┘
         │
         ▼ (summary)
┌─────────────────┐
│ Session State   │
│ + Attendees     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ UI Components   │
│ Render summary  │
└─────────────────┘
```

---

## 🧩 Component Interactions

```
┌─────────────────────────────────────────────────────────────┐
│                        app.py                                │
│                                                              │
│  ┌────────────┐    ┌────────────┐    ┌────────────┐       │
│  │  Sidebar   │───▶│  Services  │◀───│   Tabs     │       │
│  │  Config    │    │  Init      │    │  Content   │       │
│  └────────────┘    └────────────┘    └────────────┘       │
│         │                 │                  │              │
│         │                 │                  │              │
│         ▼                 ▼                  ▼              │
│  ┌────────────┐    ┌────────────┐    ┌────────────┐       │
│  │  Update    │    │  Cache     │    │  Render    │       │
│  │  Settings  │    │  Services  │    │  UI        │       │
│  └────────────┘    └────────────┘    └────────────┘       │
└─────────────────────────────────────────────────────────────┘
         │                 │                  │
         │                 │                  │
         ▼                 ▼                  ▼
┌─────────────┐   ┌─────────────┐   ┌─────────────┐
│  Services   │   │  Services   │   │     UI      │
│  Layer      │   │  Layer      │   │   Layer     │
└─────────────┘   └─────────────┘   └─────────────┘
```

---

## 📊 Data Models

### Session State

```python
{
    "summary": {
        "agenda": str,
        "highlights": List[str],
        "action_items": List[str],
        "decisions": List[str],
        "summary": str
    },
    "transcript": str,
    "meeting_title": str,
    "attendees": List[str]
}
```

### Whisper Output

```python
{
    "text": str,  # Full transcript
    "segments": [
        {
            "start": float,  # Start time in seconds
            "end": float,    # End time in seconds
            "text": str      # Segment text
        }
    ]
}
```

### Ollama Summary

```python
{
    "agenda": str,
    "highlights": [str, str, ...],
    "action_items": [str, str, ...],
    "decisions": [str, str, ...],
    "summary": str
}
```

### Zoom Meeting Data

```python
{
    "id": str,
    "topic": str,
    "start_time": str,
    "duration": int,
    "recording_files": [
        {
            "id": str,
            "file_type": str,  # "MP4", "M4A", "TRANSCRIPT"
            "download_url": str
        }
    ]
}
```

---

## 🔐 Security Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Security Layers                           │
│                                                              │
│  ┌────────────────────────────────────────────────────┐    │
│  │  Input Validation                                   │    │
│  │  • File type checking                              │    │
│  │  • File size limits                                │    │
│  │  • URL validation                                  │    │
│  └────────────────────────────────────────────────────┘    │
│                          │                                   │
│                          ▼                                   │
│  ┌────────────────────────────────────────────────────┐    │
│  │  Authentication                                     │    │
│  │  • Zoom OAuth tokens (session only)               │    │
│  │  • No persistent credential storage               │    │
│  └────────────────────────────────────────────────────┘    │
│                          │                                   │
│                          ▼                                   │
│  ┌────────────────────────────────────────────────────┐    │
│  │  Data Protection                                    │    │
│  │  • Temporary file cleanup                          │    │
│  │  • Session-based storage                           │    │
│  │  • No database persistence                         │    │
│  └────────────────────────────────────────────────────┘    │
│                          │                                   │
│                          ▼                                   │
│  ┌────────────────────────────────────────────────────┐    │
│  │  API Security                                       │    │
│  │  • HTTPS for Zoom API                              │    │
│  │  • Local-only Ollama                               │    │
│  │  • No external data sharing                        │    │
│  └────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
```

---

## ⚡ Performance Architecture

### Caching Strategy

```
┌─────────────────────────────────────────────────────────────┐
│                    Caching Layers                            │
│                                                              │
│  ┌────────────────────────────────────────────────────┐    │
│  │  @st.cache_resource                                │    │
│  │  • Service instances (WhisperService, etc.)       │    │
│  │  • Shared across all sessions                     │    │
│  │  • Never expires                                  │    │
│  └────────────────────────────────────────────────────┘    │
│                          │                                   │
│                          ▼                                   │
│  ┌────────────────────────────────────────────────────┐    │
│  │  Lazy Loading                                      │    │
│  │  • Whisper models loaded on first use            │    │
│  │  • Ollama connection checked on demand           │    │
│  │  • Zoom tokens refreshed as needed               │    │
│  └────────────────────────────────────────────────────┘    │
│                          │                                   │
│                          ▼                                   │
│  ┌────────────────────────────────────────────────────┐    │
│  │  Session State                                     │    │
│  │  • Per-user data storage                          │    │
│  │  • Cleared on browser refresh                     │    │
│  │  • Lightweight (text only)                        │    │
│  └────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
```

### Resource Management

```
File Upload
    │
    ▼
┌──────────────┐
│ Save to temp │
│ file         │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ Process file │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ Delete temp  │◄─── Always executed
│ file         │     (even on error)
└──────────────┘
```

---

## 🎨 UI Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      Streamlit Layout                        │
│                                                              │
│  ┌────────────────────────────────────────────────────┐    │
│  │  Header (render_header)                            │    │
│  │  • Gradient title                                  │    │
│  │  • Subtitle                                        │    │
│  └────────────────────────────────────────────────────┘    │
│                                                              │
│  ┌──────────┐  ┌────────────────────────────────────┐     │
│  │          │  │  Main Content Area                  │     │
│  │ Sidebar  │  │                                     │     │
│  │          │  │  ┌────────────┐  ┌────────────┐   │     │
│  │ • Config │  │  │ Process    │  │  Summary   │   │     │
│  │ • Status │  │  │  Tab       │  │   Tab      │   │     │
│  │ • Help   │  │  │            │  │            │   │     │
│  │          │  │  │ • Input    │  │ • Agenda   │   │     │
│  │          │  │  │ • Upload   │  │ • Actions  │   │     │
│  │          │  │  │ • Process  │  │ • Email    │   │     │
│  │          │  │  └────────────┘  └────────────┘   │     │
│  │          │  │                                     │     │
│  └──────────┘  └────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────┘
```

### Component Hierarchy

```
app.py
├── render_header()
├── Sidebar
│   ├── Zoom API Expander
│   ├── Model Settings Expander
│   └── Service Status
├── Tab 1: Process Meeting
│   ├── Input Method Radio
│   ├── Zoom Link Input
│   │   └── Process Button
│   └── File Upload
│       └── Process Button
└── Tab 2: Summary
    ├── render_summary()
    │   ├── Agenda Section
    │   ├── Highlights Section
    │   ├── Action Items Section
    │   ├── Decisions Section
    │   ├── Summary Section
    │   └── Attendees Section
    ├── Email Button
    └── Transcript Expander
```

---

## 🔌 API Integration

### Zoom API Flow

```
┌─────────────────┐
│ User provides   │
│ credentials     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ ZoomService     │
│ .configure()    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Get OAuth token │
│ (Server-to-     │
│  Server)        │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ API Calls:      │
│ • /meetings     │
│ • /recordings   │
│ • /participants │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Return data     │
│ to app          │
└─────────────────┘
```

### Ollama API Flow

```
┌─────────────────┐
│ User starts     │
│ Ollama server   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ OllamaService   │
│ .check_conn()   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ POST /api/      │
│ generate        │
│ with prompt     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Stream or       │
│ batch response  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Parse JSON      │
│ summary         │
└─────────────────┘
```

---

## 📈 Scalability Considerations

### Current Architecture (Single User)

```
User → Streamlit → Services → External APIs
```

### Future Architecture (Multi-User)

```
Users → Load Balancer → Streamlit Instances
                              │
                              ▼
                        Service Layer
                              │
                ┌─────────────┼─────────────┐
                ▼             ▼             ▼
            Whisper       Ollama        Zoom API
            Cluster       Cluster
```

### Scaling Options

1. **Horizontal Scaling**
   - Multiple Streamlit instances
   - Load balancer (Nginx)
   - Shared Redis for sessions

2. **Service Separation**
   - Dedicated Whisper server
   - Ollama cluster
   - Queue-based processing

3. **Async Processing**
   - Celery workers
   - RabbitMQ/Redis queue
   - Email notifications

---

## 🎯 Design Patterns

### Service Pattern
- Encapsulate external service logic
- Single responsibility
- Easy to mock/test

### Lazy Loading
- Load resources on demand
- Reduce startup time
- Save memory

### Session State
- Maintain user context
- No database needed
- Simple and fast

### Component-Based UI
- Reusable components
- Separation of concerns
- Easy to maintain

---

## 📚 Technology Stack Summary

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Frontend | Streamlit | Web UI |
| Backend | Python | Application logic |
| Transcription | Whisper | Speech-to-text |
| Summarization | Ollama | LLM inference |
| API Integration | Zoom API | Cloud recordings |
| Styling | Custom CSS | Modern UI |
| Email | mailto | Email export |

---

**Architecture Version**: 1.0.0  
**Last Updated**: November 2024
