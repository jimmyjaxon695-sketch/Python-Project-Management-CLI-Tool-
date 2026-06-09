import argparse


def build_parser():
    parser = argparse.ArgumentParser(
        prog="pm",
        description="📦 Project Manager CLI — manage users, projects, and tasks",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py add-user --name "Alice" --email alice@dev.io --role admin
  python main.py list-users
  python main.py add-project --user "Alice" --title "My App" --desc "A cool app"
  python main.py list-projects --user "Alice"
  python main.py add-task --project "My App" --title "Setup repo" --assignee "Alice"
  python main.py complete-task --project "My App" --task "Setup repo"
  python main.py view-project --title "My App"
        """,
    )
    sub = parser.add_subparsers(dest="command", metavar="COMMAND")

    # ── Users ──────────────────────────────────────────
    p_add_user = sub.add_parser("add-user", help="Create a new user")
    p_add_user.add_argument("--name", required=True, help="User full name")
    p_add_user.add_argument("--email", default="", help="User email")
    p_add_user.add_argument("--role", default="developer", help="User role")

    sub.add_parser("list-users", help="List all users")

    p_del_user = sub.add_parser("delete-user", help="Delete a user")
    p_del_user.add_argument("--name", required=True, help="Name of user to delete")

    # ── Projects ───────────────────────────────────────
    p_add_proj = sub.add_parser("add-project", help="Add a project for a user")
    p_add_proj.add_argument("--user", required=True, help="Owner username")
    p_add_proj.add_argument("--title", required=True, help="Project title")
    p_add_proj.add_argument("--desc", default="", help="Project description")
    p_add_proj.add_argument("--contributors", nargs="*", default=[], help="Contributor names")

    p_list_proj = sub.add_parser("list-projects", help="List all projects")
    p_list_proj.add_argument("--user", default=None, help="Filter by owner")

    p_view_proj = sub.add_parser("view-project", help="View full project details")
    p_view_proj.add_argument("--title", required=True, help="Project title")

    p_upd_proj = sub.add_parser("update-project", help="Update a project")
    p_upd_proj.add_argument("--title", required=True, help="Project title")
    p_upd_proj.add_argument(
        "--status",
        choices=["active", "on-hold", "completed", "archived"],
        help="New status"
    )
    p_upd_proj.add_argument("--desc", help="New description")
    p_upd_proj.add_argument("--add-contributor", dest="add_contributor", help="Add a contributor")

    p_del_proj = sub.add_parser("delete-project", help="Delete a project")
    p_del_proj.add_argument("--title", required=True, help="Project title")

    # ── Tasks ──────────────────────────────────────────
    p_add_task = sub.add_parser("add-task", help="Add a task to a project")
    p_add_task.add_argument("--project", required=True, help="Project title")
    p_add_task.add_argument("--title", required=True, help="Task title")
    p_add_task.add_argument("--desc", default="", help="Task description")
    p_add_task.add_argument("--assignee", default="", help="Assigned user")
    p_add_task.add_argument("--due", default="", help="Due date (YYYY-MM-DD)")

    p_list_tasks = sub.add_parser("list-tasks", help="List tasks for a project")
    p_list_tasks.add_argument("--project", required=True, help="Project title")

    p_complete = sub.add_parser("complete-task", help="Mark a task as done")
    p_complete.add_argument("--project", required=True, help="Project title")
    p_complete.add_argument("--task", required=True, help="Task title")

    p_upd_task = sub.add_parser("update-task", help="Update a task")
    p_upd_task.add_argument("--project", required=True, help="Project title")
    p_upd_task.add_argument("--task", required=True, help="Task title")
    p_upd_task.add_argument(
        "--status",
        choices=["todo", "in-progress", "done"],
        help="New status"
    )
    p_upd_task.add_argument("--assignee", help="New assignee")

    p_del_task = sub.add_parser("delete-task", help="Delete a task")
    p_del_task.add_argument("--project", required=True, help="Project title")
    p_del_task.add_argument("--task", required=True, help="Task title")

    # ── Search ─────────────────────────────────────────
    p_search = sub.add_parser("search", help="Search projects and tasks")
    p_search.add_argument("--keyword", required=True, help="Search keyword")

    return parser