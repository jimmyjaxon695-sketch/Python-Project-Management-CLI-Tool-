# 📦 Project Manager CLI

A Python command-line tool to manage users, projects, and tasks with full file persistence.

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
# Users
python main.py add-user --name "Alice" --email alice@dev.io --role admin
python main.py list-users
python main.py delete-user --name "Alice"

# Projects
python main.py add-project --user "Alice" --title "My App" --desc "A cool app"
python main.py list-projects
python main.py list-projects --user "Alice"
python main.py view-project --title "My App"
python main.py update-project --title "My App" --status completed
python main.py delete-project --title "My App"

# Tasks
python main.py add-task --project "My App" --title "Setup repo" --assignee "Alice" --due 2025-12-01
python main.py list-tasks --project "My App"
python main.py complete-task --project "My App" --task "Setup repo"
python main.py update-task --project "My App" --task "Setup repo" --status in-progress
python main.py delete-task --project "My App" --task "Setup repo"

# Search
python main.py search --keyword "design"
```

## Running Tests

```bash
pytest tests/ -v
```

## Project Structure

```
project_manager/
├── main.py
├── models/
│   ├── user.py
│   ├── project.py
│   └── task.py
├── cli/
│   ├── commands.py
│   └── handlers.py
├── utils/
│   ├── storage.py
│   └── display.py
├── data/
│   └── projects.json
├── tests/
│   └── test_models.py
├── requirements.txt
└── README.md
```