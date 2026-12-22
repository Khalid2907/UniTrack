# UniTrack — Project Design

## Scope

A Python console program that finds a student by ID **and** name, displays their section timetable and recorded GPA, calculates GPA using course grades and credits, and prints/saves reports. Student details and GPA inputs can be supplied through keyboard interaction or CSV files.

The original `unitrack` app and `Drafts` are preserved. This is a separate, smaller draft.

## Requirements checked against the attached brief

Source: `/Users/khalid/Computer Science /final_project .docx`, Requirements, Program Grading Rubric, and Project Design Template. The existing UniTrack proposal remains the feature specification: `../Section 21_Phase 1_ UniTrack.docx`.

| Requirement | This draft |
| --- | --- |
| Python only | Three `.py` files; standard library only |
| Keyboard and file input | Options 1/2 supply lookup parameters; options 3/4 supply GPA course input |
| Mandatory input from files | Student, schedule, grade, and scale CSV files |
| Output printed and saved | `print_and_save` does both for each generated report |
| Functions with focused tasks | Separate file, academic, and interface modules |
| At least 5 × N functions | Three-person team requires 15; this draft has 26 |
| At least 75 × N code lines | Three-person team requires 225; this draft has 275, conservatively excluding comments, blank lines and standalone docstrings |
| GUI optional | `gui.py` provides a Tkinter window that uses the same data and report functions as the console menu |
| README/user manual | `README.md` explains every menu option; the table below covers every function |
| Proposal's minimum features | Profile lookup, section schedule details, recorded/calculated GPA, report output |

If the team grows to four members, the minimum becomes 20 functions and 300 code lines. This draft would then need more substantive code. Counts describe the current draft, not future edits.

## Structure chart

```mermaid
flowchart TD
    A[main: load files and show menu] --> B[read_students / read_schedule / read_grades / read_scale]
    A --> C[validate_database]
    A --> D[run_choice]
    D --> E[Keyboard lookup: ask_student_details]
    D --> F[File lookup: file_lookup and read_requests]
    E --> G[student_report]
    F --> G
    G --> H[find_student / get_schedule / get_courses / build_report]
    D --> I[Keyboard GPA: read_console_courses]
    D --> J[File GPA: get_courses]
    I --> K[validate_course / add_course]
    H --> L[format_calculation and calculate_gpa]
    I --> L
    J --> L
    D --> M[print_and_save: terminal and TXT]
```

## Function design table

Proposed responsibilities only; change these to match what each teammate actually writes. Names follow the three-person UniTrack proposal.

| Function | Input parameters | Return | Single task | Proposed owner |
| --- | --- | --- | --- | --- |
| `read_rows` | filename, column-name list | List of row dictionaries | Read/check a CSV file | Yassin |
| `read_students` | None | Student list | Read/validate profiles and recorded GPA | Yassin |
| `read_schedule` | None | Meeting list | Read schedule input | Yassin |
| `read_grades` | None | Grade-row list | Read GPA course input | Yassin |
| `read_scale` | None | Grade-point dictionary | Read/check grade mapping | Yassin |
| `read_requests` | None | ID/name request list | Read file-based lookup parameters | Yassin |
| `print_and_save` | Report text, output filename | None | Print and save the same output | Yassin |
| `normalize_name` | Full-name string | Normalized string | Normalize names for matching | Khalid |
| `find_student` | Student list, ID, full name | Student dictionary or None | Match both lookup fields | Khalid |
| `clock_minutes` | HH:MM string | Integer minutes | Validate/convert a meeting time | Khalid |
| `meeting_order` | Meeting dictionary | Weekday/time tuple | Provide a chronological sort key | Khalid |
| `get_schedule` | Meeting list, section | Sorted meeting list | Retrieve a section's schedule | Khalid |
| `validate_course` | Code, credits, letter, grade map | Checked course dictionary | Validate a single course | Belal |
| `add_course` | Course list, course dictionary | None; updates list | Reject duplicates and append | Belal |
| `get_courses` | Grade rows, ID, grade map | Checked course list | Retrieve one student's grades | Belal |
| `validate_database` | Students, meetings, grades, grade map | None; raises errors | Check relationships and academic input | Khalid |
| `calculate_gpa` | Checked course list, grade map | GPA number or None | Compute credit-weighted GPA | Belal |
| `format_calculation` | Checked course list, grade map | Report string | Format course list and calculated GPA | Belal |
| `build_report` | Student, schedule, courses, grade map | Academic report string | Combine profile/schedule/GPA output | Khalid |
| `show_menu` | None | Choice string | Display available actions and read choice | Khalid |
| `ask_student_details` | None | ID/name tuple | Read lookup values from keyboard | Khalid |
| `read_console_courses` | Grade map | Course list | Repeated keyboard course entry | Belal |
| `student_report` | Students, schedule, grades, scale, ID, name | Report/not-found string | Coordinate one student lookup | Khalid |
| `file_lookup` | Students, schedule, grades, scale | Combined report string | Process file-based lookup requests | Yassin |
| `run_choice` | Choice and four loaded datasets | None | Dispatch an action and output its result | Yassin |
| `main` | None | None | Load the database and run the menu loop | Belal |

## Manual acceptance checks

1. Option 1: `202614421` / `Khalid Abd Elnasser` shows program `CSAI`, year `1`, section `21`, recorded GPA `3.60`, and saves the report.
2. The same ID with a different name produces a printed/saved not-found result.
3. Option 2 generates reports for all rows in `requests.csv`.
4. Option 3: `CSAI 111`, 3 credits, `A`; `MATH 103`, 3 credits, `B` gives `3.50`.
5. Option 4: `202614421` / `Khalid Abd Elnasser` gives `3.64` from `grades.csv`.
6. Invalid grades/credits and duplicate course codes are rejected; the menu remains usable.
7. Finishing without courses shows N/A; valid courses all graded F produce 0.00.
8. Missing or malformed required files produce an error instead of an unhandled traceback.

## Submission items still owned by the team

This folder is a code/design draft, not a complete final submission package. The brief also asks for a report with problem description, actual work distribution, solution explanation and usage; a presentation; and the phase-specific archive. Use the actual team contributions when preparing those documents. The brief's template says Spring 2026 while the supplied syllabus says Fall 2026; confirm the correct semester/deadline with the course team instead of inferring calendar dates from this draft.
