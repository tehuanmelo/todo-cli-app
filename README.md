# 📝 To-Do CLI Application

## 📌 Description

This is a simple command-line To-Do application built with Python.

It allows you to manage your daily tasks directly from the terminal using clean and interactive commands. Tasks are stored locally using a SQLite database, so your data persists between runs.

![App Screenshot](images/show.png)

---

## 🚀 Features

- Add new tasks with a category
- Update task name and/or category
- Delete tasks by ID
- Mark tasks as completed
- View all tasks in a formatted table
- Automatic database creation
- Local persistent storage using SQLite
- Simple CLI interface using Typer
- Colored terminal output using Rich
- Installation script for quick setup

---

## 🧰 Tech Stack

- Python 3
- SQLite (built-in database)
- Typer (CLI framework)
- Rich (terminal UI)
- Bash (installation script)

---

## ⚙️ Installation

### Automatic Installation (Recommended)

Run the install script:

```bash
chmod +x install.sh
./install.sh
```

This script will:
- Check if Python is installed
- Create a virtual environment (.venv)
- Activate the environment
- Upgrade pip
- Install dependencies from requirements.txt

---

## ▶️ Usage

### You can run the app in two ways:

![App Screenshot](images/python_help.png)

```bash
python3 todocli.py --help
```
### or

![App Screenshot](images/help.png)

```bash
./todocli.py --help
```

### ➕ Add a task

![App Screenshot](images/add.png)

```bash
./todocli.py add "Study Python" "Programming"
```


### 📋 Show all tasks

![App Screenshot](images/show.png)

```bash
./todocli.py show
```

### ❌ Delete a task

![App Screenshot](images/delete.png)

```bash
./todocli.py delete 1
```

### ✏️ Update a task

![App Screenshot](images/update.png)

```bash
./todocli.py update 1 --task "New Task" --category "New Category"
```
***Note: You can update only one field if needed.***

✅ Mark a task as completed

![App Screenshot](images/complete.png)

```bash
./todocli.py complete 1
```

## 📁 Project Structure

```bash
to-do-cli-app/
│
├── todocli.py       # CLI commands and UI
├── database.py      # Database operations (CRUD)
├── model.py         # Todo data model
├── test.py          # Unit tests
├── install.sh       # Installation script
├── requirements.txt # Dependencies
└── todos.db         # SQLite database (auto-created)
```

### Explanation
- **todocli.py**
    - Entry point of the application
    - Defines CLI commands using Typer
    - Displays tasks using Rich tables
- **database.py**
    - Handles database connection and queries
    - Creates the table automatically if it does not exist
    - Contains all CRUD operations
- **model.py**
    - Defines the Todo object
    - Automatically sets default values (date, status)
- **install.sh**
    - Automates project setup
    - Creates and activates virtual environment
    - Installs dependencies
- **test.py**
    - Basic unit tests for database functionality

---

## 🧠 Core Logic

### Todo Model

Each task contains:
- task → task description
- category → task category
- date_added → automatically generated
- date_completed → set when task is completed
- status →
    - 1 = completed
    - 2 = pending
- id → unique auto-incremented identifier

### Database Behavior
- On start → connects to todos.db
- If table does not exist → it is created automatically
- Operations:
    - INSERT → add new task
    - SELECT → fetch all tasks
    - UPDATE → edit or complete tasks
    - DELETE → remove tasks

---
## 🧪 Examples

### Example Output
![App Screenshot](images/screenshot.png)

---

## 🎯 Learning Goals

This project was built to practice:

- Building CLI applications with Typer
- Working with SQLite databases
- Structuring Python projects
- Writing clean and maintainable code

---

## 🔮 Future Improvements

- Add due dates
- Add priorities
- Add filtering (by category/status)
- Convert to interactive TUI
- Export tasks (CSV/JSON)

---

## 👨‍💻 Author

Tehuan Melo  
Developer

- GitHub: https://github.com/tehuanmelo
- LinkedIn: https://www.linkedin.com/feed/

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Status](https://img.shields.io/badge/status-active-success)