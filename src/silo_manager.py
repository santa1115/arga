from src.database import Database
from src.wordpress_service import WordpressService

class SiloManager:
    def __init__(self):
        self.db = Database()
        self.wp = WordpressService()

    def get_or_create_silo(self, silo_name):
        """
        Ensures a 'Category' exists in WordPress for this Silo.
        Also tracks it in the local DB.
        """
        # 1. Check Local DB
        silo = self.db.get_silo(silo_name)
        if silo:
            return silo[1] # Return wp_id

        print(f"[*] Silo '{silo_name}' not in DB. Checking WordPress...")

        # 2. Check WordPress
        wp_cat = self.wp.get_category_by_name(silo_name)
        
        if wp_cat:
            print(f"    -> Found in WP (ID: {wp_cat['id']}). Syncing to DB.")
            self.db.create_silo(silo_name, wp_cat['id'], wp_cat['link'])
            return wp_cat['id']
        
        # 3. Create New in WP
        print(f"    -> Not in WP. Creating new category '{silo_name}'...")
        new_cat = self.wp.create_category(silo_name)
        
        if new_cat:
            print(f"    -> Created (ID: {new_cat['id']}).")
            self.db.create_silo(silo_name, new_cat['id'], new_cat['link'])
            return new_cat['id']
        
        return None

    def get_internal_links(self, keywords):
        """
        Placeholder: logic to find related articles in DB to link to.
        For now returns empty list.
        """
        return []

if __name__ == "__main__":
    sm = SiloManager()
    # Test creating a silo
    cat_id = sm.get_or_create_silo("Python Automation Test")
    print(f"Silo ID: {cat_id}")
