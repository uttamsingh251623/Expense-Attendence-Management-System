"""
Integrated Expense, Attendance, Grading and Billing Manager
Python 3.8+ | Standard library only | Console-based application
"""

from datetime import date

# ----------------------------- CONSTANTS -----------------------------

EXPENSE_CATEGORIES = ("Food", "Travel", "Utilities", "Stationery", "Other")
DEFAULT_SUBJECTS = ("Maths", "Science", "English", "History", "Computer")
TAX_RATE = 0.18
PASS_MARK = 35
ATTENDANCE_ELIGIBLE = 75
ATTENDANCE_WARNING = 604


# -------------------------- INPUT VALIDATION --------------------------

def get_int(prompt, min_val=None, max_val=None):
    """Read an integer and repeat until it is within the requested range."""
    while True:
        try:
            value = int(input(prompt).strip())
            if min_val is not None and value < min_val:
                raise ValueError
            if max_val is not None and value > max_val:
                raise ValueError
            return value
        except ValueError:
            if min_val is not None and max_val is not None:
                print(f"Enter a whole number between {min_val} and {max_val}.")
            elif min_val is not None:
                print(f"Enter a whole number of at least {min_val}.")
            else:
                print("Invalid input. Please enter a whole number.")


def get_float(prompt, min_val=None, max_val=None):
    """Read a number and repeat until it is within the requested range."""
    while True:
        try:
            value = float(input(prompt).strip())
            if min_val is not None and value < min_val:
                raise ValueError
            if max_val is not None and value > max_val:
                raise ValueError
            return value
        except ValueError:
            if min_val is not None and max_val is not None:
                print(f"Value must be between {min_val} and {max_val}.")
            elif min_val is not None:
                print(f"Value must be greater than or equal to {min_val}.")
            else:
                print("Invalid input. Please enter a number.")


def get_name(prompt):
    """Accept a name containing 2-40 alphabetic characters and spaces."""
    while True:
        value = input(prompt).strip()
        if 2 <= len(value) <= 40 and all(ch.isalpha() or ch.isspace() for ch in value):
            if any(ch.isalpha() for ch in value):
                return " ".join(value.split())
        print("Name must contain 2-40 letters.")


