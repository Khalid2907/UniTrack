import csv
import os


def load_csv(file_path):
    with open(file_path, "r", encoding="utf-8-sig") as file:
        records = list(csv.DictReader(file))

    return records


students = load_csv("data/students.csv")
schedule = load_csv("data/schedules.csv")

# Searching for a student by Name and ID

student_name_entered = input("Enter your Name: ").strip()
student_id_entered = input("Enter your ID: ").strip()


def search_student(students, student_name, student_id):
    for student in students:
        if (
            student["name"].strip().lower() == student_name.lower()
            and student["student_id"].strip() == student_id
        ):
            return student
    return None

# Student Profile Displaying

def display_profile(student: dict):
    print("================================")
    print("        Student Profile         ")
    print("================================")
    print(f"Name:    {student['name']}")
    print(f"ID:      {student['student_id']}")
    print(f"Program: {student['program']}")
    print(f"Year:    {student['year']}")
    print(f"Section: {student['section_id']}")
    print("================================")


result = search_student(students, student_name_entered, student_id_entered)

if result is None:
    print("Student not found. Invalid name or ID.")
else:
    display_profile(result)


