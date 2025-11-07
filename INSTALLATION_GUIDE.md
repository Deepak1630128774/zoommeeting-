# 🔧 Installation Guide - Python 3.14 Compatibility

## ⚠️ Current Situation

You have **Python 3.14** which is too new for the AI Meeting Summarizer dependencies. The following packages don't support Python 3.14 yet:
- `numba` (required by Whisper) - supports only Python 3.10-3.13
- `pyarrow` (required by Streamlit) - build issues with Python 3.14

## ✅ RECOMMENDED SOLUTION

### Use Python 3.12 (Most Stable)

Python 3.12 has the best compatibility with all ML/AI libraries.

#### Step 1: Download Python 3.12

1. Go to: https://www.python.org/downloads/release/python-31210/
2. Scroll down to "Files"
3. Download: **Windows installer (64-bit)**
4. Run the installer
   - ✅ Check "Add python.exe to PATH"
   - ✅ Check "Install for all users" (optional)
   - Click "Install Now"

#### Step 2: Verify Installation

```bash
# Open NEW PowerShell window
py -3.12 --version
# Should show: Python 3.12.10
```

#### Step 3: Create Virtual Environment

```bash
# Navigate to project
cd "d:\Zoom Meeting summerier"

# Remove old venv
Remove-Item -Recurse -Force venv

# Create new venv with Python 3.12
py -3.12 -m venv venv

# Activate
.\venv\Scripts\Activate.ps1

# Upgrade pip
python -m pip install --upgrade pip
```

#### Step 4: Install Dependencies

```bash
# Install all requirements
pip install -r requirements.txt

# This will take 5-10 minutes (PyTorch is large)
```

#### Step 5: Run the App

```bash
streamlit run app.py
```

---

## 🚀 Alternative: Use Conda (Easier)

If you have Anaconda or Miniconda:

```bash
# Create environment with Python 3.12
conda create -n meeting-summarizer python=3.12

# Activate
conda activate meeting-summarizer

# Navigate to project
cd "d:\Zoom Meeting summerier"

# Install dependencies
pip install -r requirements.txt

# Run app
streamlit run app.py
```

---

## 🔍 Troubleshooting

### Issue: "py -3.12" not found

**Solution**: Python 3.12 isn't installed. Follow Step 1 above.

### Issue: Still getting errors after installing Python 3.12

**Solution**: Make sure you're using the correct Python version:

```bash
# Check which Python is being used
python --version

# If it shows 3.14, explicitly use 3.12
py -3.12 -m venv venv
```

### Issue: "Cannot find the file specified" when creating venv

**Solution**: The Python launcher might not be properly configured. Try:

```bash
# Find Python 3.12 installation path
where python

# Use full path (example)
C:\Python312\python.exe -m venv venv
```

### Issue: Installation is very slow

**Solution**: This is normal! PyTorch and Whisper are large packages (~2-3GB total). Be patient.

---

## 📦 What Gets Installed

| Package | Size | Purpose |
|---------|------|---------|
| streamlit | ~50MB | Web interface |
| torch | ~2GB | ML backend |
| torchaudio | ~100MB | Audio processing |
| openai-whisper | ~50MB | Speech-to-text |
| requests | ~1MB | HTTP client |
| python-dotenv | <1MB | Environment variables |
| ffmpeg-python | <1MB | Audio wrapper |

**Total**: ~2.5GB

---

## ⏱️ Expected Installation Time

- **Fast internet (50+ Mbps)**: 5-7 minutes
- **Medium internet (10-50 Mbps)**: 10-15 minutes
- **Slow internet (<10 Mbps)**: 20-30 minutes

---

## ✅ Verification Steps

After installation, verify everything works:

```bash
# 1. Check Streamlit
streamlit --version

# 2. Check Whisper
python -c "import whisper; print('Whisper OK')"

# 3. Check Torch
python -c "import torch; print('PyTorch OK')"

# 4. Run app
streamlit run app.py
```

---

## 🎯 Quick Commands Reference

```bash
# Download Python 3.12
# https://www.python.org/downloads/release/python-31210/

# Create venv with Python 3.12
py -3.12 -m venv venv

# Activate venv
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Run app
streamlit run app.py

# If Ollama not running
ollama serve
ollama pull llama3
```

---

## 💡 Why Not Use Python 3.14?

Python 3.14 was released very recently (October 2024). Scientific computing libraries like:
- NumPy
- SciPy
- numba
- PyArrow

Take time to add support for new Python versions. This is normal and expected.

**Python 3.12** is the current "stable" version for ML/AI work.

---

## 🆘 Still Having Issues?

1. **Check Python version**: `python --version` should show 3.12.x
2. **Check virtual environment**: Make sure `(venv)` appears in your prompt
3. **Try Conda**: Sometimes easier than pip for ML packages
4. **Check disk space**: Need ~5GB free for installation
5. **Check internet**: Stable connection required

---

## 📞 Need More Help?

See [PYTHON_VERSION_FIX.md](PYTHON_VERSION_FIX.md) for additional solutions and workarounds.

---

**Once installed with Python 3.12, everything will work perfectly! 🎉**
