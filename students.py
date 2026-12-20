"""
students.py

This file contains the data and functions used by the Student Management System.
Student records are stored in a list, and each student is stored as a dictionary.
"""

# List to store all student records.
# Each student will be saved as a dictionary inside this list.
students = []


def calculate_grade(marks):
    """Return a grade based on the marks entered by the user."""
    # Check the marks and return the correct grade.
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 40:
        return "D"
    else:
        return "Fail"


def calculate_percentage(marks_obtained, total_marks):
    """Calculate and return percentage from marks obtained and total marks."""
    # Total marks must be greater than 0 to avoid division by zero.
    if total_marks <= 0:
        print("Total marks must be greater than 0.")
        return None

    # Marks obtained should not be negative.
    if marks_obtained < 0:
        print("Marks obtained cannot be negative.")
        return None

    # Calculate percentage using a simple formula.
    percentage = (marks_obtained / total_marks) * 100
    return percentage


def add_student(name, roll_number, marks):
    """Add a new student record to the students list."""
    # Validate student name.
    if name == "":
        print("Student name cannot be empty.")
        return None

    # Validate roll number.
    if roll_number <= 0:
        print("Roll number must be a positive number.")
        return None

    # Validate marks.
    if marks < 0 or marks > 100:
        print("Marks must be between 0 and 100.")
        return None

    # Check if a student with the same roll number already exists.
    for student in students:
        if student["roll_number"] == roll_number:
            print("A student with this roll number already exists.")
            print("Please use a different roll number.")
            return None

    # Create a dictionary to store one student's details.
    student = {
        "name": name,
        "roll_number": roll_number,
        "marks": marks,
    }

    # Add the student dictionary to the students list.
    students.append(student)
    print("Student added successfully.")
    print("Grade:", calculate_grade(marks))
    return student


def display_students():
    """Display all student records stored in the list."""
    # Check if the list is empty.
    if len(students) == 0:
        print("No students to display.")
        return

    # Go through each student in the list and print their details.
    print("All Students:")
    for student in students:
        print("Name:", student["name"])
        print("Roll Number:", student["roll_number"])
        print("Marks:", student["marks"])
        print("Grade:", calculate_grade(student["marks"]))
        print("-------------------------")


def search_student(roll_number):
    """Find and display a student using the roll number."""
    # Look through the list to find a matching roll number.
    for student in students:
        if student["roll_number"] == roll_number:
            print("Student Found:")
            print("Name:", student["name"])
            print("Roll Number:", student["roll_number"])
            print("Marks:", student["marks"])
            print("Grade:", calculate_grade(student["marks"]))
            return student

    # If no student matches, show a message.
    print("Student not found.")
    return None


def update_student(roll_number, new_name, new_marks):
    """Update a student's name and marks using the roll number."""
    # Validate the new name.
    if new_name == "":
        print("Student name cannot be empty.")
        return None

    # Validate the new marks.
    if new_marks < 0 or new_marks > 100:
        print("Marks must be between 0 and 100.")
        return None

    # Look through the list to find the student to update.
    for student in students:
        if student["roll_number"] == roll_number:
            # Update the student's name and marks.
            student["name"] = new_name
            student["marks"] = new_marks
            print("Student updated successfully.")
            print("Updated Grade:", calculate_grade(new_marks))
            return student

    # If no student matches, show a message.
    print("Student not found. Update failed.")
    return None


def delete_student(roll_number):
    """Delete a student record using the roll number."""
    # Look through the list to find the student to delete.
    for index, student in enumerate(students):
        if student["roll_number"] == roll_number:
            # Remove the student from the list.
            removed_student = students.pop(index)
            print("Student deleted successfully:")
            print("Name:", removed_student["name"])
            print("Roll Number:", removed_student["roll_number"])
            return removed_student

    # If no student matches, show a message.
    print("Student not found. Delete failed.")
    return None
