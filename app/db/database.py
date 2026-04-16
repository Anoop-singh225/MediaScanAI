import sqlite3
import os

DB_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(DB_DIR, "health_logs.db")

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS daily_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            mood TEXT,
            sleep_hours INTEGER,
            water_glasses INTEGER,
            pain_level INTEGER
        )
    ''')
    conn.commit()
    conn.close()
    print("Database initialized successfully at", DB_PATH)

def add_log(date: str, mood: str, sleep_hours: int, water_glasses: int, pain_level: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    # Replace log if it already exists for today
    cursor.execute('SELECT id FROM daily_logs WHERE date = ?', (date,))
    existing = cursor.fetchone()
    
    if existing:
        cursor.execute('''
            UPDATE daily_logs 
            SET mood=?, sleep_hours=?, water_glasses=?, pain_level=?
            WHERE date=?
        ''', (mood, sleep_hours, water_glasses, pain_level, date))
    else:
        cursor.execute('''
            INSERT INTO daily_logs (date, mood, sleep_hours, water_glasses, pain_level)
            VALUES (?, ?, ?, ?, ?)
        ''', (date, mood, sleep_hours, water_glasses, pain_level))
    
    conn.commit()
    conn.close()

def get_recent_logs(limit: int = 7):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM daily_logs ORDER BY date DESC LIMIT ?', (limit,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]
