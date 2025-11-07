# Python Version Compatibility Issue

## Problem
You have Python 3.14.0 installed, but the AI Meeting Summarizer dependencies (specifically `numba` required by Whisper) only support Python 3.10-3.13.

## Solutions

### Option 1: Install Python 3.13 (Recommended)

1. **Download Python 3.13**
   - Go to https://www.python.org/downloads/
   - Download Python 3.13.x (latest 3.13 version)
   - Install it (make sure to check "Add to PATH")

2. **Create virtual environment with Python 3.13**
   ```bash
   # Use py launcher to specify version
   py -3.13 -m venv venv
   
   # Or if you have multiple Python versions
   C:\Python313\python.exe -m venv venv
   ```

3. **Activate and install**
   ```bash
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

### Option 2: Use Python 3.12 (Most Stable)

Python 3.12 has the best compatibility with all dependencies.

1. **Download Python 3.12**
   - https://www.python.org/downloads/release/python-3120/
   - Install Python 3.12

2. **Create environment**
   ```bash
   py -3.12 -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

### Option 3: Use Conda (Alternative)

If you have Anaconda/Miniconda:

```bash
conda create -n meeting-summarizer python=3.12
conda activate meeting-summarizer
pip install -r requirements.txt
```

### Option 4: Simplified Requirements (Workaround)

Use a minimal installation without Whisper for now:

```bash
# Install without Whisper
pip install streamlit requests python-dotenv

# Run app (Zoom-only mode)
streamlit run app.py
```

**Note**: This won't support file uploads, only Zoom links with existing transcripts.

## Recommended Action

**Install Python 3.12 or 3.13** alongside your Python 3.14 installation. Windows allows multiple Python versions, and you can use the `py` launcher to select which one to use.

### Quick Command Reference

```bash
# Check available Python versions
py --list

# Create venv with specific version
py -3.13 -m venv venv
# or
py -3.12 -m venv venv

# Activate
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run app
streamlit run app.py
```

## Why This Happens

Python 3.14 is very new (released recently), and many scientific computing libraries like:
- `numba` (used by Whisper)
- Some PyTorch components
- Other ML libraries

Haven't been updated to support it yet. This is normal for cutting-edge Python versions.

## Verification

After installing Python 3.12 or 3.13, verify:

```bash
py -3.13 --version  # Should show Python 3.13.x
# or
py -3.12 --version  # Should show Python 3.12.x
```

Then proceed with the installation steps above.
