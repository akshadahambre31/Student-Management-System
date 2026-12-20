"""
student.py

This file defines a simple Student class.
It was created as part of the initial project structure and can be used
as a beginner-friendly example of how to store student details in an object.
"""


class Student:
    """Represents a student with basic details."""

    def __init__(self, student_id, name, age, grade):
        # Store student details when a new Student object is created.
        self.student_id = student_id
        self.name = name
        self.age = age
        self.grade = grade

    def display(self):
        """Return the student's details as a readable text string."""
        return (
            f"ID: {self.student_id}, "
            f"Name: {self.name}, "
            f"Age: {self.age}, "
            f"Grade: {self.grade}"
        )
