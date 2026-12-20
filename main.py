"""
main.py

This is the main file for the Student Management System.
It shows a menu, takes user input, and calls functions from students.py.
"""

# Import the functions from students.py
from students import (
    add_student,
    calculate_grade,
    delete_student,
    display_students,
    search_student,
    update_student,
)


def main():
    """Run the menu-driven Student Management System."""
    # Keep showing the menu until the user chooses to exit.
    while True:
        print("\nStudent Management System")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Calculate Grade")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ").strip()

        # Option 1: Add a new student.
        if choice == "1":
            name = input("Enter student name: ").strip()
            try:
                roll_number = int(input("Enter roll number: "))
                marks = float(input("Enter marks: "))
            except ValueError:
                print("Invalid input. Roll number must be a number and marks must be numeric.")
                continue

            add_student(name, roll_number, marks)

        # Option 2: Display all students.
        elif choice == "2":
            display_students()

        # Option 3: Search for a student by roll number.
        elif choice == "3":
            try:
                roll_number = int(input("Enter roll number to search: "))
            except ValueError:
                print("Invalid input. Roll number must be a number.")
                continue

            search_student(roll_number)

        # Option 4: Update a student's name and marks.
        elif choice == "4":
            try:
                roll_number = int(input("Enter roll number to update: "))
            except ValueError:
                print("Invalid input. Roll number must be a number.")
                continue

            new_name = input("Enter new name: ").strip()
            try:
                new_marks = float(input("Enter new marks: "))
            except ValueError:
                print("Invalid input. Marks must be numeric.")
                continue

            update_student(roll_number, new_name, new_marks)

        # Option 5: Delete a student by roll number.
        elif choice == "5":
            try:
                roll_number = int(input("Enter roll number to delete: "))
            except ValueError:
                print("Invalid input. Roll number must be a number.")
                continue

            delete_student(roll_number)

        # Option 6: Calculate grade from marks.
        elif choice == "6":
            try:
                marks = float(input("Enter marks to calculate grade: "))
            except ValueError:
                print("Invalid input. Marks must be numeric.")
                continue

            grade = calculate_grade(marks)
            print("Grade:", grade)

        # Option 7: Exit the program.
        elif choice == "7":
            print("Exiting program. Goodbye!")
            break

        # Handle invalid menu choices.
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
