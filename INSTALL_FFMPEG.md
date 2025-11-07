# 🎬 Install FFmpeg - Required for Audio Processing

## ⚠️ Error You're Seeing
```
Error: [WinError 2] The system cannot find the file specified
```

This happens because **FFmpeg is not installed**. FFmpeg is required to process audio/video files.

---

## ✅ Solution: Install FFmpeg

### Option 1: Using Chocolatey (Easiest - Recommended)

If you have Chocolatey package manager:

```bash
# Run PowerShell as Administrator
choco install ffmpeg

# Verify installation
ffmpeg -version
```

### Option 2: Using Winget (Windows 11)

```bash
# Run in PowerShell
winget install ffmpeg

# Verify installation
ffmpeg -version
```

### Option 3: Manual Installation

1. **Download FFmpeg**
   - Go to: https://www.gyan.dev/ffmpeg/builds/
   - Download: **ffmpeg-release-essentials.zip**

2. **Extract Files**
   - Extract the ZIP file
   - You'll get a folder like `ffmpeg-7.0-essentials_build`

3. **Add to PATH**
   - Copy the path to the `bin` folder (e.g., `C:\ffmpeg\bin`)
   - Open **System Properties** → **Environment Variables**
   - Under **System Variables**, find **Path**
   - Click **Edit** → **New**
   - Paste the path to FFmpeg's `bin` folder
   - Click **OK** on all windows

4. **Verify Installation**
   - Open **NEW** PowerShell window
   - Run: `ffmpeg -version`

---

## 🚀 After Installing FFmpeg

Once FFmpeg is installed:

```bash
# Navigate to project
cd "d:\Zoom Meeting summerier"

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Run the app
streamlit run app.py
```

Or simply use the quick start script:

```bash
.\run.bat
```

---

## 🔍 Verify FFmpeg is Working

```bash
# Check version
ffmpeg -version

# Should show something like:
# ffmpeg version 7.0-essentials_build
```

---

## 💡 Why FFmpeg is Needed

FFmpeg is used to:
- Convert audio/video formats
- Extract audio from video files
- Process audio for Whisper transcription
- Handle various media codecs

Without FFmpeg, the app cannot process uploaded meeting files.

---

## 🆘 Troubleshooting

### Issue: "ffmpeg not recognized" after installation

**Solution**: 
1. Close ALL PowerShell/terminal windows
2. Open a NEW PowerShell window
3. Try `ffmpeg -version` again

### Issue: Still not working after adding to PATH

**Solution**:
1. Restart your computer
2. Open new PowerShell
3. Verify: `ffmpeg -version`

### Issue: Don't have admin rights to install

**Solution**: Use portable FFmpeg:
1. Download and extract FFmpeg
2. Place the `ffmpeg.exe` file in your project folder: `d:\Zoom Meeting summerier\`
3. The app will find it in the current directory

---

## 📦 Quick Install Commands

### If you have Chocolatey:
```bash
choco install ffmpeg -y
```

### If you have Winget:
```bash
winget install ffmpeg
```

### If you have Scoop:
```bash
scoop install ffmpeg
```

---

**After installing FFmpeg, your AI Meeting Summarizer will work perfectly!** 🎉
