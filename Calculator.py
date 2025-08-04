# Storing the user's name to be used in welcome and closing message
user_name = input("What is your name? ")
print("Hello, " + user_name + "!")
print("Welcome to the best calculator program ever!")


# Ask for user input
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
operation = input("Enter an operation (+, -, *, / or add, subtract, multiply, divide): ")

# Perform the chosen operation
if operation == "+" or operation == "add":
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")
elif operation == "-" or operation == "subtract":
    result = num1 - num2
    print(f"{num1} - {num2} = {result}")
elif operation == "*" or operation == "multiply":
    result = num1 * num2
    print(f"{num1} * {num2} = {result}")
elif operation == "/" or operation == "divide":
    if num2 != 0:
        result = num1 / num2
        print(f"{num1} / {num2} = {result}")
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Invalid operation. Please enter one of: +, -, *, / or add, subtract, multiply, divide")

#Closing message
print("Thank you " + user_name + " for using the best Calculator program ever!\nHave a great day!")