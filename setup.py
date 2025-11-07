"""
Setup script for AI Meeting Summarizer
"""
import subprocess
import sys
import os

def check_python_version():
    """Check if Python version is 3.8 or higher"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        sys.exit(1)
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")

def check_ffmpeg():
    """Check if FFmpeg is installed"""
    try:
        subprocess.run(["ffmpeg", "-version"], capture_output=True, check=True)
        print("✅ FFmpeg is installed")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("⚠️  FFmpeg not found. Please install FFmpeg:")
        print("   Windows: choco install ffmpeg")
        print("   macOS: brew install ffmpeg")
        print("   Linux: sudo apt install ffmpeg")
        return False

def check_ollama():
    """Check if Ollama is running"""
    try:
        import requests
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            print("✅ Ollama is running")
            return True
        else:
            print("⚠️  Ollama is not responding correctly")
            return False
    except:
        print("⚠️  Ollama is not running. Please start Ollama:")
        print("   1. Download from https://ollama.ai")
        print("   2. Run: ollama serve")
        print("   3. Pull model: ollama pull llama3")
        return False

def install_requirements():
    """Install Python requirements"""
    print("\n📦 Installing Python dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        return False

def create_env_file():
    """Create .env file if it doesn't exist"""
    if not os.path.exists(".env"):
        if os.path.exists(".env.example"):
            import shutil
            shutil.copy(".env.example", ".env")
            print("✅ Created .env file from template")
            print("   Please edit .env with your Zoom API credentials")
        else:
            print("⚠️  .env.example not found")
    else:
        print("✅ .env file already exists")

def main():
    """Main setup function"""
    print("🎯 AI Meeting Summarizer - Setup\n")
    print("=" * 50)
    
    # Check Python version
    check_python_version()
    
    # Check FFmpeg
    ffmpeg_ok = check_ffmpeg()
    
    # Check Ollama
    ollama_ok = check_ollama()
    
    # Install requirements
    print("\n" + "=" * 50)
    deps_ok = install_requirements()
    
    # Create .env file
    print("\n" + "=" * 50)
    create_env_file()
    
    # Summary
    print("\n" + "=" * 50)
    print("\n📊 Setup Summary:")
    print(f"   Python: ✅")
    print(f"   FFmpeg: {'✅' if ffmpeg_ok else '⚠️'}")
    print(f"   Ollama: {'✅' if ollama_ok else '⚠️'}")
    print(f"   Dependencies: {'✅' if deps_ok else '❌'}")
    
    if deps_ok:
        print("\n🚀 Setup complete! Run the app with:")
        print("   streamlit run app.py")
    else:
        print("\n❌ Setup incomplete. Please fix the errors above.")
    
    print("\n" + "=" * 50)

if __name__ == "__main__":
    main()
