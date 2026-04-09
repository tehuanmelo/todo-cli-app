#!/usr/bin/env python3

import typer
import os
from rich.console import Console
from rich.table import Table
from database import connect_db, insert_todo, get_all_todos, delete_todo, update_todo, complete_todo
from model import Todo

app = typer.Typer(add_completion=False)
conn = connect_db()
console = Console()

@app.command(short_help="adds a new task")
def add(task: str, category: str):
    typer.echo(f"Adding {task}, {category}")
    todo = Todo(task, category)
    insert_todo(todo, conn)
    show()
    
    
@app.command(short_help="deletes a task")
def delete(todo_id: str):
    typer.echo(f"deleting todo: {id}")
    delete_todo(conn, todo_id)
    show()
    
    
@app.command(short_help="updates a task")
def update(todo_id: str, task: str=None, category: str=None):
    typer.echo(f"Updating task {id}")
    update_todo(conn, todo_id, task, category)
    show()

@app.command(short_help="set a task as completed")
def complete(todo_id: str):
    typer.echo(f"Task {id} marked as completed")
    complete_todo(conn, todo_id)
    show()
      
@app.command(short_help="list all the tasks")
def show():
    clear_terminal()
    tasks = get_all_todos(conn)
    print("").__format__
    
    table = Table(show_header=True, header_style="bold green")
    table.add_column("#id", width=6)
    table.add_column("Todo", min_width=20)
    table.add_column("Category", min_width=12, justify="right")
    table.add_column("Date Added", min_width=12, style="blue", justify="right")
    table.add_column("Completed At", min_width=12, style="yellow", justify="right")
    table.add_column("Done", min_width=6, justify="center")
    
    for task in tasks:
        is_done = "✅" if task.status == 1 else "❌"
        table.add_row(str(task.id), task.task, task.category, task.date_added, task.date_completed, is_done)
    console.print(table)
    console.print(f"  [bold green]{len(tasks)} Todos[/bold green]", "💻")
    
def clear_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')
    
def main():
    app()

if __name__ == "__main__":
    app()