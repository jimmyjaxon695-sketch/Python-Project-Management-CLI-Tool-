#!/usr/bin/env python3
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from cli.commands import build_parser
from cli.handlers import (
    handle_add_user, handle_list_users, handle_delete_user,
    handle_add_project, handle_list_projects, handle_view_project,
    handle_update_project, handle_delete_project,
    handle_add_task, handle_list_tasks, handle_complete_task,
    handle_update_task, handle_delete_task,
    handle_search,
)

COMMAND_MAP = {
    "add-user":        handle_add_user,
    "list-users":      handle_list_users,
    "delete-user":     handle_delete_user,
    "add-project":     handle_add_project,
    "list-projects":   handle_list_projects,
    "view-project":    handle_view_project,
    "update-project":  handle_update_project,
    "delete-project":  handle_delete_project,
    "add-task":        handle_add_task,
    "list-tasks":      handle_list_tasks,
    "complete-task":   handle_complete_task,
    "update-task":     handle_update_task,
    "delete-task":     handle_delete_task,
    "search":          handle_search,
}


def main():
    parser = build_parser()
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(0)

    handler = COMMAND_MAP.get(args.command)
    if handler:
        handler(args)


if __name__ == "__main__":
    main()