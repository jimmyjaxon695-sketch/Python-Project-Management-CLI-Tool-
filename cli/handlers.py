import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from models import User, Project, Task
from utils.storage import load_data, save_data
from utils.display import (
    print_users_table, print_projects_table, print_tasks_table,
    print_project_detail, print_success, print_error, print_info,
)


# ── Users ─────────────────────────────────────────────────────────────────────

def handle_add_user(args):
    data = load_data()
    if args.name in data["users"]:
        print_error(f"User '{args.name}' already exists.")
        return
    user = User(name=args.name, email=args.email, role=args.role)
    data["users"][args.name] = user.to_dict()
    save_data(data)
    print_success(f"User '{args.name}' created (role: {args.role}).")


def handle_list_users(args):
    data = load_data()
    print_users_table(data["users"])


def handle_delete_user(args):
    data = load_data()
    if args.name not in data["users"]:
        print_error(f"User '{args.name}' not found.")
        return
    del data["users"][args.name]
    save_data(data)
    print_success(f"User '{args.name}' deleted.")


# ── Projects ──────────────────────────────────────────────────────────────────

def handle_add_project(args):
    data = load_data()
    if args.user not in data["users"]:
        print_error(f"User '{args.user}' not found. Create the user first.")
        return
    if args.title in data["projects"]:
        print_error(f"Project '{args.title}' already exists.")
        return
    project = Project(
        title=args.title,
        description=args.desc,
        owner=args.user,
        contributors=args.contributors,
    )
    data["projects"][args.title] = project.to_dict()
    data["users"][args.user]["projects"].append(args.title)
    save_data(data)
    print_success(f"Project '{args.title}' created for user '{args.user}'.")


def handle_list_projects(args):
    data = load_data()
    print_projects_table(data["projects"], owner_filter=args.user)


def handle_view_project(args):
    data = load_data()
    if args.title not in data["projects"]:
        print_error(f"Project '{args.title}' not found.")
        return
    print_project_detail(data["projects"][args.title])


def handle_update_project(args):
    data = load_data()
    if args.title not in data["projects"]:
        print_error(f"Project '{args.title}' not found.")
        return
    proj = data["projects"][args.title]
    if args.status:
        proj["status"] = args.status
        print_success(f"Status updated to '{args.status}'.")
    if args.desc:
        proj["description"] = args.desc
        print_success("Description updated.")
    if args.add_contributor:
        if args.add_contributor not in proj["contributors"]:
            proj["contributors"].append(args.add_contributor)
            print_success(f"Added contributor '{args.add_contributor}'.")
        else:
            print_info(f"'{args.add_contributor}' is already a contributor.")
    save_data(data)


def handle_delete_project(args):
    data = load_data()
    if args.title not in data["projects"]:
        print_error(f"Project '{args.title}' not found.")
        return
    owner = data["projects"][args.title].get("owner")
    del data["projects"][args.title]
    if owner and owner in data["users"] and args.title in data["users"][owner]["projects"]:
        data["users"][owner]["projects"].remove(args.title)
    save_data(data)
    print_success(f"Project '{args.title}' deleted.")


# ── Tasks ─────────────────────────────────────────────────────────────────────

def handle_add_task(args):
    data = load_data()
    if args.project not in data["projects"]:
        print_error(f"Project '{args.project}' not found.")
        return
    tasks = data["projects"][args.project]["tasks"]
    if any(t["title"] == args.title for t in tasks):
        print_error(f"Task '{args.title}' already exists in '{args.project}'.")
        return
    task = Task(
        title=args.title,
        description=args.desc,
        assignee=args.assignee,
        due_date=args.due,
    )
    tasks.append(task.to_dict())
    save_data(data)
    print_success(f"Task '{args.title}' added to '{args.project}'.")


def handle_list_tasks(args):
    data = load_data()
    if args.project not in data["projects"]:
        print_error(f"Project '{args.project}' not found.")
        return
    tasks = data["projects"][args.project]["tasks"]
    print_tasks_table(tasks, args.project)


def handle_complete_task(args):
    data = load_data()
    if args.project not in data["projects"]:
        print_error(f"Project '{args.project}' not found.")
        return
    for task in data["projects"][args.project]["tasks"]:
        if task["title"].lower() == args.task.lower():
            task["status"] = "done"
            save_data(data)
            print_success(f"Task '{task['title']}' marked as done.")
            return
    print_error(f"Task '{args.task}' not found.")


def handle_update_task(args):
    data = load_data()
    if args.project not in data["projects"]:
        print_error(f"Project '{args.project}' not found.")
        return
    for task in data["projects"][args.project]["tasks"]:
        if task["title"].lower() == args.task.lower():
            if args.status:
                task["status"] = args.status
            if args.assignee:
                task["assignee"] = args.assignee
            save_data(data)
            print_success(f"Task '{task['title']}' updated.")
            return
    print_error(f"Task '{args.task}' not found.")


def handle_delete_task(args):
    data = load_data()
    if args.project not in data["projects"]:
        print_error(f"Project '{args.project}' not found.")
        return
    tasks = data["projects"][args.project]["tasks"]
    for i, task in enumerate(tasks):
        if task["title"].lower() == args.task.lower():
            del tasks[i]
            save_data(data)
            print_success(f"Task '{args.task}' deleted from '{args.project}'.")
            return
    print_error(f"Task '{args.task}' not found.")


# ── Search ────────────────────────────────────────────────────────────────────

def handle_search(args):
    data = load_data()
    kw = args.keyword.lower()
    matched_projects = {
        k: v for k, v in data["projects"].items()
        if kw in k.lower() or kw in v.get("description", "").lower()
    }
    matched_tasks = {}
    for proj_title, proj in data["projects"].items():
        hits = [
            t for t in proj["tasks"]
            if kw in t["title"].lower() or kw in t.get("description", "").lower()
        ]
        if hits:
            matched_tasks[proj_title] = hits

    if matched_projects:
        print_info(f"Projects matching '{args.keyword}':")
        print_projects_table(matched_projects)
    if matched_tasks:
        for proj_title, tasks in matched_tasks.items():
            print_info(f"Tasks in '{proj_title}' matching '{args.keyword}':")
            print_tasks_table(tasks, proj_title)
    if not matched_projects and not matched_tasks:
        print_info(f"No results found for '{args.keyword}'.")