# My To-Do List
# This program shows you a list of things to do.

todos = [
    "Buy groceries",
    "Walk the dog",
    "Read a book",
]

done = []

def print_todos(todos):
    if not todos:
        print("No todos.")
        return
    for i, item in enumerate(todos, 1):
        status = "x" if item in done else " "
        print(f"{i} - [{status}] {item}")

def mark_done(todos):
    choice = input("Enter number to mark as done: ")
    if not choice.isdigit():
        print("Please enter a valid number.")
        return
    num = int(choice)
    if 1 <= num <= len(todos):
        done.append(todos[num - 1])
        print(f"Marked '{todos[num - 1]}' as done!")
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
