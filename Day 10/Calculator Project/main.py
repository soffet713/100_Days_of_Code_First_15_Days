from art import logo
print(logo)

def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

math_functions = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}

continue_program = True
f_number = float(input("Please enter the first number:\n"))
while continue_program:
    for symbol in math_functions:
        print(symbol)
    operator = input("Enter a mathematical operator from one of the options above.\n")
    s_number = float(input("Please enter a second number for calculation:\n"))
    result = math_functions[operator](f_number, s_number)
    print(f"The result of {f_number} {operator} {s_number} = {result}")
    keep_going = input("Would you like to continue using the previous result? y or n\n").lower()
    if keep_going == "y":
        f_number = result
    elif keep_going == "n":
        print(logo)
        f_number = float(input("Please enter the first number:\n"))
    else:
        continue_program = False
