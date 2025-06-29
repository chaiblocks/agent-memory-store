import sqlite3
class Store:
    def __init__(self, db_path='db/memory.sqlite'):
        self.conn = sqlite3.connect(db_path)
        self.conn.execute("CREATE TABLE IF NOT EXISTS memories (id TEXT, content TEXT, ttl INTEGER)")

    def cleanup_expired(self): pass
