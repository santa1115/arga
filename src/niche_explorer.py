import requests
import json
import ast
from src.config import GEMINI_API_KEY

class NicheExplorer:
    def __init__(self):
        self.api_key = GEMINI_API_KEY
        self.url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={self.api_key}"

    def generate_profitable_seeds(self, count=5):
        """
        AUTONOMOUS STRATEGY:
        Identifies High-CPM (Cost Per Mille) and High-Intent keywords suitable for 
        a Tech/Dev text-based website.
        
        Logic:
        1. Target "B2B Software" & "Dev Tools" (Advertisers pay $10+ per click).
        2. Target "Problem Solving" (High intent).
        3. Avoid "Entertainment" (Low value).
        """
        print(f"[*] AI Strategist: Analyzing market for High-ROI opportunities...")
        
        prompt = f"""
        Act as a World-Class SEO Strategist & Revenue Optimizer.
        
        **Goal**: Broad "Seed Keywords" (2-3 words max) that cover High-Value Tech sectors.
        
        **CRITERIA**:
        1.  **High CPC**: Target SaaS, Hosting, Security, Data.
        2.  **Broad Enough**: Must be broad enough to trigger "People Also Ask" questions in Google (e.g. "Cloud Hosting", not "Bluehost vs Siteground 2024").
        3.  **Format**: Return ONLY a valid Python list of strings.
        
        **Generate {count} Seed Keywords that fit this profile.**
        Example output: ["Cloud Hosting", "Python Automation", "Enterprise CRM"]
        """

        payload = {"contents": [{"parts": [{"text": prompt}]}]}
        headers = {"Content-Type": "application/json"}

        try:
            response = requests.post(self.url, headers=headers, json=payload)
            response.raise_for_status()
            result = response.json()
            raw_text = result['candidates'][0]['content']['parts'][0]['text']
            
            # Cleaning clean up code fences
            clean_text = raw_text.replace("```python", "").replace("```", "").strip()
            
            # Convert string list to actual list
            try:
                seeds = ast.literal_eval(clean_text)
                if isinstance(seeds, list):
                    print(f"[*] Strategist Identified Targets: {seeds}")
                    return seeds
            except:
                print(f"[WARN] Could not parse AI response: {clean_text}")
                return ["Python Automation", "SaaS Alternatives"] # Fallback

        except Exception as e:
            print(f"[ERROR] Strategy Generation Failed: {e}")
            return ["Python Automation"] # Fallback

if __name__ == "__main__":
    explorer = NicheExplorer()
    explorer.generate_profitable_seeds()
