"""
main.py

This is the main file for the Student Management System.
It shows a menu, takes user input, and calls functions from students.py.
"""

# Import the functions from students.py
from students import (
    add_student,
    calculate_grade,
    calculate_percentage,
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
        print("7. Calculate Percentage")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ").strip()

        # Option 1: Add a new student.
        if choice == "1":
            name = input("Enter student name: ").strip()
            try:
                roll_number = int(input("Enter roll number: "))
                marks = float(input("Enter marks (0-100): "))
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
                new_marks = float(input("Enter new marks (0-100): "))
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
                marks = float(input("Enter marks to calculate grade (0-100): "))
            except ValueError:
                print("Invalid input. Marks must be numeric.")
                continue

            # Validate marks before calculating the grade.
            if marks < 0 or marks > 100:
                print("Marks must be between 0 and 100.")
                continue

            grade = calculate_grade(marks)
            print("Grade:", grade)

        # Option 7: Calculate percentage from marks obtained and total marks.
        elif choice == "7":
            try:
                marks_obtained = float(input("Enter marks obtained: "))
                total_marks = float(input("Enter total marks: "))
            except ValueError:
                print("Invalid input. Please enter numeric values.")
                continue

            percentage = calculate_percentage(marks_obtained, total_marks)
            if percentage is not None:
                print(f"Percentage: {percentage:.2f}%")

        # Option 8: Exit the program.
        elif choice == "8":
            print("Exiting program. Goodbye!")
            break

        # Handle invalid menu choices.
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
