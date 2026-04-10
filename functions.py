FILEPATH = "todos.txt"


def get_todos(filepath=FILEPATH):
    """" Reads a text file and returns the list of todo items. """
    with open(filepath, 'r') as user_file:
        user_todos = user_file.readlines()
    return  user_todos


def edit_todos(todos_arg, filepath=FILEPATH):
    """" Adds/implements the changes to the todo list text file. """
    with open(filepath, 'w') as user_file:
        user_file.writelines(todos_arg)


print("I am outside the conditional")
if __name__ == "__main__":
    print("hello from functions")
