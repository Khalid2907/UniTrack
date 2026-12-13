import csv
import os

def load_csv(file_path):
    with open(file_path, "r", encoding="utf-8-sig") as file:
        records = list(csv.DictReader(file))

    return records


students = load_csv("data/students.csv")
schedule = load_csv("data/schedules.csv")

print(students[0])
print(schedule[0])