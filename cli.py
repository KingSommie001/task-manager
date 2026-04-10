from functions import get_todos, edit_todos
import time

now = time.strftime("%a, %d %b, %Y - %H:%M:%S")
print("Today is", now)

while True:
    user_action = input("Type add, show, edit, complete or exit: ").strip()

    if user_action.startswith('add'):
        try:
            todo = user_action[4:] + '\n'
            todos = get_todos()
            todos.append(todo)
            edit_todos(todos)

        except FileNotFoundError:
            edit_todos(todo)

    elif user_action.startswith('show'):
        try:
            todos = get_todos()

            # for index, item in enumerate(todos):
            #     print(f"{index+ 1}- {item.strip('\n')}")

            new_todos = [item.strip("\n") for item in todos]
            for i, j in enumerate(new_todos):
                print(i+1,'.', j)

        except FileNotFoundError:
            print("You do not have a todo list yet; Create one with 'add'.")

    elif user_action.startswith('edit'):
        try:
            number = int(user_action[5:])
            new_todo = input("Enter new todo: ")

            todos = get_todos()
            todos[number-1] = new_todo + '\n'
            edit_todos(todos)

        except ValueError:
            print("Please enter the number of the todo to edit.")
            continue

        except IndexError:
            print("Enter a valid todo number to edit.")

    elif user_action.startswith('complete'):
        try:
            number = int(user_action[9:])
            number = int(number)-1

            todos = get_todos()

            todo_to_remove = todos[number]
            todos.pop(number)
            edit_todos("todos.txt", todos)

            feedback = f"Todo - '{todo_to_remove.strip('\n')}' was removed from the list."
            print(feedback)

        except IndexError:
            print("Enter a valid todo number to be completed.")
            continue

        except ValueError:
            print("Please enter the number of the completed todo.")

    elif user_action.startswith('exit'):
        break

    else:
        print("This command is not valid!")

print("Thank you!")
