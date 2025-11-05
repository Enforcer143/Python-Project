def get_number_input(prompt_message):
    while True:
        try:
            user_input = input(prompt_message)
            number = float(user_input)
            return number
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def add(num1, num2):

    return num1 + num2

def subtract(num1, num2):

    return num1 - num2

def multiply(num1, num2):

    return num1 * num2

def divide(num1, num2):

    if num2 == 0:
        print("Error: Division by zero is not allowed.")
        return None
    return num1 / num2

def exponent(num1, num2):
    return num1 ** num2

def display_menu():
    """Displays the calculator's operation menu to the user."""
    print("\n--- Four-Function Calculator Menu ---")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exponentiation (**)")
    print("6. Exit")
    print("-----------------------------------")

def get_operation_choice():
    while True:
        choice = input("Enter your choice (1-6): ")
        if choice in ('1', '2', '3', '4', '5', '6'):
            return choice
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

def perform_calculation(choice):
    if choice == '6':
        print("Exiting calculator. Goodbye!")
        return False

    num1 = get_number_input("Enter the first number: ")
    num2 = get_number_input("Enter the second number: ")
    result = None








