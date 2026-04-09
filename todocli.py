import typer
from database import connect_db

app = typer.Typer(add_completion=False)
conn = connect_db()

@app.command(short_help="adds a new task")
def add(task: str, category: str):
    typer.echo(f"Adding {task}, {category}")
    
@app.command(short_help="deletes a task")
def delete(id: int):
    typer.echo(f"deleting {id}")
    
@app.command(short_help="updates a task")
def update(id: int):
    typer.echo(f"Updating task {id}")

@app.command(short_help="set a task as completed")
def complete(id: int):
    typer.echo(f"Task {id} mark as completed")
    
@app.command(short_help="list all the tasks")
def show():
    typer.echo(f"Show all the tasks")
    
def main():
    app()

if __name__ == "__main__":
    app()