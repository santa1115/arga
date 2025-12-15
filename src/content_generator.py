import requests
import json
import re
from src.config import GEMINI_API_KEY

class ContentGenerator:
    def __init__(self):
        self.api_key = GEMINI_API_KEY
        # Confirmed working model
        self.url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={self.api_key}"

    def generate_article(self, topic, silo_name):
        """
        Generates a full HTML article with a Mermaid diagram.
        """
        print(f"[*] Generating content for: '{topic}' (Silo: {silo_name})")
        
        prompt = f"""
        You are an expert Technical Writer and SEO Specialist. 
        Write a comprehensive, high-quality article about: "{topic}".
        The article will be published in the category: "{silo_name}".

        **Requirements:**
        1.  **Format**: Return ONLY the body content in valid HTML format (use <h2>, <h3>, <p>, <ul>, <pre><code>). 
            - DO NOT include <html>, <head>, or <body> tags.
            - DO NOT wrap the output in markdown code fences (```html).
        2.  **Structure**:
            - Start with an engaging Introduction.
            - Use H2 and H3 headers to break down the topic.
            - Include a 'Key Takeaways' section.
            - Include a 'Step-by-Step' guide or 'Common Solutions' section if applicable.
        3.  **Rich Media (Crucial)**:
            - Create a VALID Mermaid.js diagram code block that illustrates a process, workflow, or concept related to the topic.
            - Wrap the mermaid code in a <pre class="mermaid"> block so WordPress can render it.
            - Example: <pre class="mermaid">graph TD; A[Start] --> B[Process];</pre>
        4.  **Tone**: Professional, helpful, and direct.
        5.  **SEO**: Naturally include keywords related to "{topic}".

        **Output:**
        Produce the HTML content now.
        """

        payload = {
            "contents": [{"parts": [{"text": prompt}]}]
        }
        headers = {"Content-Type": "application/json"}

        try:
            response = requests.post(self.url, headers=headers, json=payload)
            response.raise_for_status()
            result = response.json()
            
            raw_content = result['candidates'][0]['content']['parts'][0]['text']
            
            # Post-processing to ensure clean HTML
            html_content = self._clean_output(raw_content)
            
            return html_content

        except Exception as e:
            print(f"[ERROR] Content Generation Failed: {e}")
            return None

    def _clean_output(self, text):
        """Removes markdown code fences if Gemini added them."""
        # Remove ```html ... ``` or just ``` ... ```
        cleaned = re.sub(r"^```html\s*", "", text, flags=re.IGNORECASE)
        cleaned = re.sub(r"^```\s*", "", cleaned)
        cleaned = re.sub(r"```$", "", cleaned)
        return cleaned.strip()

if __name__ == "__main__":
    # Test
    gen = ContentGenerator()
    content = gen.generate_article("How to automate Google Sheets with Python", "Python Automation")
    print(content[:500] + "...") # Print first 500 chars
