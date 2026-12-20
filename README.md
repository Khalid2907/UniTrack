# UniTrack

A Python console application for student academic lookups, section schedules, GPA calculations, and report generation. It uses the Python standard library only, with no external dependencies.

## Run

Open a terminal in this folder and run:

```sh
python3 main.py
```

On this Mac, `/opt/homebrew/bin/python3 main.py` also works: this draft does not import Tkinter.

## Use every menu option

| Choice | How to use it | Saved output |
| --- | --- | --- |
| 1 | Type student ID and full name. Try `202614421` and `Khalid Abd Elnasser`. | `reports/student_report.txt` |
| 2 | Put ID/name pairs in `data/requests.csv`, then choose 2. | `reports/file_reports.txt` |
| 3 | Type a course code, credits, and letter grade for each course. Leave course code blank to finish. | `reports/keyboard_gpa.txt` |
| 4 | Type a student's ID/name; calculate using their course rows in `data/grades.csv`. | `reports/file_gpa.txt` |
| 0 | Exit. | None |

Each generated result is printed **and** saved. Repeating an option replaces that option's previous output file. Reports include a student's profile, section timetable, recorded GPA, and GPA calculated from their listed courses. Options 3 and 4 output the GPA calculation alone.

All included names, schedules and GPAs are fictional examples. ID/name matching is a lookup check, not secure sign-in.

## File input

| File | Exact header | Purpose |
| --- | --- | --- |
| `students.csv` | `id,name,program,year,section,recorded_gpa` | Student profiles, program, year, and stored GPA |
| `schedules.csv` | `section,day,start,end,course,title,instructor,room` | Section meetings |
| `grades.csv` | `id,course,credits,grade` | Course results for file-based GPA input |
| `grade_scale.csv` | `grade,points` | Letter-to-point mapping |
| `requests.csv` | `id,name` | File-based alternative to typing lookup parameters |

Keep these files inside `data/`. Preserve the header order and restart the program after changing the database files. Option 2 reads `requests.csv` each time it runs.

Use 24-hour times such as `09:00` and English weekday names such as `Sunday`. Student IDs must be unique digit strings. Every student section must have at least one meeting; every grade row must reference an existing student. Course codes must be unique per student. This draft supports one set of course results per student, without terms or repeated attempts.

The initial grade map follows **Lab 11's teaching example**: A=4, B=3, C=2.7, D=2, F=0. It is not a verified university policy. Change `grade_scale.csv` to your instructor's approved mapping if necessary. Credits must be greater than zero and no more than six; this is a draft validation rule.

## Understand the calculation

Three credits of A and four credits of B give:

```text
GPA = (3 × 4 + 4 × 3) / (3 + 4) = 24 / 7 = 3.43
```

Recorded GPA is retrieved from the profile file. Calculated GPA covers only the supplied courses; it does not replace the recorded value. No courses means N/A, while all F grades produce 0.00.

## Simple build order

1. Read `academic.py`: start with `normalize_name` and `find_student`.
2. Understand `validate_course`, then calculate the weighted GPA by hand and compare with `calculate_gpa`.
3. Read `files.py` to see how CSV records become lists of dictionaries.
4. Follow `get_schedule` and `get_courses` to see how related rows are selected.
5. Follow `build_report` into `print_and_save`.
6. Read `main.py` to see how menu choices connect those functions.

Use this as a learning draft; the assignment states that the team's submitted design and code must be its own. Each teammate should implement and explain their assigned functions.

[DESIGN.md](DESIGN.md) documents every function's inputs, returns, task and proposed owner.
