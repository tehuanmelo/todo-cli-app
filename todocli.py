import typer
from rich.console import Console
from rich.table import Table
from database import connect_db, insert_todo, get_all_todos, delete_todo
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
def delete(todo_id: int):
    typer.echo(f"deleting todo: {id}")
    delete_todo(conn, todo_id)
    show()
    
    
@app.command(short_help="updates a task")
def update(id: int):
    typer.echo(f"Updating task {id}")

@app.command(short_help="set a task as completed")
def complete(id: int):
    typer.echo(f"Task {id} mark as completed")
    
@app.command(short_help="list all the tasks")
def show():
    tasks = get_all_todos(conn)
    console.print(f"[bold green]{len(tasks)} Todos[/bold green]", "💻")
    
    table = Table(show_header=True, header_style="bold green")
    table.add_column("#", width=6)
    table.add_column("Todo", min_width=20)
    table.add_column("Category", min_width=12, justify="right")
    table.add_column("Date", min_width=12, justify="right")
    table.add_column("Done", min_width=6, justify="center")
    
    for task in tasks:
        is_done = "✅" if task.status == 1 else "❌"
        table.add_row(str(task.id), task.task, task.category, task.date_added, is_done)
    console.print(table)
    
def main():
    app()

if __name__ == "__main__":
    app()