from datetime import datetime


class Task:
    STATUS_OPTIONS = ["todo", "in-progress", "done"]

    def __init__(self, title, description="", status="todo", assignee="", due_date="", created_at=None):
        self.title = title
        self.description = description
        self.status = status if status in self.STATUS_OPTIONS else "todo"
        self.assignee = assignee
        self.due_date = due_date
        self.created_at = created_at or datetime.now().isoformat()

    def complete(self):
        self.status = "done"

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "assignee": self.assignee,
            "due_date": self.due_date,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            title=data["title"],
            description=data.get("description", ""),
            status=data.get("status", "todo"),
            assignee=data.get("assignee", ""),
            due_date=data.get("due_date", ""),
            created_at=data.get("created_at"),
        )

    def __repr__(self):
        return f"Task(title={self.title!r}, status={self.status!r})"