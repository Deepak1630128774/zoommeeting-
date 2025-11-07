import google.generativeai as genai
import json
from typing import Dict, Optional

class GeminiService:
    def __init__(self, api_key: str = None, model: str = "gemini-2.5-flash"):
        self.api_key = api_key
        self.model_name = model
        self.model = None
        if api_key:
            self.configure(api_key, model)
    
    def configure(self, api_key: str, model: str = "gemini-2.5-flash"):
        """Configure Gemini service with API key"""
        self.api_key = api_key
        self.model_name = model
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(model)
    
    def check_connection(self) -> bool:
        """Check if Gemini API is configured"""
        return self.api_key is not None and self.model is not None
    
    def generate(self, prompt: str) -> str:
        """
        Generate text using Gemini
        
        Args:
            prompt: The prompt to send to the model
            
        Returns:
            Generated text
        """
        if not self.model:
            raise Exception("Gemini API not configured. Please add your API key.")
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            raise Exception(f"Gemini API error: {str(e)}")
    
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
    "highlights": ["Key discussion point 1", "Key discussion point 2", "Key discussion point 3"],
    "action_items": ["Action item 1", "Action item 2", "Action item 3"],
    "decisions": ["Decision 1", "Decision 2", "Decision 3"],
    "summary": "A concise paragraph summarizing the entire meeting"
}}

Respond ONLY with valid JSON, no additional text or markdown formatting."""

        try:
            response = self.generate(prompt)
            
            # Remove markdown code blocks if present
            response = response.replace('```json', '').replace('```', '').strip()
            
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
