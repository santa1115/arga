import sqlite3
from src.config import DB_PATH

def check_db():
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        
        print("--- Topics ---")
        c.execute("SELECT id, keyword, status, category FROM topics")
        for row in c.fetchall():
            print(row)

        print("\n--- Published Articles ---")
        c.execute("SELECT id, title, wp_url, published_at FROM articles")
        articles = c.fetchall()
        for row in articles:
            print(row)
            
        if not articles:
            print("No articles found.")
            
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    check_db()
