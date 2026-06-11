import json
import os
from typing import List, Dict
from .models import User, Project, Task

DATA_FILE = "data/data.json"

class Storage:
    def __init__(self):
        self.users: List[User] = []
        self._ensure_data_dir()

    def _ensure_data_dir(self):
        os.makedirs("data", exist_ok=True)

    def save_data(self):
        """Save all users and their projects/tasks to JSON"""
        data = {
            "users": [user.to_dict() for user in self.users]
        }
        try:
            with open(DATA_FILE, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
            print("✅ Data saved successfully!")
        except Exception as e:
            print(f"❌ Error saving data: {e}")

    def load_data(self):
        """Load users, projects, and tasks from JSON"""
        if not os.path.exists(DATA_FILE):
            self.users = []
            return

        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            
            self.users = [User.from_dict(user_data) for user_data in data.get("users", [])]
            print(f"✅ Loaded {len(self.users)} user(s) from storage.")
        except Exception as e:
            print(f"⚠️ Error loading data: {e}. Starting with empty data.")
            self.users = []

    def get_user_by_username(self, username: str):
        for user in self.users:
            if user.username.lower() == username.lower():
                return user
        return None

    def get_all_users(self):
        return self.users

    def add_user(self, user: User):
        # Assign ID if not present
        if user.user_id is None:
            user.user_id = len(self.users) + 1
        self.users.append(user)
        self.save_data()
        return user

    def get_project_by_id(self, project_id: int):
        for user in self.users:
            for project in user.projects:
                if project.project_id == project_id:
                    return project
        return None