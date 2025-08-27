from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt
from rich.markdown import Markdown
import json
import os

FILE_NAME = "todo.json"
console = Console()

def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(FILE_NAME, "w") as f:
        json.dump(tasks, f, indent=4)

def show_tasks(tasks):
    if not tasks:
        console.print("[bold red]No tasks found.[/bold red]")
        return

    table = Table(title="Your To-Do List")
    table.add_column("No.", style="cyan", width=5)
    table.add_column("Task", style="yellow")
    table.add_column("Status", style="green")

    for i, task in enumerate(tasks, start=1):
        status = "✅ Done" if task["done"] else "❌ Pending"
        table.add_row(str(i), task["task"], status)

    console.print(table)

def add_task(tasks):
    task = Prompt.ask("[bold green]Enter new task[/bold green]")
    tasks.append({"task": task, "done": False})
    save_tasks(tasks)
    console.print(f"[bold cyan]Task added:[/bold cyan] {task}")

def mark_done(tasks):
    show_tasks(tasks)
    if not tasks:
        return
    num = Prompt.ask("[bold magenta]Enter task number to mark done[/bold magenta]")
    try:
        idx = int(num) - 1
        if 0 <= idx < len(tasks):
            tasks[idx]["done"] = True
            save_tasks(tasks)
            console.print(f"[green]Task {num} marked as done![/green]")
        else:
            console.print("[red]Invalid task number.[/red]")
    except ValueError:
        console.print("[red]Please enter a valid number.[/red]")

def delete_task(tasks):
    show_tasks(tasks)
    if not tasks:
        return
    num = Prompt.ask("[bold red]Enter task number to delete[/bold red]")
    try:
        idx = int(num) - 1
        if 0 <= idx < len(tasks):
            deleted = tasks.pop(idx)
            save_tasks(tasks)
            console.print(f"[bold red]Deleted:[/bold red] {deleted['task']}")
        else:
            console.print("[red]Invalid task number.[/red]")
    except ValueError:
        console.print("[red]Please enter a valid number.[/red]")

def main():
    tasks = load_tasks()
    console.print(Markdown("# ✅ Rich To-Do List"))
    
    while True:
        console.print("\n[bold blue]--- MENU ---[/bold blue]")
        console.print("1. Show tasks")
        console.print("2. Add task")
        console.print("3. Mark task as done")
        console.print("4. Delete task")
        console.print("5. Quit")

        choice = Prompt.ask("[bold yellow]Choose an option[/bold yellow]")
        
        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            mark_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            console.print("[bold cyan]Goodbye! 👋[/bold cyan]")
            break
        else:
            console.print("[red]Invalid choice, try again.[/red]")

if __name__ == "__main__":
    main()