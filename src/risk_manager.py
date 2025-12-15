import datetime
from src.database import Database
from src.config import GEMINI_API_KEY
import os

# Safety Limits
MAX_DAILY_POSTS = 3  # Start low to avoid Google Sandbox
MIN_CONTENT_LENGTH = 1500  # Prevent "Thin Content" penalty

class RiskManager:
    def __init__(self):
        self.db = Database()

    def can_publish(self):
        """
        Checks all safety gates before allowing a publish action.
        Returns: (bool, reason)
        """
        # 1. TIME GATE (EST/EDT)
        # Target: 08:00 to 23:00 EST (Daytime/Evening)
        # Avoid: 23:00 to 08:00 EST (Deep Night)
        
        # Calculate EST time (UTC-5)
        # Ideally use pytz, but sticking to stdlib to avoid deps if possible
        utc_now = datetime.datetime.utcnow()
        est_now = utc_now - datetime.timedelta(hours=5)
        current_hour = est_now.hour

        if current_hour < 8 or current_hour >= 23:
             return False, f"Deep Night Protocol (Current Hour: {current_hour}:00 EST). Waiting for daylight."

        # 2. Check Daily Velocity (Anti-Spam)
        daily_count = self.db.get_daily_post_count()
        if daily_count >= MAX_DAILY_POSTS:
            return False, f"Daily limit reached ({daily_count}/{MAX_DAILY_POSTS}). Pausing to mimic human behavior."

        return True, "Safe to publish"

    def record_success(self):
        """Log a successful action for rate limiting"""
        pass # Database handles the timestamp automatically on insert

    def emergency_stop(self):
        """Logic to halt the agent if critical errors occur constantly"""
        pass
