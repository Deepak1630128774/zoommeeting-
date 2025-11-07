import requests
import json
from typing import Dict, Optional

class OllamaService:
    def __init__(self, base_url: str = "http://localhost:11434", model: str = "llama3"):
        self.base_url = base_url
        self.model = model
    
    def configure(self, base_url: str, model: str):
        """Configure Ollama service"""
        self.base_url = base_url
        self.model = model
    
    def check_connection(self) -> bool:
        """Check if Ollama server is running"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            return response.status_code == 200
        except:
            return False
    
    def generate(self, prompt: str, stream: bool = False) -> str:
        """
        Generate text using Ollama
        
        Args:
            prompt: The prompt to send to the model
            stream: Whether to stream the response
            
        Returns:
            Generated text
        """
        url = f"{self.base_url}/api/generate"
        
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": stream
        }
        
        try:
            response = requests.post(url, json=payload, timeout=300)
            response.raise_for_status()
            
            if stream:
                full_response = ""
                for line in response.iter_lines():
                    if line:
                        data = json.loads(line)
                        full_response += data.get("response", "")
                return full_response
            else:
                return response.json()["response"]
        except Exception as e:
            raise Exception(f"Ollama API error: {str(e)}")
    
    def summarize(self, transcript: str) -> Dict[str, any]:
        """
        Summarize meeting transcript using structured prompts
        
        Args:
            transcript: The meeting transcript text
            
        Returns:
            Dictionary containing structured summary
        """
        prompt = f"""Analyze the following meeting transcript and provide a structured summary in JSON format.

Transcript:
{transcript}

Please provide a JSON response with the following structure:
{{
    "agenda": "Brief description of the meeting agenda",
    "highlights": ["Key discussion point 1", "Key discussion point 2", ...],
    "action_items": ["Action item 1", "Action item 2", ...],
    "decisions": ["Decision 1", "Decision 2", ...],
    "summary": "A concise paragraph summarizing the entire meeting"
}}

Respond ONLY with valid JSON, no additional text."""

        try:
            response = self.generate(prompt)
            
            # Try to extract JSON from response
            start_idx = response.find('{')
            end_idx = response.rfind('}') + 1
            
            if start_idx != -1 and end_idx > start_idx:
                json_str = response[start_idx:end_idx]
                summary = json.loads(json_str)
            else:
                # Fallback if JSON parsing fails
                summary = {
                    "agenda": "Meeting discussion",
                    "highlights": [response[:200]],
                    "action_items": ["Review meeting notes"],
                    "decisions": ["Continue discussion"],
                    "summary": response[:500]
                }
            
            return summary
        except Exception as e:
            # Return basic summary on error
            return {
                "agenda": "Meeting Analysis",
                "highlights": ["Unable to parse full summary"],
                "action_items": ["Review transcript manually"],
                "decisions": ["Error in processing"],
                "summary": f"Error occurred: {str(e)}"
            }
