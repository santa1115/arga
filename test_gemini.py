import os
import requests
import json
from src.config import GEMINI_API_KEY

def test_gemini_connection():
    print(f"[*] Testing Gemini API Key: {GEMINI_API_KEY[:8]}...{GEMINI_API_KEY[-4:]}")
    
    # Using Gemini 2.0 Flash (Confirmed Available)
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={GEMINI_API_KEY}"
    
    headers = {
        "Content-Type": "application/json"
    }
    
    data = {
        "contents": [{
            "parts": [{"text": "Say 'Hello Gemini' if you hear me."}]
        }]
    }

    try:
        response = requests.post(url, headers=headers, json=data)
        
        if response.status_code == 200:
            result = response.json()
            # Parse response structure
            try:
                text = result['candidates'][0]['content']['parts'][0]['text']
                print("[SUCCESS] Gemini is responding!")
                print(f"Response: {text}")
                return True
            except (KeyError, IndexError):
                print(f"[WARN] Unexpected JSON structure: {result}")
                return False
        else:
            print(f"[ERROR] Connection Failed. Status: {response.status_code}")
            print(f"Error Details: {response.text}")
            return False

    except Exception as e:
        print(f"[CRITICAL] Request Exception: {e}")
        return False

if __name__ == "__main__":
    test_gemini_connection()
