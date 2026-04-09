import unittest
import sqlite3
from database import create_table

class TestDataBase(unittest.TestCase):
    def setUp(self):
        self.conn = sqlite3.connect(":memory:")
    
    def tearDown(self):
        self.conn.close()
        
    def test_create_table(self):
        create_table(self.conn)
        c = self.conn.cursor()
        c.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='todos'")
        result = c.fetchone()
        self.assertIsNotNone(result)
        
if __name__ == "__main__":
    unittest.main()