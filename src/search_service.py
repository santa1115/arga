import requests
import json
from src.config import SERPAPI_KEY

class SearchService:
    def __init__(self, api_key=SERPAPI_KEY):
        self.api_key = api_key
        # Switch to Serper.dev as per user credentials
        self.base_url = "https://google.serper.dev/search"

    def get_people_also_ask(self, query):
        """
        Fetches 'People Also Ask' from Serper.dev
        """
        if self.api_key == "YOUR_SERPAPI_KEY_HERE" or not self.api_key:
            print("[WARN] No API Key provided. Returning mock data.")
            return self._get_mock_paa(query)

        headers = {
            'X-API-KEY': self.api_key,
            'Content-Type': 'application/json'
        }
        payload = json.dumps({
            "q": query,
            "gl": "us",
            "hl": "en"
        })

        try:
            response = requests.post(self.base_url, headers=headers, data=payload)
            response.raise_for_status()
            data = response.json()

            # DEBUG LOGGING
            with open("debug.log", "a", encoding="utf-8") as f:
                f.write(f"\n[DEBUG] Serper Query: {query}\n")
                if "peopleAlsoAsk" not in data:
                    f.write(f"[DEBUG] No PAA found. Keys: {list(data.keys())}\n")

            questions = []
            if "peopleAlsoAsk" in data:
                for item in data["peopleAlsoAsk"]:
                    if "question" in item:
                        questions.append(item["question"])
            
            return questions

        except Exception as e:
            with open("debug.log", "a", encoding="utf-8") as f:
                f.write(f"[ERROR] Serper Request failed: {e}\n")
                if 'response' in locals() and response:
                     f.write(f"[DEBUG] Response content: {response.text[:500]}\n")
            return []

    def check_competition(self, exact_query):
        """
        Uses 'site:' or similar heuristics since Serper doesn't strictly have 'search_information.total_results' 
        in the same way, or we can look at the number of organic results.
        For exact title match, we search 'allintitle: query'.
        """
        if self.api_key == "YOUR_SERPAPI_KEY_HERE":
            return 50 

        headers = {
            'X-API-KEY': self.api_key,
            'Content-Type': 'application/json'
        }
        # Searching for exact title match
        payload = json.dumps({
            "q": f'allintitle:"{exact_query}"',
            "gl": "us",
            "hl": "en"
        })
        
        try:
            response = requests.post(self.base_url, headers=headers, data=payload)
            data = response.json()
            
            # Serper puts result count in searchParameters sometimes or we count organic
            # Note: Serper doesn't always return total results count reliably in the JSON.
            # We will count how many "organic" results returned as a proxy for "top competition".
            # If we get > 0 results for "allintitle:", it means there is competition.
            
            count = 0
            if "organic" in data:
                count = len(data["organic"])
            
            # If 'searchInformation' has 'totalResults', use that (sometimes available)
            if "searchInformation" in data and "totalResults" in data["searchInformation"]:
                 try:
                     count = int(data["searchInformation"]["totalResults"])
                 except:
                     pass
            
            return min(100, count)

        except Exception:
            return 0

    def _get_mock_paa(self, query):
        """Mock data for testing without API key"""
        return [
            f"How to automate {query} with Python?",
            f"What is the best library for {query}?",
            f"Fix {query} error 401",
            f"Is {query} free to use?",
            f"Best practices for {query} 2024"
        ]
