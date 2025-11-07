"""
Gemini API Verification Script
Run this to test if your Gemini API key and model work correctly
"""

import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import google.generativeai as genai
import json

# Your Gemini API Key
GEMINI_API_KEY = "AIzaSyAxdCXMNSO1rkXrxS7jN331FfwOug8EtsU"

def test_gemini_connection():
    """Test basic Gemini API connection"""
    print("=" * 60)
    print("GEMINI API TEST")
    print("=" * 60)
    
    # Configure API
    print("\n1. Configuring Gemini API...")
    try:
        genai.configure(api_key=GEMINI_API_KEY)
        print("✅ API configured successfully")
    except Exception as e:
        print(f"❌ Configuration failed: {e}")
        return False
    
    # List available models
    print("\n2. Listing available models...")
    try:
        models = genai.list_models()
        print("✅ Available models:")
        for model in models:
            if 'generateContent' in model.supported_generation_methods:
                print(f"   - {model.name}")
    except Exception as e:
        print(f"❌ Failed to list models: {e}")
    
    # Test with gemini-2.5-flash
    print("\n3. Testing gemini-2.5-flash model...")
    try:
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content("Say 'Hello, Gemini is working!' in one sentence.")
        print(f"✅ Model response: {response.text}")
    except Exception as e:
        print(f"❌ gemini-2.5-flash failed: {e}")
    
    # Test with gemini-2.0-flash
    print("\n4. Testing gemini-2.0-flash model...")
    try:
        model = genai.GenerativeModel('gemini-2.0-flash')
        response = model.generate_content("Say 'Hello from 2.0 model!' in one sentence.")
        print(f"✅ Model response: {response.text}")
    except Exception as e:
        print(f"❌ gemini-2.0-flash failed: {e}")
    
    # Test meeting summarization
    print("\n5. Testing meeting summarization...")
    try:
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        test_transcript = """
        John: Good morning everyone. Let's start today's meeting.
        Sarah: Thanks John. I wanted to discuss the Q4 budget.
        Mike: Yes, we need to allocate funds for the new project.
        John: Agreed. Let's set aside $50,000 for development.
        Sarah: I'll prepare the budget document by Friday.
        """
        
        prompt = f"""Analyze the following meeting transcript and provide a structured summary in JSON format.

Transcript:
{test_transcript}

Please provide a JSON response with the following structure:
{{
    "agenda": "Brief description of the meeting agenda",
    "highlights": ["Key discussion point 1", "Key discussion point 2"],
    "action_items": ["Action item 1", "Action item 2"],
    "decisions": ["Decision 1", "Decision 2"],
    "summary": "A concise paragraph summarizing the entire meeting"
}}

Respond ONLY with valid JSON, no additional text or markdown formatting."""
        
        response = model.generate_content(prompt)
        response_text = response.text.replace('```json', '').replace('```', '').strip()
        
        # Try to parse JSON
        start_idx = response_text.find('{')
        end_idx = response_text.rfind('}') + 1
        if start_idx != -1 and end_idx > start_idx:
            json_str = response_text[start_idx:end_idx]
            summary = json.loads(json_str)
            print("✅ Summarization successful!")
            print(f"   Agenda: {summary.get('agenda', 'N/A')}")
            print(f"   Highlights: {len(summary.get('highlights', []))} items")
            print(f"   Action Items: {len(summary.get('action_items', []))} items")
        else:
            print(f"⚠️ Response received but JSON parsing failed")
            print(f"   Raw response: {response_text[:200]}...")
            
    except Exception as e:
        print(f"❌ Summarization test failed: {e}")
    
    print("\n" + "=" * 60)
    print("TEST COMPLETE")
    print("=" * 60)

if __name__ == "__main__":
    test_gemini_connection()
