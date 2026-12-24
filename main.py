import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA_DIR = BASE / "data"
CSV_FILE = DATA_DIR / "students.csv"
FIELDS = ["roll_number", "name", "marks"]

def initialize():
    DATA_DIR.mkdir(exist_ok=True)
    if not CSV_FILE.exists():
        with CSV_FILE.open("w", newline="", encoding="utf-8") as f:
            csv.DictWriter(f, fieldnames=FIELDS).writeheader()

def load_students():
    initialize()
    with CSV_FILE.open("r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def save_students(students):
    initialize()
    with CSV_FILE.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(students)

def add_student():
    students = load_students()
    roll = input("Roll number: ").strip()
    if not roll or any(s["roll_number"].casefold() == roll.casefold() for s in students):
        print("Empty or duplicate roll number.")
        return
    name = input("Student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    try:
        marks = float(input("Marks (0-100): "))
        if not 0 <= marks <= 100:
            print("Marks must be between 0 and 100.")
            return
    except ValueError:
        print("Enter marks as a number.")
        return
    students.append({"roll_number": roll, "name": name, "marks": f"{marks:g}"})
    save_students(students)
    print("Student added and saved.")

def search_student():
    roll = input("Roll number to search: ").strip()
    for s in load_students():
        if s["roll_number"].casefold() == roll.casefold():
            print("Found:", s)
            return
    print("Student not found.")

def delete_student():
    roll = input("Roll number to delete: ").strip()
    students = load_students()
    remaining = [s for s in students if s["roll_number"].casefold() != roll.casefold()]
    if len(remaining) == len(students):
        print("Student not found.")
    else:
        save_students(remaining)
        print("Student deleted and CSV updated.")

def display_students():
    students = load_students()
    if not students:
        print("No student records.")
        return
    print(f"{'ROLL NUMBER':<18}{'NAME':<25}{'MARKS':<10}")
    print("-" * 53)
    for s in students:
        print(f"{s['roll_number']:<18}{s['name']:<25}{s['marks']:<10}")

def main():
    initialize()
    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Search Student")
        print("3. Delete Student")
        print("4. Display All Students")
        print("5. Exit")
        choice = input("Choose (1-5): ").strip()
        if choice == "1": add_student()
        elif choice == "2": search_student()
        elif choice == "3": delete_student()
        elif choice == "4": display_students()
        elif choice == "5":
            print("Records saved in data/students.csv. Goodbye!")
            break
        else: print("Invalid choice.")

if __name__ == "__main__":
    main()
