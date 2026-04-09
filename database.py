import sqlite3
from datetime import date

conn = sqlite3.connect('todos.db')

def create_table(conn):
    c = conn.cursor()   
    c.execute("""CREATE TABLE IF NOT EXISTS todos (
        task TEXT,
        category TEXT,
        date_added TEXT,
        date_completed TEXT,
        status INTEGER,
        id INTEGER PRIMARY KEY AUTOINCREMENT
        )""")
    conn.commit()
    
create_table(conn)

    
