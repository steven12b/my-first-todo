# My To-Do List
# This program shows you a list of things to do.

todos = [
    {"task": "Buy groceries", "done": False},
    {"task": "Walk the dog", "done": False},
    {"task": "Read a book", "done": False},
]

def print_todos(todos):
    if not todos:
        print("No todos.")
        return
    for i, item in enumerate(todos, 1):
        status = "x" if item["done"] else " "
        print(f"{i} - [{status}] {item['task']}")

def mark_done(todos):
    choice = input("Enter number to mark as done: ")
    if not choice.isdigit():
        print("Please enter a valid number.")
        return
    num = int(choice)
    if 1 <= num <= len(todos):
        todos[num - 1]["done"] = True
        print(f"Marked '{todos[num - 1]['task']}' as done!")
    else:
        print("Invalid number.")


if __name__ == "__main__":
    while True:
        print("\n--- To-Do List ---")
        print_todos(todos)
        print("\n(d) Mark done  (q) Quit")
        action = input("> ").strip().lower()
        if action == "q":
            break
        elif action == "d":
            mark_done(todos)
        else:
            print("Unknown option.")
