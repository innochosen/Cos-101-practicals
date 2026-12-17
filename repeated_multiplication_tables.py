while True:
    number = int(input("Enter a number: "))

    print(f"Multiplication table of {number}")

    for i in range(1, 13):
        print(number, "x", i, "=", number * i)

    answer = input("Do you want to enter another table? Enter yes or no in lowercase: ")

    if answer == "yes":
        continue
    elif answer == "no":
        print("Program ended. Goodbye!")
        break
    else:
        print("Invalid input. Please enter yes or no in lowercase.")
        break
