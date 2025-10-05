print("Welcome to the simple calculator!")

while True:
    try:
        num1 = float(input("Enter the first number: "))
        operator = input("Enter an operator (+, -, *, /): ")
        num2 = float(input("Enter the second number: "))
    except ValueError:
        print("That's not a valid number. Please try again.")
        continue

    if operator == "+":
        result = num1 + num2
        print(f"The result is: {result}")
    elif operator == "-":
        result = num1 - num2
        print(f"The result is: {result}")
    elif operator == "*":
        result = num1 * num2
        print(f"The result is: {result}")
    elif operator == "/":
        if num2 == 0:
            print("You can't divide by zero!")
        else:
            result = num1 / num2
            print(f"The result is: {result}")
    else:
        print("That's not a valid operator.")

    another = input("Do another calculation? (yes/no): ")
    if another.lower() != 'yes':
        break