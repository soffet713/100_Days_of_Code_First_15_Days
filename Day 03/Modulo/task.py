user_input = int(input("Enter a number: "))
oddEven = int(user_input%2)

if oddEven == 0:
    print(f"{user_input} is even.")
else:
    print(f"{user_input} is odd.")
