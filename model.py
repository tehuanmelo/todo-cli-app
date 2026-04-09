from datetime import date

class Todo:
    def __init__(self, task, category, id=None,
                 date_added=None, date_completed=None,
                 status=None):
        self.task = task
        self.category = category
        self.id = id
        self.date_added = date_added if date_added else date.today().isoformat()
        self.date_completed = date_completed if date_completed else None
        self.status = status if status else 1 # 1 = pending 2 = completed
        