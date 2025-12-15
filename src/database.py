import sqlite3
import datetime
from src.config import DB_PATH

class Database:
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        
        # Table: Topics (The "To-Do" List)
        c.execute('''CREATE TABLE IF NOT EXISTS topics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            keyword TEXT UNIQUE,
            category TEXT,       -- "Silo" name e.g. "Python Automation"
            search_volume INT,
            competition_score INT,
            intent TEXT,         -- "informational", "transactional"
            status TEXT DEFAULT 'pending', -- pending, drafting, published, failed
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )''')

        # Table: Articles (The "Done" List)
        c.execute('''CREATE TABLE IF NOT EXISTS articles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic_id INTEGER,
            title TEXT,
            content TEXT,
            wp_id INTEGER,       -- WordPress Post ID
            wp_url TEXT,         -- Published URL
            published_at DATETIME,
            FOREIGN KEY(topic_id) REFERENCES topics(id)
        )''')
        
        # Table: Silos (Parent Pages)
        c.execute('''CREATE TABLE IF NOT EXISTS silos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE,
            wp_id INTEGER,       -- WordPress Page ID for the "Category Page"
            wp_url TEXT
        )''')

        conn.commit()
        conn.close()

    def add_topic(self, keyword, category, score, intent="informational"):
        try:
            conn = sqlite3.connect(self.db_path)
            c = conn.cursor()
            c.execute('''INSERT OR IGNORE INTO topics 
                (keyword, category, competition_score, intent) 
                VALUES (?, ?, ?, ?)''', (keyword, category, score, intent))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"[DB ERROR] Add Topic: {e}")
            return False

    def get_pending_topics(self, limit=1):
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute("SELECT id, keyword, category FROM topics WHERE status='pending' LIMIT ?", (limit,))
        rows = c.fetchall()
        conn.close()
        return rows

    def mark_topic_status(self, topic_id, status):
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute("UPDATE topics SET status=? WHERE id=?", (status, topic_id))
        conn.commit()
        conn.close()

    def save_article(self, topic_id, title, content, wp_id, wp_url):
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute('''INSERT INTO articles 
            (topic_id, title, content, wp_id, wp_url, published_at) 
            VALUES (?, ?, ?, ?, ?, ?)''', 
            (topic_id, title, content, wp_id, wp_url, datetime.datetime.now()))
        # Also mark topic as published
        c.execute("UPDATE topics SET status='published' WHERE id=?", (topic_id,))
        conn.commit()
        conn.close()

    def get_silo(self, name):
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute("SELECT id, wp_id, wp_url FROM silos WHERE name=?", (name,))
        row = c.fetchone()
        conn.close()
        return row

    def create_silo(self, name, wp_id, wp_url):
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute("INSERT OR IGNORE INTO silos (name, wp_id, wp_url) VALUES (?, ?, ?)", (name, wp_id, wp_url))
        conn.commit()
        conn.close()

    def get_daily_post_count(self):
        """Counts how many articles were published TODAY (last 24h)"""
        try:
            conn = sqlite3.connect(self.db_path)
            c = conn.cursor()
            c.execute("""
                SELECT COUNT(*) FROM articles 
                WHERE published_at >= datetime('now', '-1 day', 'localtime')
            """)
            count = c.fetchone()[0]
            conn.close()
            return count
        except Exception as e:
            print(f"[DB Error] Counting posts: {e}")
            return 999

if __name__ == "__main__":
    db = Database()
    print("[Success] Database initialized.")
