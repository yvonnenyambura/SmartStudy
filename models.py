import sqlite3
import os

DB_NAME = "smartstudy.db"

# ---------------- Database Setup ----------------
def create_tables():
    if not os.path.exists(DB_NAME):
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        # Users table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        """)

        # Subjects table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS subjects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                completed INTEGER DEFAULT 0
            )
        """)

        # Schedule table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS schedule (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                subject_id INTEGER,
                study_date TEXT,
                FOREIGN KEY (subject_id) REFERENCES subjects(id)
            )
        """)

        conn.commit()
        conn.close()

# ---------------- User Functions ----------------
def get_user(username, password=None):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    if password:
        cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    else:
        cursor.execute("SELECT * FROM users WHERE username=?", (username,))
    user = cursor.fetchone()
    conn.close()
    return user

def add_user(username, password):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
    conn.commit()
    conn.close()

# ---------------- Subject Functions ----------------
def get_subjects():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, completed FROM subjects")
    rows = cursor.fetchall()
    conn.close()
    subjects = [{'id': row[0], 'name': row[1], 'completed': row[2]} for row in rows]
    return subjects

def add_subject(name):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO subjects (name) VALUES (?)", (name,))
    conn.commit()
    conn.close()
