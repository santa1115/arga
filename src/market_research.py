from src.search_service import SearchService
import re

class MarketResearcher:
    def __init__(self):
        self.search_service = SearchService()
        # Relaxed filter for prototype to ensure matches
        self.informational_keywords = ["how to", "what is", "guide", "tutorial", "fix", "solve", "best way", "tool", "python", "automation"]

    def find_blue_ocean_topics(self, seed_keyword):
        print(f"[*] Starting research for seed: '{seed_keyword}'")
        
        # 1. Get PAA Questions
        candidates = self.search_service.get_people_also_ask(seed_keyword)
        print(f"    -> Found {len(candidates)} raw candidates.")

        blue_ocean_topics = []

        for question in candidates:
            # 2. Intent Filter (Informational Only)
            if not self._is_informational(question):
                print(f"    [x] Skipping '{question}' (Not informational)")
                continue

            # 3. Competition Check
            competition_score = self.search_service.check_competition(question)
            
            print(f"    [?] Checking '{question}'... Competition Score: {competition_score}")
            
            # Threshold: We want topics with LOW exact title matches.
            # Let's say < 10 direct competitors is our sweet spot.
            if competition_score < 10: 
                blue_ocean_topics.append({
                    "topic": question,
                    "type": "Evergreen",
                    "score": competition_score
                })
                print(f"    [!] FOUND BLUE OCEAN: '{question}'")

        return blue_ocean_topics

    def _is_informational(self, text):
        text = text.lower()
        return any(keyword in text for keyword in self.informational_keywords)

if __name__ == "__main__":
    # Test run
    researcher = MarketResearcher()
    results = researcher.find_blue_ocean_topics("python excel automation")
    print(f"\nFinal Results: {results}")
