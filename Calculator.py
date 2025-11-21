# calculator ="Hi User. What do you want to do...?\n1.Addition\n2.Subtraction\n3.Multiplication\n4.Division\n5.Floor Division\n6.Modulus\n7.Power\nPlease Enter__"
# print(calculator)
calculator = (
    "1. Addition\n"
    "2. Subtraction\n"
    "3. Multiplication\n"
    "4. Division\n"
    "5. Modulus\n"
    "6. Floor Division\n"
    "7. Power\n"
    "Please Enter your choice (1-7): "
)

user_input1 = input(calculator)

user_input2 = int(input("Enter your 1st number please= "))
user_input3 = int(input("Enter your 2nd number please= "))


if user_input1== "1":
    print(f"Your Answer is : {user_input2 + user_input3}")
elif user_input1=="2":
    print(f"Your Answer is : {user_input2 - user_input3}")
elif user_input1=="3":
    print(f"Your Answer is : {user_input2 * user_input3}")
elif user_input1=="4":
    print(f"Your Answer is : {user_input2 / user_input3}")
elif user_input1=="5":
    print(f"Your Answer is : {user_input2 % user_input3}")
elif user_input1=="6":
    print(f"Your Answer is : {user_input2 // user_input3}")
elif user_input1=="7":
    print(f"Your Answer is : {user_input2 ** user_input3}")
else:
    print("Invalid Input. Please run the program again.")