
expenses = []

print("WELCOME TO STUDENT EXPENSE TRACKER")

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter expense name: ")
        amount = float(input("Enter amount: "))
        expenses.append((name, amount))
        print("Expense added successfully!")

    elif choice == "2":
        for name, amount in expenses:
            print(name, ":", amount)

    elif choice == "3":
        total = sum(amount for name, amount in expenses)
        print("Total Expenses:", total)

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
