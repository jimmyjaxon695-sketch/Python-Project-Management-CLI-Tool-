import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pytest
from models.user import User
from models.project import Project
from models.task import Task


def test_task_default_status():
    task = Task(title="Write tests")
    assert task.status == "todo"


def test_task_complete():
    task = Task(title="Deploy app")
    task.complete()
    assert task.status == "done"


def test_task_invalid_status_defaults_to_todo():
    task = Task(title="Broken", status="flying")
    assert task.status == "todo"


def test_task_serialization_roundtrip():
    task = Task(title="Fix bug", description="Critical", assignee="Alice", due_date="2025-12-01")
    restored = Task.from_dict(task.to_dict())
    assert restored.title == task.title
    assert restored.assignee == task.assignee


def test_project_add_task():
    project = Project(title="My App", owner="Alice")
    project.add_task(Task(title="Setup repo"))
    assert len(project.tasks) == 1


def test_project_duplicate_task_raises():
    project = Project(title="My App", owner="Alice")
    project.add_task(Task(title="Setup repo"))
    with pytest.raises(ValueError):
        project.add_task(Task(title="Setup repo"))


def test_project_completion_rate_empty():
    project = Project(title="Empty Project")
    assert project.completion_rate() == 0.0


def test_project_completion_rate():
    project = Project(title="Half Done")
    project.tasks = [Task(title="T1", status="done"), Task(title="T2", status="todo")]
    assert project.completion_rate() == 50.0


def test_project_remove_task():
    project = Project(title="Work")
    project.add_task(Task(title="Do something"))
    assert project.remove_task("Do something") is True
    assert len(project.tasks) == 0


def test_project_get_task():
    project = Project(title="Work")
    project.add_task(Task(title="Do something"))
    assert project.get_task("do something") is not None


def test_project_serialization_roundtrip():
    project = Project(title="Big Build", owner="Bob", contributors=["Alice"])
    project.add_task(Task(title="Init"))
    restored = Project.from_dict(project.to_dict())
    assert restored.title == project.title
    assert len(restored.tasks) == 1


def test_user_creation():
    user = User(name="Alice", email="alice@dev.io", role="admin")
    assert user.name == "Alice"
    assert user.role == "admin"


def test_user_serialization_roundtrip():
    user = User(name="Bob", email="bob@dev.io")
    user.projects = ["Project X"]
    restored = User.from_dict(user.to_dict())
    assert restored.projects == ["Project X"]