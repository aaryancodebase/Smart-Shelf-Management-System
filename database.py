import sqlite3

def init_db():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        item_name TEXT,
        quantity INTEGER,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


def insert_log(item_name, quantity):
    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute("INSERT INTO logs (item_name, quantity) VALUES (?, ?)", (item_name, quantity))

    conn.commit()
    conn.close()


def get_logs():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute("SELECT * FROM logs ORDER BY timestamp DESC LIMIT 20")
    data = c.fetchall()

    conn.close()
    return data

def get_item_history(item_name):
    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute("""
        SELECT quantity, timestamp 
        FROM logs 
        WHERE item_name = ? 
        ORDER BY timestamp ASC
    """, (item_name,))

    data = c.fetchall()
    conn.close()
    return data