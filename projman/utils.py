from rich.console import Console
from rich.table import Table
from rich import print as rprint

console = Console()

def print_success(message: str):
    rprint(f"[bold green]✅ {message}[/bold green]")

def print_error(message: str):
    rprint(f"[bold red]❌ {message}[/bold red]")

def print_warning(message: str):
    rprint(f"[bold yellow]⚠️  {message}[/bold yellow]")

def display_users_table(users):
    table = Table(title="👥 All Users")
    table.add_column("ID", style="cyan")
    table.add_column("Username", style="magenta")
    table.add_column("Name", style="green")
    table.add_column("Projects", justify="right")

    for user in users:
        table.add_row(
            str(user.user_id),
            user.username,
            user.name or "-",
            str(len(user.projects))
        )
    console.print(table)

def display_projects_table(projects):
    table = Table(title="📋 Projects")
    table.add_column("ID", style="cyan")
    table.add_column("Project Name", style="magenta")
    table.add_column("Owner", style="green")
    table.add_column("Tasks", justify="right")
    table.add_column("Completed", justify="right")

    for p in projects:
        completed = len(p.get_completed_tasks())
        total = len(p.tasks)
        table.add_row(
            str(p.project_id),
            p.name,
            p.owner,
            str(total),
            f"{completed}/{total}"
        )
    console.print(table)