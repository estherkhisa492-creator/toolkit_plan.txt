import random


# Tool 1: Number guessing game.
# The user guesses a random number between 1 and 10.
def number_guessing_game():
    secret_number = random.randint(1, 10)
    attempts = 0

    print("\n--- Number Guessing Game ---")
    print("I have chosen a number between 1 and 10.")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess == secret_number:
                print(f"Congratulations! You got it in {attempts} attempts.")
                break
            elif guess < secret_number:
                print("Too low! Try again.")
            else:
                print("Too high! Try again.")

        except ValueError:
            print("Please enter a valid whole number.")


# Tool 2: To-do list.
# The user can add, view and remove tasks.
def todo_list():
    tasks = []

    print("\n--- To-Do List ---")

    while True:
        print("\n1. Add a task")
        print("2. View tasks")
        print("3. Remove a task")
        print("4. Return to main menu")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            task = input("Enter your task: ")
            tasks.append(task)
            print(f"Task '{task}' added successfully!")

        elif choice == "2":
            if len(tasks) == 0:
                print("Your to-do list is empty.")
            else:
                print("\nYour tasks:")
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")

        elif choice == "3":
            if len(tasks) == 0:
                print("There are no tasks to remove.")
            else:
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")

                try:
                    task_number = int(input("Enter the task number to remove: "))

                    if 1 <= task_number <= len(tasks):
                        removed_task = tasks.pop(task_number - 1)
                        print(f"Removed task: {removed_task}")
                    else:
                        print("That task number does not exist.")

                except ValueError:
                    print("Please enter a valid task number.")

        elif choice == "4":
            print("Returning to the main menu.")
            break

        else:
            print("Invalid choice. Please choose between 1 and 4.")


# Tool 3: Simple calculator.
# The user chooses an operation and enters two numbers.
def simple_calculator():
    print("\n--- Simple Calculator ---")

    try:
        first_number = float(input("Enter the first number: "))
        second_number = float(input("Enter the second number: "))

        print("\nChoose an operation:")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")

        operation = input("Enter your choice (1-4): ")

        if operation == "1":
            result = first_number + second_number
            print(f"The answer is {result}")

        elif operation == "2":
            result = first_number - second_number
            print(f"The answer is {result}")

        elif operation == "3":
            result = first_number * second_number
            print(f"The answer is {result}")

        elif operation == "4":
            if second_number == 0:
                print("You cannot divide by zero.")
            else:
                result = first_number / second_number
                print(f"The answer is {result}")

        else:
            print("Invalid operation. Please choose between 1 and 4.")

    except ValueError:
        print("Please enter valid numbers.")


# Main program: displays the menu and runs the selected tool.
def main():
    print("Welcome to My Python Toolkit!")

    while True:
        print("\n================================")
        print("       MY PYTHON TOOLKIT")
        print("================================")
        print("1. Number Guessing Game")
        print("2. To-Do List")
        print("3. Simple Calculator")
        print("4. Quit")
        print("================================")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            number_guessing_game()

        elif choice == "2":
            todo_list()

        elif choice == "3":
            simple_calculator()

        elif choice == "4":
            print("Thank you for using My Python Toolkit. Goodbye!")
            break

        else:
            print(f"Sorry, '{choice}' is not a valid choice. Please try again.")


# Starts the program.
if __name__ == "__main__":
    main()
