#This app simulates a basic calculator that can add, subtract, multiply, and divide with user input

#Defining the functions
def sum(x, y):
    result = x + y
    return result

def subtract(x, y):
    result = x - y
    return result

def mult(x, y):
    result = x * y
    return result

def divide(x, y):
    result = x / y
    return result

#Taking user input
while True:
    print("\nChoose an operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multipy")
    print("4. Divide")
    print("5. Close Calculator")

    choice = input("Enter selection (1/2/3/4/5): ")
    if choice == "5":
        break

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == "1":
        print(f"{num1} + {num2} = {sum(num1, num2)}.")
    elif choice == "2":
        print(f"{num1} - {num2} = {subtract(num1, num2)}.")
    elif choice == "3":
        print(f"{num1} * {num2} = {mult(num1, num2)}")
    elif choice == "4":
        print(f"{num1} / {num2} = {divide(num1, num2)}")
    else:
        print("Invalid Input")