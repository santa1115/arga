import requests
import base64
from src.config import WORDPRESS_URL, WORDPRESS_USER, WORDPRESS_APP_PASSWORD

class WordpressService:
    def __init__(self):
        self.base_url = f"{WORDPRESS_URL}/wp-json/wp/v2"
        self.auth_header = self._get_auth_header()

    def _get_auth_header(self):
        credentials = f"{WORDPRESS_USER}:{WORDPRESS_APP_PASSWORD}"
        token = base64.b64encode(credentials.encode()).decode()
        return {"Authorization": f"Basic {token}"}

    def get_category_by_name(self, name):
        """Finds a category ID by its name."""
        params = {"search": name}
        try:
            response = requests.get(f"{self.base_url}/categories", headers=self.auth_header, params=params)
            response.raise_for_status()
            categories = response.json()
            # Exact match check
            for cat in categories:
                if cat['name'].lower() == name.lower():
                    return cat
            return None
        except Exception as e:
            print(f"[WP ERROR] Get Category: {e}")
            return None

    def create_category(self, name, parent_id=None):
        """Creates a new category."""
        data = {"name": name}
        if parent_id:
            data["parent"] = parent_id
            
        try:
            response = requests.post(f"{self.base_url}/categories", headers=self.auth_header, json=data)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"[WP ERROR] Create Category: {e}")
            return None

    def publish_post(self, title, content, category_ids=[], status="publish"):
        """Publishes a new post."""
        data = {
            "title": title,
            "content": content,
            "status": status,
            "categories": category_ids
        }
        
        try:
            response = requests.post(f"{self.base_url}/posts", headers=self.auth_header, json=data)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"[WP ERROR] Publish Post: {e}")
            if 'response' in locals():
                print(f"Details: {response.text}")
            return None

    def create_page(self, title, content, parent_id=None, status="publish"):
        """Creates a static page (for Silo parents)."""
        data = {
            "title": title,
            "content": content,
            "status": status,
        }
        if parent_id:
            data["parent"] = parent_id
            
        try:
            response = requests.post(f"{self.base_url}/pages", headers=self.auth_header, json=data)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"[WP ERROR] Create Page: {e}")
            return None

if __name__ == "__main__":
    # Test logic
    wp = WordpressService()
    print("Checking connection...")
    # Try to verify auth by fetching current user
    try:
        r = requests.get(f"{wp.base_url}/users/me", headers=wp.auth_header)
        if r.status_code == 200:
            print(f"[SUCCESS] Connected as {r.json()['name']}")
        else:
            print(f"[FAIL] Auth failed. Status: {r.status_code}")
    except Exception as e:
        print(f"[FAIL] Connection error: {e}")
