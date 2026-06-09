from datetime import datetime
from .task import Task


class Project:
    STATUS_OPTIONS = ["active", "on-hold", "completed", "archived"]

    def __init__(self, title, description="", owner="", status="active", contributors=None, created_at=None):
        self.title = title
        self.description = description
        self.owner = owner
        self.status = status if status in self.STATUS_OPTIONS else "active"
        self.contributors = contributors or []
        self.tasks = []
        self.created_at = created_at or datetime.now().isoformat()

    def add_task(self, task):
        if any(t.title == task.title for t in self.tasks):
            raise ValueError(f"Task '{task.title}' already exists in '{self.title}'.")
        self.tasks.append(task)

    def get_task(self, title):
        for task in self.tasks:
            if task.title.lower() == title.lower():
                return task
        return None

    def remove_task(self, title):
        for i, task in enumerate(self.tasks):
            if task.title.lower() == title.lower():
                del self.tasks[i]
                return True
        return False

    def completion_rate(self):
        if not self.tasks:
            return 0.0
        done = sum(1 for t in self.tasks if t.status == "done")
        return round((done / len(self.tasks)) * 100, 1)

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "owner": self.owner,
            "status": self.status,
            "contributors": self.contributors,
            "tasks": [t.to_dict() for t in self.tasks],
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data):
        project = cls(
            title=data["title"],
            description=data.get("description", ""),
            owner=data.get("owner", ""),
            status=data.get("status", "active"),
            contributors=data.get("contributors", []),
            created_at=data.get("created_at"),
        )
        project.tasks = [Task.from_dict(t) for t in data.get("tasks", [])]
        return project

    def __repr__(self):
        return f"Project(title={self.title!r}, owner={self.owner!r}, tasks={len(self.tasks)})"