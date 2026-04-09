import sqlite3
from datetime import date

conn = sqlite3.connect('todos.db')
c = conn.cursor()

def create_table():
    c.execute("""CREATE TABLE IF NOT EXISTS todos (
        task TEXT,
        category TEXT,
        date_added TEXT,
        date_completed TEXT,
        status INTEGER,
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        )""")
    
create_table()
