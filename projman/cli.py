import argparse
from .models import User, Project, Task
from .storage import Storage
from .utils import print_success, print_error, print_warning, display_users_table, display_projects_table

class ProjectCLI:
    def __init__(self):
        self.storage = Storage()
        self.storage.load_data()

    def add_user(self, username: str, name: str = ""):
        if self.storage.get_user_by_username(username):
            print_error(f"User with username '{username}' already exists!")
            return
        
        user = User(username=username, name=name)
        self.storage.add_user(user)
        print_success(f"User '{username}' created successfully!")

    def list_users(self):
        users = self.storage.get_all_users()
        if not users:
            print_warning("No users found.")
            return
        display_users_table(users)

    def add_project(self, username: str, project_name: str, description: str = ""):
        user = self.storage.get_user_by_username(username)
        if not user:
            print_error(f"User '{username}' not found!")
            return
        
        # Assign project ID
        all_projects = []
        for u in self.storage.users:
            all_projects.extend(u.projects)
        project_id = len(all_projects) + 1

        project = Project(
            name=project_name,
            description=description,
            owner=username,
            project_id=project_id
        )
        
        user.add_project(project)
        self.storage.save_data()
        print_success(f"Project '{project_name}' added to user '{username}'!")

    def list_projects(self, username: str = None):
        if username:
            user = self.storage.get_user_by_username(username)
            if not user:
                print_error(f"User '{username}' not found!")
                return
            projects = user.projects
            title = f"Projects for {username}"
        else:
            projects = []
            for user in self.storage.users:
                projects.extend(user.projects)
            title = "All Projects"

        if not projects:
            print_warning("No projects found.")
            return
        
        display_projects_table(projects)

    def add_task(self, project_id: int, title: str, description: str = "", assigned_to: str = ""):
        project = self.storage.get_project_by_id(project_id)
        if not project:
            print_error(f"Project with ID {project_id} not found!")
            return

        # Assign task ID
        task_id = len(project.tasks) + 1
        task = Task(title=title, description=description, assigned_to=assigned_to, task_id=task_id)
        
        project.add_task(task)
        self.storage.save_data()
        print_success(f"Task '{title}' added to project '{project.name}'!")

    def complete_task(self, project_id: int, task_id: int):
        project = self.storage.get_project_by_id(project_id)
        if not project:
            print_error(f"Project with ID {project_id} not found!")
            return

        for task in project.tasks:
            if task.task_id == task_id:
                task.complete()
                self.storage.save_data()
                print_success(f"Task '{task.title}' marked as completed! ✅")
                return
        
        print_error(f"Task with ID {task_id} not found in project {project_id}!")