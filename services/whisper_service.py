import whisper
import os
from typing import Optional

class WhisperService:
    def __init__(self, model_name: str = "small"):
        self.model_name = model_name
        self.model = None
    
    def set_model(self, model_name: str):
        """Set the Whisper model to use"""
        self.model_name = model_name
        self.model = None
    
    def _load_model(self):
        """Lazy load the Whisper model"""
        if self.model is None:
            self.model = whisper.load_model(self.model_name)
        return self.model
    
    def transcribe(self, audio_path: str) -> str:
        """
        Transcribe audio file to text using Whisper
        
        Args:
            audio_path: Path to the audio/video file
            
        Returns:
            Transcribed text
        """
        if not os.path.exists(audio_path):
            raise FileNotFoundError(f"Audio file not found: {audio_path}")
        
        model = self._load_model()
        
        # Transcribe with Whisper
        result = model.transcribe(audio_path, fp16=False)
        
        return result["text"]
    
    def transcribe_with_timestamps(self, audio_path: str) -> dict:
        """
        Transcribe audio with timestamps
        
        Args:
            audio_path: Path to the audio/video file
            
        Returns:
            Dictionary with segments containing text and timestamps
        """
        if not os.path.exists(audio_path):
            raise FileNotFoundError(f"Audio file not found: {audio_path}")
        
        model = self._load_model()
        result = model.transcribe(audio_path, fp16=False)
        
        return {
            "text": result["text"],
            "segments": result["segments"]
        }
    
    def transcribe_streaming(self, audio_path: str, callback=None) -> str:
        """
        Transcribe audio with live streaming output
        
        Args:
            audio_path: Path to the audio/video file
            callback: Function to call with each segment (text, start_time, end_time)
            
        Returns:
            Full transcribed text
        """
        if not os.path.exists(audio_path):
            raise FileNotFoundError(f"Audio file not found: {audio_path}")
        
        model = self._load_model()
        
        # Transcribe with verbose output to get segments
        result = model.transcribe(
            audio_path, 
            fp16=False,
            verbose=False  # We'll handle output ourselves
        )
        
        full_text = ""
        
        # Stream segments if callback provided
        if callback and "segments" in result:
            for segment in result["segments"]:
                text = segment["text"]
                start = segment["start"]
                end = segment["end"]
                full_text += text
                callback(text, start, end)
        else:
            full_text = result["text"]
        
        return full_text
