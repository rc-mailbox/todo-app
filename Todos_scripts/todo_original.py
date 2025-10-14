
"""
contents = ["Cutest pet is a cat and her name is Chutkey", "Chutkey is slender and her color is orange", "Chutkey's friend is cotton"]

files_names = ["pet_name.txt", "pet_description.txt", "pet_friend.txt"]

for content, files_name in zip(contents, files_names):
    file = open(f"../files1/{files_name}", "w")
    file.write(content)
    print("Your new files1 have been created successfully!")

pets = ["Toku", "Chutkey", "Fury"]

folders = ["bird.txt", "cat.txt", "dog.txt"]

for pet, folder in zip(pets, folders):
    p = open(f"../files1/{folder}", "w")
    p.write(pet)


fav_cities = ["Manipal",
              "Dallas",
              "Bangalore"]

year_files = ["2017.txt", "2019.txt", "2020.txt"]

for fav_city, year_file in zip(fav_cities, year_files):
    f = open(f"../files1/{year_file}", "w")
    f.write(fav_city)

print("Your files1 have been successfully written")








while True:

    prompt = input("Add a new member? (Yes/No/Show): ")
    prompt = prompt.strip()

    match prompt:
        case 'Yes' | 'yes':
            user_prompt = input("Enter new member name: ") + "\n"

            file = open("C:/Users/RC/Downloads/members.txt", "a")
            file.write(user_prompt.title())
            file.close()
            print("You have successfully added a new member to the list!")
        case 'Show' | 'show':
            print("Below are your added names: ")
            file = open("C:/Users/RC/Downloads/members.txt", "r")
            display_names = file.readlines()
            for index, i in enumerate(display_names):
                print(f"{index + 1}. {i}")
        case 'No' | 'no':
            break
print("Thank you for your time!")


filenames = ['doc.txt', 'report.txt', 'presentation.txt']
for filename in filenames:

    files1 = open(f"../files1/{filename}", "w")
    files1.write("Hello")
    files1.close()
print("Operation successful")





file_names = ['a.txt', 'b.txt', 'c.txt']


for file in file_names:
    files1 = open(f"C:/Users/RC/Downloads/{file}", "r")
    f = files1.read()
    print(f)
    print("Your operation ran successfully! Thank you.")








while True:

    user_prompt = input("Type add, show, edit, completed, exit: ")
    user_prompt = user_prompt.strip()

    match user_prompt:
        case 'add':

            # file = open("../files1/todos.txt", "r")
            # todos = file.readlines()
            # file.close()

            with open("../files1/todos.txt", "r") as file:
                todos = file.readlines()

            todo = input("Enter a todo: ").capitalize() + "\n"
            todos.append(todo)

            # file = open("../files1/todos.txt", "w")
            # file.writelines(todos)
            # file.close()

            with open("../files1/todos.txt", "w") as file:
                file.writelines(todos)
            print("Your todo has been successfully added!")

        case 'show':

            with open("../files1/todos.txt", "r") as file:
                todos = file.readlines()

            new_todos = []
            for item in todos:
                new_item = item.strip('\n')
                new_todos.append(new_item)

            # OR
            # new_todos = [item.strip('\n') for item in todos]

            print("Below are your todos: ")
            for index, i in enumerate(new_todos):
                print(f"{index + 1}. {i}")

        case 'edit':

            with open ("../files1/todos.txt", "r") as file:
                todos = file.readlines()

            new_todos = []
            for item in todos:
                new_item = item.strip('\n')
                new_todos.append(new_item)

            print("Below are your todos to edit: ")
            for index, i in enumerate(new_todos):
                print(f"{index + 1}. {i}")

            edit_todo = int(input("Select the todo to edit, ex 1, 2, etc: "))
            todos[edit_todo - 1] = input("Enter a new todo: ").capitalize() + "\n"
            print("Your new todo has been successfully added!")

            # file = open("../files1/todos.txt", "w")
            # file.writelines(todos)
            # file.close()

            with open("../files1/todos.txt", "w") as file:
                file.writelines(todos)

        case 'completed':
            with open("../files1/todos.txt", "r") as file:
                todos = file.readlines()

            edit_todo = int(input("Select the todo to edit, ex 1, 2, etc: "))
            todo_to_remove = todos[edit_todo - 1].strip("\n")
            todos.pop(edit_todo - 1)

            with open("../files1/todos.txt", "w") as file:
                file.writelines(todos)
            message_completed = f"Your completed todo is {todo_to_remove}"
            print(message_completed)

        case 'exit':
            break

print("Thank you for using todos!")

"""


def get_todos():
    with open("../files1/todos.txt", "r") as file:
        todos = file.readlines()
    return todos

def write_todos():
    with open("../files1/todos.txt", "w") as file:
        file.writelines(todos)
    return todos


while True:
    user_action = input("Type add, show, edit, completed or exit: ")
    user_action = user_action.strip()

    # changed from if 'add' in user_action to .startswith() method
    if user_action.startswith('add'):
        todo = user_action[4:].capitalize() + "\n"

        todos = get_todos() # Call the file read function

        todos.append(todo)

        todos = write_todos() # Call the file write function


    elif user_action.startswith('show'):

        todos = get_todos()

        print("Below are your todos:")
        for index, i in enumerate(todos):
            print(f"{index + 1}. {i}")


    elif user_action.startswith('edit'):
        try: # Added try except block to handle type entry after 'edit' by user
            number = int(user_action[5:])
            print(number)

            number = number - 1

            todos = get_todos()
            # todo_number = int(input("Enter todo number to edit. Ex: 1, 2, etc: "))

            new_todo = input("Enter new todo: ")
            todos[number] = new_todo.capitalize() + "\n"

            todos = write_todos()

        except ValueError:
            print("Your entry is not valid, please retry again.")
            continue

    elif user_action.startswith('completed'):
        try:
            number = int(user_action[10:])

            todos = get_todos()
            # todo_number = int(input("Enter todo number that's completed. Ex: 1, 2, etc: "))

            index = number - 1
            todo_to_remove = todos[index].strip('\n')

            popped_todo = todos.pop(index)
            popped2_todo = popped_todo.strip("\n")

            todos = write_todos()

            print(f"Your todo {popped2_todo} has been completed and removed from list successfully!")
        except IndexError:
            print("There is no item in that number, try again")
            continue

    elif user_action.startswith('exit'):
        break

print("Thank you for using todos!")



































