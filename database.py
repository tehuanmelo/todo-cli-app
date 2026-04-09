import sqlite3
from datetime import date
from model import Todo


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
    
def insert_todo(todo: Todo, conn):
    c = conn.cursor()
    with conn:
        c.execute('INSERT INTO todos (task, category, date_added, date_completed, status) VALUES (:task, :category, :date_added, :date_completed, :status)',
        {
            'task': todo.task,
            'category': todo.category,
            'date_added': todo.date_added,
            'date_completed': todo.date_completed,
            'status': todo.status,
        })
        
def get_all_todos(conn):
    c = conn.cursor()
    with conn:
        c.execute('SELECT * FROM todos')
        results = c.fetchall()
        return [Todo(*todo) for todo in results] if results else []
    
def delete_todo(conn, todo_id):
    c = conn.cursor()
    with conn:
        c.execute('DELETE FROM todos WHERE id = ?', (todo_id,))
        
def update_todo(conn, todo_id, task=None, category=None):
    c = conn.cursor()
    with conn:
        if task and category:
            c.execute('UPDATE todos SET task = ?, category = ? WHERE id = ?',
                      (task, category, todo_id))
        elif task:
            c.execute('UPDATE todos SET task = ? WHERE id = ?',
                      (task, todo_id))
        elif category:
            c.execute('UPDATE todos SET category = ? WHERE id = ?',
                      (category, todo_id))

def complete_todo(conn, todo_id):
    c = conn.cursor()
    with conn:
        today = date.today().isoformat()
        c.execute('UPDATE todos SET status = 1, date_completed = ? WHERE id = ?', (today, todo_id))
    
            
        
    
        
    
def connect_db():
    conn = sqlite3.connect('todos.db')
    create_table(conn)
    return conn
    
    

if __name__ == "__main__":
    connect_db()
    
    

    
