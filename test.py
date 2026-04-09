import unittest
import sqlite3
from database import create_table, insert_todo
from model import Todo

class TestDataBase(unittest.TestCase):
    def setUp(self):
        self.conn = sqlite3.connect(":memory:")
        self.c = self.conn.cursor()
        create_table(self.conn)
    
    def tearDown(self):
        self.conn.close()
        
    def test_create_table(self):
        self.c.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='todos'")
        result = self.c.fetchone()
        self.assertIsNotNone(result)
        
    def test_insert_todo(self):
        todo = Todo('Study Python', "Programming")
        insert_todo(todo, self.conn)
        self.c.execute("SELECT * FROM todos")
        result = self.c.fetchone()
        self.assertEqual(result[0], todo.task)
        
        
if __name__ == "__main__":
    unittest.main()