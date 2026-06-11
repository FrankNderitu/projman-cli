#!/usr/bin/env python3
import argparse
from projman.cli import ProjectCLI
from projman.utils import print_error

def main():
    cli = ProjectCLI()
    
    parser = argparse.ArgumentParser(description="Projman - Project Management CLI Tool")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add User
    add_user = subparsers.add_parser("add-user", help="Create a new user")
    add_user.add_argument("username", help="Username (unique)")
    add_user.add_argument("-n", "--name", help="Full name of the user", default="")

    # List Users
    subparsers.add_parser("list-users", help="List all users")

    # Add Project
    add_project = subparsers.add_parser("add-project", help="Add a project to a user")
    add_project.add_argument("username", help="Username to assign the project to")
    add_project.add_argument("project_name", help="Name of the project")
    add_project.add_argument("-d", "--description", help="Project description", default="")

    # List Projects
    list_projects = subparsers.add_parser("list-projects", help="List projects")
    list_projects.add_argument("-u", "--username", help="Filter by username", default=None)

    # Add Task
    add_task = subparsers.add_parser("add-task", help="Add a task to a project")
    add_task.add_argument("project_id", type=int, help="Project ID")
    add_task.add_argument("title", help="Task title")
    add_task.add_argument("-d", "--description", help="Task description", default="")
    add_task.add_argument("-a", "--assigned-to", help="Assigned to username", default="")

    # Complete Task
    complete_task = subparsers.add_parser("complete-task", help="Mark a task as completed")
    complete_task.add_argument("project_id", type=int, help="Project ID")
    complete_task.add_argument("task_id", type=int, help="Task ID")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    # Route commands
    try:
        if args.command == "add-user":
            cli.add_user(args.username, args.name)
        elif args.command == "list-users":
            cli.list_users()
        elif args.command == "add-project":
            cli.add_project(args.username, args.project_name, args.description)
        elif args.command == "list-projects":
            cli.list_projects(args.username)
        elif args.command == "add-task":
            cli.add_task(args.project_id, args.title, args.description, args.assigned_to)
        elif args.command == "complete-task":
            cli.complete_task(args.project_id, args.task_id)
        else:
            print_error("Unknown command!")
    except Exception as e:
        print_error(f"Error: {e}")

if __name__ == "__main__":
    main()