
from datetime import date

expenses = []
attendance = []
students = []
bills = []

# ---------------- EXPENSE MANAGEMENT ----------------

def expense_menu():
    while True:
        print("\n--- EXPENSE MANAGEMENT ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            description = input("Enter description: ")
            category = input("Enter category: ")
            amount = float(input("Enter amount: "))

            expenses.append({
                "description": description,
                "category": category,
                "amount": amount
            })

            print("Expense added successfully!")

        elif choice == "2":
            if len(expenses) == 0:
                print("No expenses found.")
            else:
                total = 0
                for e in expenses:
                    print(e["description"], e["category"], e["amount"])
                    total += e["amount"]

                print("Total Expenses:", total)

        elif choice == "3":
            break

        else:
            print("Invalid choice!")


# ---------------- ATTENDANCE MANAGEMENT ----------------

def attendance_menu():
    while True:
        print("\n--- ATTENDANCE MANAGEMENT ---")
        print("1. Mark Attendance")
        print("2. View Attendance")
        print("3. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter name: ")
            person_id = input("Enter ID: ")
            total_days = int(input("Total working days: "))
            present = int(input("Days present: "))

            if total_days <= 0 or present < 0 or present > total_days:
                print("Invalid attendance details!")
                continue

            percentage = (present / total_days) * 100

            if percentage >= 75:
                status = "Eligible"
            elif percentage >= 60:
                status = "Warning"
            else:
                status = "Shortage"

            attendance.append({
                "name": name,
                "id": person_id,
                "percentage": percentage,
                "status": status
            })

            print("Attendance recorded!")

        elif choice == "2":
            if len(attendance) == 0:
                print("No attendance records.")
            else:
                for a in attendance:
                    print(a["name"], a["id"],
                          a["percentage"], a["status"])

        elif choice == "3":
            break

        else:
            print("Invalid choice!")


# ---------------- GRADING SYSTEM ----------------

def grading_menu():
    while True:
        print("\n--- GRADING SYSTEM ---")
        print("1. Add Student Marks")
        print("2. View Report Cards")
        print("3. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter student name: ")
            marks = []

            for i in range(5):
                mark = float(input("Enter marks: "))
                marks.append(mark)

            total = sum(marks)
            percentage = total / 5

            if percentage >= 90:
                grade = "A+"
            elif percentage >= 80:
                grade = "A"
            elif percentage >= 70:
                grade = "B"
            elif percentage >= 60:
                grade = "C"
            elif percentage >= 50:
                grade = "D"
            elif percentage >= 35:
                grade = "E"
            else:
                grade = "F"

            if min(marks) < 35:
                result = "FAIL"
            else:
                result = "PASS"

            students.append({
                "name": name,
                "marks": marks,
                "total": total,
                "percentage": percentage,
                "grade": grade,
                "result": result
            })

            print("\n--- REPORT CARD ---")
            print("Name:", name)
            print("Marks:", marks)
            print("Total:", total)
            print("Percentage:", percentage)
            print("Grade:", grade)
            print("Result:", result)

        elif choice == "2":
            if len(students) == 0:
                print("No student records.")
            else:
                for s in students:
                    print("\nName:", s["name"])
                    print("Marks:", s["marks"])
                    print("Total:", s["total"])
                    print("Percentage:", s["percentage"])
                    print("Grade:", s["grade"])
                    print("Result:", s["result"])

        elif choice == "3":
            break

        else:
            print("Invalid choice!")


# ---------------- BILLING SYSTEM ----------------

def billing_menu():
    while True:
        print("\n--- BILLING SYSTEM ---")
        print("1. Create Bill")
        print("2. View Bills")
        print("3. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            customer = input("Enter customer name: ")
            items = []
            subtotal = 0

            while True:
                item = input("Enter item name (done to finish): ")

                if item.lower() == "done":
                    break

                price = float(input("Enter price: "))
                quantity = int(input("Enter quantity: "))

                item_total = price * quantity
                subtotal += item_total

                items.append({
                    "name": item,
                    "price": price,
                    "quantity": quantity,
                    "total": item_total
                })

            if len(items) == 0:
                print("No items added.")
                continue

            if subtotal >= 10000:
                discount = subtotal * 0.15
            elif subtotal >= 5000:
                discount = subtotal * 0.10
            elif subtotal >= 1000:
                discount = subtotal * 0.05
            else:
                discount = 0

            taxable_amount = subtotal - discount
            tax = taxable_amount * 0.18
            grand_total = taxable_amount + tax

            bill = {
                "customer": customer,
                "date": str(date.today()),
                "items": items,
                "subtotal": subtotal,
                "discount": discount,
                "tax": tax,
                "grand_total": grand_total
            }

            bills.append(bill)

            print("\n--- CUSTOMER BILL ---")
            print("Customer:", customer)
            print("Date:", date.today())

            for i in items:
                print(i["name"], i["price"],
                      i["quantity"], i["total"])

            print("Subtotal:", subtotal)
            print("Discount:", discount)
            print("Tax (18%):", tax)
            print("Grand Total:", round(grand_total, 2))

        elif choice == "2":
            if len(bills) == 0:
                print("No bills available.")
            else:
                for b in bills:
                    print("\nCustomer:", b["customer"])
                    print("Date:", b["date"])
                    print("Subtotal:", b["subtotal"])
                    print("Discount:", b["discount"])
                    print("Tax:", b["tax"])
                    print("Grand Total:", b["grand_total"])

        elif choice == "3":
            break

        else:
            print("Invalid choice!")


# ---------------- REPORTS ----------------

def reports_menu():
    print("\n--- REPORTS ---")
    print("Total Expenses:", sum(e["amount"] for e in expenses))
    print("Total Attendance Records:", len(attendance))
    print("Total Students:", len(students))
    print("Total Bills:", len(bills))


# ---------------- MAIN MENU ----------------

while True:
    print("\n================================")
    print(" EXPENSE AND MANAGEMENT SYSTEM")
    print("================================")
    print("1. Expense Management")
    print("2. Attendance Management")
    print("3. Grading System")
    print("4. Billing System")
    print("5. View Reports")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        expense_menu()

    elif choice == "2":
        attendance_menu()

    elif choice == "3":
        grading_menu()

    elif choice == "4":
        billing_menu()

    elif choice == "5":
        reports_menu()

    elif choice == "6":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice! Try again.")
