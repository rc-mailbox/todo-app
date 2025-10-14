
# New addition: Default arguments inside functions
    # Default argument should be listed after non-default inside function()

print("Hey there. Welcome to todos app!")

# from todo_files import get_todos, write_todos. Then functions.write_todos has to be stripped from functions

import todo_functions
import time

now = time.strftime("%b %d, %Y %H:%M:%S") # OCT 15,
print("It is", now)

while True:

    user_action = input("Type add, show, edit, completed or exit: ")
    user_action.strip()

    if user_action.startswith("add"):
        todo = user_action[4:] + "\n"

        todos = todo_files.get_todos()
        todos.append(todo.capitalize())

        todo_files.write_todos(file_path='../files1/todos.txt', arg=todos)

    elif user_action.startswith("show"):
        todos = todo_files.get_todos()

        for index, item in enumerate(todos):
            number = index + 1
            print(f"{number}. {item.strip("\n")}")

    elif user_action.startswith("edit"):
        edit = user_action[5:]
        try:
            edit2 = int(edit)
            edit_number = edit2 - 1
            todos = todo_files.get_todos()
            todos[edit_number] = input(f"Enter a new todo in place of \"{todos[edit_number].strip("\n")}\": ").capitalize() + "\n"
            todo_files.write_todos(file_path='../files1/todos.txt', arg=todos)
            print(f"Your new todo {todos[edit_number].strip("\n")} is successfully saved!")
        except ValueError:
            print("Retry entry with correct number after typing \"edit\"")
            break

    elif 'completed' in user_action:
        edit = user_action[10:]
        try:
            edit2 = int(edit)
            edit_number = edit2 - 1
            todos = todo_files.get_todos()
            todos_popped = todos.pop(edit_number)
            todo_files.write_todos(file_path='../files1/todos.txt', arg=todos)
            print(f"Your {todos_popped.strip("\n")} has been removed successfully!")
        except ValueError:
            print("Retry entry with correct number after typing \"completed\"")
            break

    elif 'exit' in user_action:
        break

print("Thank you for using todos, enjoy your day boi ;)")