def get_nonempty(prompt):
    """Read a non-empty text value."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def get_choice(prompt, options):
    """Accept only a value from the supplied options."""
    while True:
        value = input(prompt).strip()
        for option in options:
            if value.lower() == option.lower():
                return option
        print("Choose a category from the list: " + ", ".join(options) + ".")


# -------------------------- EXPENSE MODULE ----------------------------

def add_expense(expenses):
    """Add an expense after validating its description, category and amount."""
    print("\n--- ADD EXPENSE ---")
    description = get_nonempty("Description: ")
    print("Categories:", ", ".join(EXPENSE_CATEGORIES))
    category = get_choice("Category: ", EXPENSE_CATEGORIES)
    amount = get_float("Amount: ", 0.000001)
    expense = {"description": description, "category": category, "amount": round(amount, 2)}
    expenses.append(expense)
    print("Expense added successfully!")


def expense_summary(expenses):
    """Display all expenses, category subtotals and highest/lowest expenses."""
    print("\n--- EXPENSE SUMMARY ---")
    if not expenses:
        print("No records available.")
        return
    print(f"{'Description':<22}{'Category':<15}{'Amount':>12}")
    print("-" * 49)
    category_totals = {category: 0.0 for category in EXPENSE_CATEGORIES}
    for item in expenses:
        print(f"{item['description']:<22.22}{item['category']:<15}{item['amount']:>12.2f}")
        category_totals[item["category"]] += item["amount"]
    print("-" * 49)
    print(f"{'CATEGORY':<22}{'TOTAL':>15}")
    for category, total in category_totals.items():
        if total:
            print(f"{category:<22}{total:>15.2f}")
    grand_total = sum(item["amount"] for item in expenses)
    highest = max(expenses, key=lambda item: item["amount"])
    lowest = min(expenses, key=lambda item: item["amount"])
    print("-" * 49)
    print(f"{'GRAND TOTAL':<22}{grand_total:>15.2f}")
    print(f"Highest expense: {highest['category']} - {highest['amount']:.2f}")
    print(f"Lowest expense : {lowest['category']} - {lowest['amount']:.2f}")


def expense_menu(expenses):
    """Control the expense module menu."""
    while True:
        print("\n--- EXPENSE MANAGEMENT ---")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Expense Summary")
        print("4. Back")
        choice = get_int("Enter your choice (1-4): ", 1, 4)
        if choice == 1:
            add_expense(expenses)
        elif choice == 2:
            if not expenses:
                print("No records available.")
            else:
                print(f"{'Description':<22}{'Category':<15}{'Amount':>12}")
                print("-" * 49)
                for item in expenses:
                    print(f"{item['description']:<22.22}{item['category']:<15}{item['amount']:>12.2f}")
        elif choice == 3:
            expense_summary(expenses)
        else:
            return


# ------------------------- ATTENDANCE MODULE -------------------------

def attendance_percentage(days_present, total_days):
    """Calculate attendance percentage."""
    return (days_present / total_days) * 100


def attendance_status(percentage):
    """Return the status defined by the requirements."""
    if percentage >= ATTENDANCE_ELIGIBLE:
        return "Eligible"
    if percentage >= ATTENDANCE_WARNING:
        return "Warning"
    return "Shortage"


def mark_attendance(attendance):
    """Collect attendance details for multiple people."""
    print("\n--- MARK ATTENDANCE ---")
    total_days = get_int("Total working days: ", 1)
    while True:
        count = get_int("Number of people to enter: ", 1)
        for _ in range(count):
            print("\nPerson", len(attendance) + 1)
            name = get_name("Name: ")
            person_id = get_nonempty("ID: ")
            present = get_int("Days present: ", 0, total_days)
            percentage = attendance_percentage(present, total_days)
            attendance.append({
                "name": name,
                "id": person_id,
                "total_days": total_days,
                "present": present,
                "percentage": percentage,
                "status": attendance_status(percentage)
            })
        break
    print("Attendance recorded successfully!")


def attendance_summary(attendance):
    """Display attendance records and summary statistics."""
    print("\n--- ATTENDANCE SUMMARY ---")
    if not attendance:
        print("No records available.")
        return
    print(f"{'Name':<18}{'ID':<12}{'Total':>7}{'Present':>9}{'Attend %':>11}  {'Status'}")
    print("-" * 76)
    for person in attendance:
        print(f"{person['name']:<18.18}{person['id']:<12.12}{person['total_days']:>7}"
              f"{person['present']:>9}{person['percentage']:>11.2f}  {person['status']}")
    percentages = [person["percentage"] for person in attendance]
    highest = max(attendance, key=lambda person: person["percentage"])
    lowest = min(attendance, key=lambda person: person["percentage"])
    counts = {status: sum(1 for p in attendance if p["status"] == status)
              for status in ("Eligible", "Warning", "Shortage")}
    print("-" * 76)
    print(f"Total people       : {len(attendance)}")
    print(f"Average attendance : {sum(percentages) / len(percentages):.2f}%")
    print(f"Highest            : {highest['name']} ({highest['percentage']:.2f}%)")
    print(f"Lowest             : {lowest['name']} ({lowest['percentage']:.2f}%)")
    print("Eligible | Warning | Shortage:",
          counts["Eligible"], "|", counts["Warning"], "|", counts["Shortage"])


def attendance_menu(attendance):
    """Control the attendance module menu."""
    while True:
        print("\n--- ATTENDANCE MANAGEMENT ---")
        print("1. Mark Attendance")
        print("2. View Attendance Summary")
        print("3. Back")
        choice = get_int("Enter your choice (1-3): ", 1, 3)
        if choice == 1:
            mark_attendance(attendance)
        elif choice == 2:
            attendance_summary(attendance)
        else:
            return


# --------------------------- GRADING MODULE ---------------------------

def calculate_grade(percentage):
    """Map a percentage to the specified grade and remark."""
    if percentage >= 90:
        return "A+", "Outstanding"
    if percentage >= 80:
        return "A", "Excellent"
    if percentage >= 70:
        return "B", "Very Good"
    if percentage >= 60:
        return "C", "Good"
    if percentage >= 50:
        return "D", "Satisfactory"
    if percentage >= 35:
        return "E", "Pass"
    return "F", "Fail"


def generate_report_card(student):
    """Print a formatted report card for one student."""
    print("\n========== REPORT CARD ==========")
    print("Student:", student["name"])
    print("-" * 34)
    for subject, mark in zip(student["subjects"], student["marks"]):
        print(f"{subject:<18}{mark:>8.2f}")
    print("-" * 34)
    print(f"{'Total':<18}{student['total']:>8.2f} / {len(student['marks']) * 100}")
    print(f"{'Average':<18}{student['average']:>8.2f}")
    print(f"{'Percentage':<18}{student['percentage']:>7.2f}%")
    print(f"{'Grade':<18}{student['grade']:>8}")
    print(f"{'Result':<18}{student['result']:>8}")
    print("=" * 34)


def add_student(students):
    """Collect marks and calculate the student's result."""
    print("\n--- ENTER STUDENT MARKS ---")
    name = get_name("Student name: ")
    subject_count = get_int("Number of subjects (default 5; enter 1-20): ", 1, 20)
    subjects = []
    marks = []
    for index in range(subject_count):
        default_name = DEFAULT_SUBJECTS[index] if index < len(DEFAULT_SUBJECTS) else f"Subject {index + 1}"
        subject = input(f"Subject {index + 1} name [{default_name}]: ").strip() or default_name
        mark = get_float(f"Marks in {subject} (0-100): ", 0, 100)
        subjects.append(subject)
        marks.append(mark)
    total = sum(marks)
    average = total / subject_count
    percentage = (total / (subject_count * 100)) * 100
    grade, _remark = calculate_grade(percentage)
    result = "FAIL" if any(mark < PASS_MARK for mark in marks) else "PASS"
    student = {
        "name": name, "subjects": subjects, "marks": marks,
        "total": total, "average": average, "percentage": percentage,
        "grade": grade, "result": result
    }
    students.append(student)
    generate_report_card(student)


