"""Command-line task manager using argparse and classes."""
import argparse
import json
import os

DATA_FILE = "tasks.json"


class Task:
    def __init__(self, title, completed=False):
        self.title = title
        self.completed = completed

    def complete(self):
        self.completed = True


class User:
    def __init__(self, name, tasks=None):
        self.name = name
        self.tasks = tasks or []

    def add_task(self, title):
        self.tasks.append(Task(title))

    def complete_task(self, title):
        """Complete the first unfinished task with this title."""
        for task in self.tasks:
            if task.title == title and not task.completed:
                task.complete()
                return True
        return False


def load_users(path=DATA_FILE):
    if not os.path.exists(path):
        return {}
    with open(path) as file:
        data = json.load(file)
    return {
        name: User(name, [Task(**task) for task in tasks])
        for name, tasks in data.items()
    }


def save_users(users, path=DATA_FILE):
    data = {name: [vars(task) for task in user.tasks] for name, user in users.items()}
    with open(path, "w") as file:
        json.dump(data, file, indent=2)


def build_parser():
    parser = argparse.ArgumentParser(description="Manage user tasks.")
    commands = parser.add_subparsers(dest="command", required=True)
    for command, text in (("add-task", "Add a task"), ("complete-task", "Complete a task")):
        sub = commands.add_parser(command, help=text)
        sub.add_argument("user")
        sub.add_argument("title")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    users = load_users()

    if args.command == "add-task":
        user = users.setdefault(args.user, User(args.user))
        user.add_task(args.title)
        print(f"Added task '{args.title}' for {args.user}.")
    else:
        user = users.get(args.user)
        if user is None or not user.complete_task(args.title):
            print(f"No open task '{args.title}' found for {args.user}.")
            return 1
        print(f"Completed task '{args.title}' for {args.user}.")

    save_users(users)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())