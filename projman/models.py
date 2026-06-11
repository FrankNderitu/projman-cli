import json
from datetime import datetime
from typing import List, Optional

class Task:
    def __init__(self, title: str, description: str = "", assigned_to: str = "", task_id: Optional[int] = None):
        self.task_id = task_id
        self.title = title
        self.description = description
        self.assigned_to = assigned_to
        self.completed = False
        self.created_at = datetime.now().isoformat()

    def complete(self):
        self.completed = True

    def to_dict(self):
        return {
            "task_id": self.task_id,
            "title": self.title,
            "description": self.description,
            "assigned_to": self.assigned_to,
            "completed": self.completed,
            "created_at": self.created_at
        }

    @classmethod
    def from_dict(cls, data):
        task = cls(
            title=data["title"],
            description=data.get("description", ""),
            assigned_to=data.get("assigned_to", ""),
            task_id=data.get("task_id")
        )
        task.completed = data.get("completed", False)
        task.created_at = data.get("created_at", datetime.now().isoformat())
        return task

    def __str__(self):
        status = "✅" if self.completed else "⏳"
        return f"{status} {self.title} (Assigned to: {self.assigned_to})"


class Project:
    def __init__(self, name: str, description: str = "", owner: str = "", project_id: Optional[int] = None):
        self.project_id = project_id
        self.name = name
        self.description = description
        self.owner = owner
        self.tasks: List[Task] = []
        self.created_at = datetime.now().isoformat()

    def add_task(self, task: Task):
        self.tasks.append(task)

    def get_completed_tasks(self):
        return [task for task in self.tasks if task.completed]

    def to_dict(self):
        return {
            "project_id": self.project_id,
            "name": self.name,
            "description": self.description,
            "owner": self.owner,
            "tasks": [task.to_dict() for task in self.tasks],
            "created_at": self.created_at
        }

    @classmethod
    def from_dict(cls, data):
        project = cls(
            name=data["name"],
            description=data.get("description", ""),
            owner=data.get("owner", ""),
            project_id=data.get("project_id")
        )
        project.tasks = [Task.from_dict(t) for t in data.get("tasks", [])]
        project.created_at = data.get("created_at", datetime.now().isoformat())
        return project

    def __str__(self):
        return f"Project: {self.name} (Owner: {self.owner}) - {len(self.tasks)} tasks"


class User:
    def __init__(self, username: str, name: str = "", user_id: Optional[int] = None):
        self.user_id = user_id
        self.username = username
        self.name = name
        self.projects: List[Project] = []

    def add_project(self, project: Project):
        self.projects.append(project)

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "username": self.username,
            "name": self.name,
            "projects": [p.to_dict() for p in self.projects]
        }

    @classmethod
    def from_dict(cls, data):
        user = cls(
            username=data["username"],
            name=data.get("name", ""),
            user_id=data.get("user_id")
        )
        user.projects = [Project.from_dict(p) for p in data.get("projects", [])]
        return user

    def __str__(self):
        return f"User: {self.name or self.username} (@{self.username})"