def class_summary(students):
    """Display class average, topper, pass count and fail count."""
    print("\n--- CLASS SUMMARY ---")
    if not students:
        print("No records available.")
        return
    class_average = sum(student["percentage"] for student in students) / len(students)
    topper = max(students, key=lambda student: student["percentage"])
    pass_count = sum(1 for student in students if student["result"] == "PASS")
    fail_count = len(students) - pass_count
    print(f"Total students : {len(students)}")
    print(f"Class average  : {class_average:.2f}%")
    print(f"Topper         : {topper['name']} ({topper['percentage']:.2f}%)")
    print(f"Pass count     : {pass_count}")
    print(f"Fail count     : {fail_count}")


def grading_menu(students):
    """Control the grading module menu."""
    while True:
        print("\n--- GRADING SYSTEM ---")
        print("1. Add Student Marks")
        print("2. View Report Cards")
        print("3. Class Summary")
        print("4. Back")
        choice = get_int("Enter your choice (1-4): ", 1, 4)
        if choice == 1:
            add_student(students)
        elif choice == 2:
            if not students:
                print("No records available.")
            else:
                for student in students:
                    generate_report_card(student)
        elif choice == 3:
            class_summary(students)
        else:
            return


# ---------------------------- BILLING MODULE --------------------------

def calculate_discount(subtotal):
    """Return the discount rate for the configured subtotal slabs."""
    if subtotal >= 10000:
        return 0.15
    if subtotal >= 5000:
        return 0.10
    if subtotal >= 1000:
        return 0.05
    return 0.0


def calculate_tax(taxable_amount):
    """Calculate tax on the amount after discount."""
    return taxable_amount * TAX_RATE


def generate_invoice(bills):
    """Create an invoice with multiple items, discount and tax."""
    print("\n--- CREATE CUSTOMER BILL ---")
    customer = get_name("Customer name: ")
    bill_number = f"B-{len(bills) + 1:04d}"
    items = []
    while True:
        item_name = input("Item name (type 'done' to finish): ").strip()
        if item_name.lower() == "done":
            break
        if not item_name:
            print("Item name cannot be empty.")
            continue
        price = get_float("Unit price: ", 0.000001)
        quantity = get_int("Quantity: ", 1)
        items.append({
            "name": item_name,
            "price": round(price, 2),
            "quantity": quantity,
            "line_total": round(price * quantity, 2)
        })
    if not items:
        print("No items added.")
        return
    subtotal = sum(item["line_total"] for item in items)
    discount_rate = calculate_discount(subtotal)
    discount_amount = subtotal * discount_rate
    taxable_amount = subtotal - discount_amount
    tax_amount = calculate_tax(taxable_amount)
    grand_total = round(taxable_amount + tax_amount, 2)
    bill = {
        "bill_number": bill_number, "date": date.today().isoformat(),
        "customer": customer, "items": items, "subtotal": subtotal,
        "discount_rate": discount_rate, "discount_amount": discount_amount,
        "taxable_amount": taxable_amount, "tax_amount": tax_amount,
        "grand_total": grand_total
    }
    bills.append(bill)
    print_invoice(bill)


