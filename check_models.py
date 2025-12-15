import requests
from src.config import GEMINI_API_KEY

def check_models():
    print(f"[*] Checking available models with key: {GEMINI_API_KEY[:8]}...")
    
    url = f"https://generativelanguage.googleapis.com/v1beta/models?key={GEMINI_API_KEY}"
    
    try:
        response = requests.get(url)
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            models = response.json()
            print("Available Models:")
            for m in models.get('models', []):
                print(f" - {m['name']}")
        else:
            print(f"Error: {response.text}")

    except Exception as e:
        print(f"Exception: {e}")

if __name__ == "__main__":
    import sys
    # Redirect stdout to a file
    with open("models_list.txt", "w") as f:
        sys.stdout = f
        check_models()
