from api import *
from data import retrieve

tax1 = gTax.getTaxSystem()

input("Welcome to Tax Filing Dashboard! Press Enter to continue...")

while True:
    print("\n1. Add Taxpayer\n2. Update Taxpayer\n3. View Taxpayer\n4. Delete Taxpayer\n5. Filter Taxpayers\n6. Exit")
    choice = input("Enter your choice: ")

    # CREATE
    if choice == "1":
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        income = float(input("Enter annual income: "))
        deductions = float(input("Enter deductions: "))

        tax1.initialize(name, age)

        new_id = str(len(retrieve()) + 1)
        print(tax1.createTaxpayer(id=new_id, income=income, deductions=deductions))

    # UPDATE
    elif choice == "2":
        tId = input("Enter Taxpayer ID to update: ")
        income = float(input("Enter new income: "))
        deductions = float(input("Enter new deductions: "))

        print(tax1.updateTaxpayer(id=tId, income=income, deductions=deductions))

    # READ
    elif choice == "3":
        tId = input("Enter Taxpayer ID to view: ")
        print(tax1.readTaxpayer(tId))

    # DELETE
    elif choice == "4":
        tId = input("Enter Taxpayer ID to delete: ")
        print(tax1.deleteTaxpayer(tId))

    # FILTER
    elif choice == "5":
        print("\nFilter by: income / tax / age")
        field = input("Enter field: ")

        value = float(input("Enter value: "))
        operator = input("Enter operator (gt/ge/lt/le/eq/ne): ")

        print(tax1.filter(field, value, operator))

    # EXIT
    elif choice == "6":
        print("Exiting Tax Filing System. Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")