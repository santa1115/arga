import os

# ==============================================================================
# 🔑 API KEYS & CREDENTIALS (RENAME THIS FILE TO config.py)
# ==============================================================================

# 1. Google Gemini API (Content Generation)
# Get Key: https://aistudio.google.com/app/apikey
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "YOUR_GEMINI_KEY_HERE") 

# 2. Serper.dev API (Google Search Results)
# Get Key: https://serper.dev/
SERPER_API_KEY = os.getenv("SERPER_API_KEY", "YOUR_SERPER_KEY_HERE")

# 3. WordPress Configuration (Deployment)
WORDPRESS_URL = os.getenv("WORDPRESS_URL", "https://yourwebsite.com")
WORDPRESS_USER = os.getenv("WORDPRESS_USER", "your_username")

# WordPress Application Password
# Get Key: WP Admin -> Users -> Profile -> Application Passwords
WORDPRESS_APP_PASSWORD = os.getenv("WORDPRESS_APP_PASSWORD", "xxxx xxxx xxxx xxxx")

# ==============================================================================
# ⚙️ STRATEGY SETTINGS
# ==============================================================================

# Initial Seed Keywords (Fallback if AI Strategist fails)
NICHE_SEED_KEYWORDS = ["Python Automation", "Enterprise Software", "Cloud Computing"]

# Database Path
DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'agent_brain.db')
