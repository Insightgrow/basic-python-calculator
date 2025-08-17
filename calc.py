def add(x, y):
    """This function adds two numbers"""
    return x + y

def subtract(x, y):
    """This function subtracts two numbers"""
    return x - y

def multiply(x, y):
    """This function multiplies two numbers"""
    return x * y

def divide(x, y):
    """
    This function divides two numbers.
    It includes error handling for division by zero.
    """
    if y == 0:
        return "Error! Division by zero."
    return x / y

def power(x, y):
    """This function calculates x to the power of y (Bonus)"""
    return x ** y

def calculator():
    """The main function to run the calculator program."""
    print("Welcome to the Basic Calculator!")

    while True:
        print("\nPlease select an operation:")
        print("1. Add (+)")
        print("2. Subtract (-)")
        print("3. Multiply (*)")
        print("4. Divide (/)")
        print("5. Power (^)")
        print("6. Exit")

        choice = input("Enter choice (1/2/3/4/5/6): ")
        if choice == '6':
            print("Exiting the calculator. Goodbye!")
            break
        if choice in ('1', '2', '3', '4', '5'):
            try:
                num1 = float(input("Enter the first number: "))
                num2 = float(input("Enter the second number: "))
            except ValueError:
                print("Invalid input. Please enter numbers only.")
                continue
            if choice == '1':
                result = add(num1, num2)
                print(f"Result: {num1} + {num2} = {result}")
            elif choice == '2':
                result = subtract(num1, num2)
                print(f"Result: {num1} - {num2} = {result}")
            elif choice == '3':
                result = multiply(num1, num2)
                print(f"Result: {num1} * {num2} = {result}")
            elif choice == '4':
                result = divide(num1, num2)
                print(f"Result: {num1} / {num2} = {result}")
            elif choice == '5':
                result = power(num1, num2)
                print(f"Result: {num1} ^ {num2} = {result}")
        else:
            print("Invalid choice. Please select a valid option (1-6).")
if __name__ == "__main__":
    calculator()
