from datetime import date

class Todo:
    def __init__(self, task, category,
                 date_added=None, date_completed=None,
                 status=None, id=None,):
        self.task = task
        self.category = category
        self.date_added = date_added if date_added else date.today().isoformat()
        self.date_completed = date_completed if date_completed else None
        self.status = status if status else 2 # 1 = completed 2 = pending
        self.id = id if id else None
        