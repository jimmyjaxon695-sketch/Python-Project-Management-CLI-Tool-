from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

console = Console()


def print_success(msg):
    console.print(f"[bold green]✔ {msg}[/bold green]")


def print_error(msg):
    console.print(f"[bold red]✘ {msg}[/bold red]")


def print_info(msg):
    console.print(f"[bold cyan]ℹ {msg}[/bold cyan]")


def _status_color(status):
    return {
        "todo": "yellow",
        "in-progress": "blue",
        "done": "green",
        "active": "green",
        "on-hold": "yellow",
        "completed": "cyan",
        "archived": "dim",
    }.get(status, "white")


def print_users_table(users):
    if not users:
        print_info("No users found.")
        return
    table = Table(title="👥 Users", box=box.ROUNDED, show_lines=True)
    table.add_column("Name", style="bold white")
    table.add_column("Email", style="cyan")
    table.add_column("Role", style="magenta")
    table.add_column("Projects", justify="center")
    table.add_column("Created", style="dim")
    for u in users.values():
        table.add_row(
            u["name"],
            u.get("email", "—"),
            u.get("role", "developer"),
            str(len(u.get("projects", []))),
            u.get("created_at", "")[:10],
        )
    console.print(table)


def print_projects_table(projects, owner_filter=None):
    filtered = {
        k: v for k, v in projects.items()
        if owner_filter is None or v.get("owner", "").lower() == owner_filter.lower()
    }
    if not filtered:
        print_info("No projects found.")
        return
    table = Table(title="📁 Projects", box=box.ROUNDED, show_lines=True)
    table.add_column("Title", style="bold white")
    table.add_column("Owner", style="cyan")
    table.add_column("Status")
    table.add_column("Tasks", justify="center")
    table.add_column("Done %", justify="center")
    table.add_column("Contributors")
    for p in filtered.values():
        tasks = p.get("tasks", [])
        done = sum(1 for t in tasks if t.get("status") == "done")
        pct = f"{round(done / len(tasks) * 100)}%" if tasks else "—"
        status = p.get("status", "active")
        color = _status_color(status)
        table.add_row(
            p["title"],
            p.get("owner", "—"),
            f"[{color}]{status}[/{color}]",
            str(len(tasks)),
            pct,
            ", ".join(p.get("contributors", [])) or "—",
        )
    console.print(table)


def print_tasks_table(tasks, project_title=""):
    if not tasks:
        print_info("No tasks found.")
        return
    title = f"📋 Tasks — {project_title}" if project_title else "📋 Tasks"
    table = Table(title=title, box=box.ROUNDED, show_lines=True)
    table.add_column("Title", style="bold white")
    table.add_column("Status")
    table.add_column("Assignee", style="cyan")
    table.add_column("Due Date", style="dim")
    table.add_column("Description")
    for t in tasks:
        status = t.get("status", "todo")
        color = _status_color(status)
        table.add_row(
            t["title"],
            f"[{color}]{status}[/{color}]",
            t.get("assignee", "—"),
            t.get("due_date", "—") or "—",
            t.get("description", "")[:50],
        )
    console.print(table)


def print_project_detail(project):
    status = project.get("status", "active")
    color = _status_color(status)
    tasks = project.get("tasks", [])
    done = sum(1 for t in tasks if t.get("status") == "done")
    pct = f"{round(done / len(tasks) * 100)}%" if tasks else "0%"
    info = (
        f"[bold]Owner:[/bold] {project.get('owner', '—')}\n"
        f"[bold]Status:[/bold] [{color}]{status}[/{color}]\n"
        f"[bold]Contributors:[/bold] {', '.join(project.get('contributors', [])) or '—'}\n"
        f"[bold]Progress:[/bold] {done}/{len(tasks)} tasks done ({pct})\n"
        f"[bold]Created:[/bold] {project.get('created_at', '')[:10]}\n\n"
        f"{project.get('description', '')}"
    )
    console.print(Panel(info, title=f"[bold cyan]{project['title']}[/bold cyan]", expand=False))
    if tasks:
        print_tasks_table(tasks, project["title"])