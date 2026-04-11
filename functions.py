FILEPATH = "todos.txt"


def get_todos(filepath=FILEPATH):
    """" Reads a text file and returns the list of to-do items. """
    with open(filepath, 'r') as user_file:
        user_todos = user_file.readlines()
    return  user_todos


def edit_todos(todos_arg, filepath=FILEPATH):
    """" Adds/implements the changes to the to-do list text file. """
    with open(filepath, 'w') as user_file:
        user_file.writelines(todos_arg)


print("I am outside the conditional")
if __name__ == "__main__":
    #this checks to see the nme of the file calling the function.
    print("hello from functions")

# The above code is used to prevent the code in the loop from
# showing up in the cli.py or whatever module that cals functions.py
