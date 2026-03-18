# My First Todo App

todos = []

def show_todos():
    if not todos:
        print("\nNo todos yet! Add one.")
        return
    print("\nYour Todos:")
    for i, todo in enumerate(todos, 1):
        status = "x" if todo["done"] else " "
        print(f"  {i}. [{status}] {todo['task']}")

def add_todo():
    task = input("Enter a todo: ")
    todos.append({"task": task, "done": False})
    print(f"Added: {task}")

def complete_todo():
    show_todos()
    if not todos:
        return
    num = input("Which number to mark done? ")
    if num.isdigit() and 1 <= int(num) <= len(todos):
        todos[int(num) - 1]["done"] = True
        print("Marked as done!")
    else:
        print("Invalid number.")

def delete_todo():
    show_todos()
    if not todos:
        return
    num = input("Which number to delete? ")
    if num.isdigit() and 1 <= int(num) <= len(todos):
        removed = todos.pop(int(num) - 1)
        print(f"Deleted: {removed['task']}")
    else:
        print("Invalid number.")

def main():
    print("Welcome to My Todo App!")
    while True:
        print("\nOptions:")
        print("  1. View todos")
        print("  2. Add todo")
        print("  3. Complete todo")
        print("  4. Delete todo")
        print("  5. Quit")
        choice = input("\nPick an option (1-5): ")

        if choice == "1":
            show_todos()
        elif choice == "2":
            add_todo()
        elif choice == "3":
            complete_todo()
        elif choice == "4":
            delete_todo()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try 1-5.")

if __name__ == "__main__":
    main()
