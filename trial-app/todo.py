import json
import os
import sys

TODO_FILE = os.environ.get("TODO_FILE", "todos.json")

def load_todos():
    if not os.path.exists(TODO_FILE):
        return []
    try:
        with open(TODO_FILE, "r") as f:
            return json.load(f)
    except Exception:
        return []

def save_todos(todos):
    with open(TODO_FILE, "w") as f:
        json.dump(todos, f, indent=2)

def cmd_add(args):
    if not args:
        print("Error: missing task description", file=sys.stderr)
        sys.exit(1)
    task = " ".join(args)
    todos = load_todos()
    todo_id = len(todos) + 1
    todos.append({"id": todo_id, "task": task, "done": False})
    save_todos(todos)
    print(f"Added todo {todo_id}: {task}")

def cmd_list(args):
    todos = load_todos()
    if not todos:
        print("No todos found.")
        return
    for t in todos:
        status = "x" if t["done"] else " "
        print(f"[{status}] {t['id']}: {t['task']}")

def cmd_done(args):
    if not args:
        print("Error: missing todo ID", file=sys.stderr)
        sys.exit(1)
    try:
        todo_id = int(args[0])
    except ValueError:
        print("Error: invalid todo ID", file=sys.stderr)
        sys.exit(1)
    
    todos = load_todos()
    found = False
    for t in todos:
        if t["id"] == todo_id:
            t["done"] = True
            found = True
            break
    if not found:
        print(f"Error: todo ID {todo_id} not found", file=sys.stderr)
        sys.exit(1)
    save_todos(todos)
    print(f"Marked todo {todo_id} as done.")

def main():
    if len(sys.argv) < 2:
        print("Usage: python todo.py [add|list|done] ...")
        sys.exit(1)
    
    command = sys.argv[1]
    args = sys.argv[2:]
    
    if command == "add":
        cmd_add(args)
    elif command == "list":
        cmd_list(args)
    elif command == "done":
        cmd_done(args)
    else:
        print(f"Unknown command: {command}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
