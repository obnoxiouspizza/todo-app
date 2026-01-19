"""
To-Do List Application (CLI)
- Stores tasks in a Python list
- Add / View / Delete tasks
- Input validation + error handling using try/except/else/finally
"""

from typing import List


def print_header() -> None:
    print("\n" + "=" * 40)
    print("      Welcome to the To-Do App")
    print("=" * 40)


def print_menu() -> None:
    print("\nMain Menu:")
    print("1) Add a task")
    print("2) View tasks")
    print("3) Delete a task")
    print("4) Quit")


def add_task(tasks: List[str]) -> None:
    """Prompt user to enter a task and add it to the list."""
    task = input("\nEnter a task to add: ").strip()

    # Validation
    if not task:
        print("⚠️  Task cannot be empty.")
        return

    tasks.append(task)
    print(f"✅ Added: {task}")


def view_tasks(tasks: List[str]) -> None:
    """Display current tasks, or alert if none exist."""
    if not tasks:
        print("\n⚠️  No tasks to view. Your list is empty.")
        return

    print("\nYour Tasks:")
    for idx, task in enumerate(tasks, start=1):
        print(f"{idx}. {task}")


def delete_task(tasks: List[str]) -> None:
    """
    Delete a task by its number (1-based index).
    Demonstrates try/except/else/finally, plus validation for empty list.
    """
    if not tasks:
        print("\n⚠️  No tasks to delete. Your list is empty.")
        return

    view_tasks(tasks)

    user_input = input("\nEnter the task number to delete: ").strip()

    try:
        # Convert input to int (can raise ValueError)
        task_num = int(user_input)

        # Convert task number to zero-based index
        index = task_num - 1

        # Validate index range (raise IndexError ourselves if needed)
        if index < 0 or index >= len(tasks):
            raise IndexError

    except ValueError:
        print("⚠️  Invalid input. Please enter a number (ex: 1, 2, 3).")

    except IndexError:
        print("⚠️  That task number does not exist. Try again.")

    else:
        removed = tasks.pop(index)
        print(f"🗑️  Deleted: {removed}")

    finally:
        # This always runs, whether there was an error or not
        print("Returning to the main menu...")


def get_menu_choice() -> int:
    """
    Get a valid menu choice from the user.
    Uses try/except/else/finally and alerts on invalid choice.
    """
    user_input = input("\nChoose an option (1-4): ").strip()

    try:
        choice = int(user_input)
        if choice not in (1, 2, 3, 4):
            raise ValueError

    except ValueError:
        print("⚠️  Invalid menu choice. Please enter 1, 2, 3, or 4.")
        return 0

    else:
        return choice

    finally:
        # This runs every time and keeps the UI consistent
        pass


def main() -> None:
    tasks: List[str] = []
    print_header()

    while True:
        print_menu()
        choice = get_menu_choice()

        if choice == 1:
            add_task(tasks)
        elif choice == 2:
            view_tasks(tasks)
        elif choice == 3:
            delete_task(tasks)
        elif choice == 4:
            print("\n👋 Goodbye! Thanks for using the To-Do App.\n")
            break
        else:
            # choice == 0 means invalid input; we already printed the warning
            continue


if __name__ == "__main__":
    main()
