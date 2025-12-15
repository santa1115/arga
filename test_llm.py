import os
import requests
from src.config import OPENAI_API_KEY

def test_openai_connection():
    print(f"[*] Testing OpenAI API Key: {OPENAI_API_KEY[:8]}...{OPENAI_API_KEY[-4:]}")
    
    url = "https://api.openai.com/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "gpt-4o-mini", # Testing with a cheap model
        "messages": [{"role": "user", "content": "Say 'Hello World' if you hear me."}],
        "max_tokens": 10
    }

    try:
        response = requests.post(url, headers=headers, json=data)
        
        if response.status_code == 200:
            print("[SUCCESS] OpenAI is responding!")
            print(f"Response: {response.json()['choices'][0]['message']['content']}")
            return True
        else:
            print(f"[ERROR] Connection Failed. Status: {response.status_code}")
            print(f"Error Details: {response.text}")
            return False

    except Exception as e:
        print(f"[CRITICAL] Request Exception: {e}")
        return False

if __name__ == "__main__":
    test_openai_connection()
