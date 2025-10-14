FILEPATH = "../files1/todos.txt"

def get_todos(file_path=FILEPATH):
    """ Read a text file and return the list of
    todo items
    """
    with open(file_path, 'r') as file_local:
        todos_local = file_local.readlines()
    return todos_local

def write_todos(arg, file_path='../files1/todos.txt'):
    """ Writes todos items to the
    text file
    """
    with open(file_path, 'w') as file_local:
        file_local.writelines(arg)


if __name__ == "__main__":
    print("This is a helper file only. And you have run this file directly.")