# # calculator ="Hi User. What do you want to do...?\n1.Addition\n2.Subtraction\n3.Multiplication\n4.Division\n5.Floor Division\n6.Modulus\n7.Power\nPlease Enter__"
# # print(calculator)
# calculator = (
#     "1. Addition\n"
#     "2. Subtraction\n"
#     "3. Multiplication\n"
#     "4. Division\n"
#     "5. Modulus\n"
#     "6. Floor Division\n"
#     "7. Power\n"
#     "Please Enter your choice (1-7): "
# )

# user_input1 = input(calculator)

# user_input2 = int(input("Enter your 1st number please= "))
# user_input3 = int(input("Enter your 2nd number please= "))


# if user_input1== "1":
#     print(f"Your Answer is : {user_input2 + user_input3}")
# elif user_input1=="2":
#     print(f"Your Answer is : {user_input2 - user_input3}")
# elif user_input1=="3":
#     print(f"Your Answer is : {user_input2 * user_input3}")
# elif user_input1=="4":
#     print(f"Your Answer is : {user_input2 / user_input3}")
# elif user_input1=="5":
#     print(f"Your Answer is : {user_input2 % user_input3}")
# elif user_input1=="6":
#     print(f"Your Answer is : {user_input2 // user_input3}")
# elif user_input1=="7":
#     print(f"Your Answer is : {user_input2 ** user_input3}")
# else:
#     print("Invalid Input. Please run the program again.")
    
    




# calculator

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b

def get_number(prompt):
    while True:
        value = input(prompt)
        try:
            num = float(value)
            return num
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def print_result(a, op, b, result):
    if isinstance(result, str):  
        print(result)
        return

    def fmt(x):
        if isinstance(x, float) and x.is_integer():
            return str(int(x))
        return str(x)

    print(f"{fmt(a)} {op} {fmt(b)} = {fmt(result)}")

def procedural_menu():
    while True:
        print("\n--- Simple Calculator ---")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")
        choice = input("Choose (1-5): ").strip()

        if choice == "5":
            print("Goodbye!")
            break

        if choice not in {"1", "2", "3", "4"}:
            print("Invalid option. Try again.")
            continue

        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")

        if choice == "1":
            print_result(a, "+", b, add(a, b))
        elif choice == "2":
            print_result(a, "-", b, subtract(a, b))
        elif choice == "3":
            print_result(a, "*", b, multiply(a, b))
        elif choice == "4":
            print_result(a, "/", b, divide(a, b))

class Calculator:
    def add(self, a, b):
        return add(a, b)

    def subtract(self, a, b):
        return subtract(a, b)

    def multiply(self, a, b):
        return multiply(a, b)

    def divide(self, a, b):
        if b == 0:
            return "Error: Division by zero is not allowed."
        return divide(a, b)

    def menu(self):
        print("\n=== Calculator ===")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")

    def run(self):
        while True:
            self.menu()
            choice = input("Choose (1-5): ").strip()

            if choice == "5":
                print("Goodbye!")
                break

            if choice not in {"1", "2", "3", "4"}:
                print("Invalid option. Try again.")
                continue

            a = get_number("Enter first number: ")
            b = get_number("Enter second number: ")

            if choice == "1":
                print_result(a, "+", b, self.add(a, b))
            elif choice == "2":
                print_result(a, "-", b, self.subtract(a, b))
            elif choice == "3":
                print_result(a, "*", b, self.multiply(a, b))
            elif choice == "4":
                print_result(a, "/", b, self.divide(a, b))

if __name__ == "__main__":

    calc = Calculator()
    calc.run()