def print_invoice(bill):
    """Print one invoice in aligned columns."""
    print("\n================ INVOICE ================")
    print(f"Bill No : {bill['bill_number']}     Date: {bill['date']}")
    print("Customer:", bill["customer"])
    print("-" * 52)
    print(f"{'Item':<20}{'Price':>10}{'Qty':>6}{'Total':>14}")
    for item in bill["items"]:
        print(f"{item['name']:<20.20}{item['price']:>10.2f}"
              f"{item['quantity']:>6}{item['line_total']:>14.2f}")
    print("-" * 52)
    print(f"{'Subtotal':<36}{bill['subtotal']:>16.2f}")
    print(f"Discount ({bill['discount_rate'] * 100:.0f}%)"
          f"{-bill['discount_amount']:>29.2f}")
    print(f"{'Taxable amount':<36}{bill['taxable_amount']:>16.2f}")
    print(f"Tax ({TAX_RATE * 100:.0f}%)"
          f"{bill['tax_amount']:>31.2f}")
    print("-" * 52)
    print(f"{'GRAND TOTAL':<36}{bill['grand_total']:>16.2f}")
    print("=" * 52)
    print("Thank you for your purchase!")


def billing_menu(bills):
    """Control the billing module menu."""
    while True:
        print("\n--- BILLING SYSTEM ---")
        print("1. Create Bill")
        print("2. View All Bills")
        print("3. Back")
        choice = get_int("Enter your choice (1-3): ", 1, 3)
        if choice == 1:
            generate_invoice(bills)
        elif choice == 2:
            if not bills:
                print("No records available.")
            else:
                for bill in bills:
                    print_invoice(bill)
        else:
            return


# ----------------------------- REPORTS --------------------------------

def reports_menu(data):
    """Show the report option for each project module."""
    while True:
        print("\n--- REPORTS ---")
        print("1. Expense Report")
        print("2. Attendance Report")
        print("3. Grading Report")
        print("4. Billing Report")
        print("5. Back")
        choice = get_int("Enter your choice (1-5): ", 1, 5)
        if choice == 1:
            expense_summary(data["expenses"])
        elif choice == 2:
            attendance_summary(data["attendance"])
        elif choice == 3:
            class_summary(data["students"])
            for student in data["students"]:
                generate_report_card(student)
        elif choice == 4:
            if not data["bills"]:
                print("No records available.")
            else:
                for bill in data["bills"]:
                    print_invoice(bill)
        else:
            return


# ------------------------------- MAIN ---------------------------------

def display_menu():
    """Print the main menu."""
    print("\n==============================================")
    print(" EXPENSE | ATTENDANCE | GRADING | BILLING")
    print("==============================================")
    print("1. Expense Management")
    print("2. Attendance Management")
    print("3. Grading System")
    print("4. Billing System")
    print("5. View Reports")
    print("6. Exit")
    print("----------------------------------------------")


def main():
    """Run the application until the user chooses Exit."""
    data = {"expenses": [], "attendance": [], "students": [], "bills": []}
    try:
        while True:
            display_menu()
            choice = get_int("Enter your choice (1-6): ", 1, 6)
            if choice == 1:
                expense_menu(data["expenses"])
            elif choice == 2:
                attendance_menu(data["attendance"])
            elif choice == 3:
                grading_menu(data["students"])
            elif choice == 4:
                billing_menu(data["bills"])
            elif choice == 5:
                reports_menu(data)
            else:
                print("Thank you for using the system. Goodbye!")
                break
    except KeyboardInterrupt:
        print("\nProgram interrupted. Exiting gracefully. Goodbye!")


if __name__ == "__main__":
    main()
