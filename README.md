# UniTrack — Student Academic Assistant

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Course](https://img.shields.io/badge/Course-CSAI%20101%20%2F%20CSAI%20111-informational)
![University](https://img.shields.io/badge/University-Zewail%20City%20UST-darkgreen)

UniTrack is a Python application for looking up student profiles, viewing weekly section schedules, and calculating credit-weighted GPAs. Use the desktop window or the terminal menu to view results and save text reports.

Built for **CSAI 101 / CSAI 111 — Fundamentals of Programming and Computer Science** at the **University of Science and Technology, Zewail City**, School of Computational Sciences and Artificial Intelligence.

## Quick start

Clone the repository and run the application with Python 3. UniTrack uses only the Python standard library.

```sh
git clone https://github.com/Khalid2907/UniTrack.git
cd UniTrack
python3 main.py
```

On Windows, run `py -3 main.py` from the same folder if you use the Python launcher.

Choose **1** and enter student ID **202614804** and full name **Dina Maher**. The report shows her profile, section 23 timetable, recorded GPA, and GPA calculated from five course grades. The profile portion of the report looks like this.

```text
Name: Dina Maher
University ID: 202614804
Program: CSAI
Year: 1
Section: 23
Recorded GPA: 4.00
```

Choose **2** to generate reports for all 24 supplied sample requests.

## Desktop GUI

Run `python3 gui.py` from the project folder. On Windows with the Python launcher, use `py -3 gui.py`. The desktop window requires a Python installation with Tkinter support.

- Enter an ID and full name, then click **Student report** or **GPA from file**.
- Click **Batch reports** to run the lookups in `data/requests.csv`.
- To calculate GPA manually, enter one course per line in the format `CSAI 111, 3, A`, then click **Calculate GPA**.

Results appear in the **Report** pane and are saved to the same files listed below.

## Menu

| Option | What to enter | Saved report |
| --- | --- | --- |
| **1** · Student report | Enter a student ID and full name. | `reports/student_report.txt` |
| **2** · Batch reports | Use the ID and name pairs in [`data/requests.csv`](data/requests.csv). | `reports/file_reports.txt` |
| **3** · GPA from keyboard | Enter each course code, credits, and letter grade. Press Enter at an empty course-code prompt to finish. | `reports/keyboard_gpa.txt` |
| **4** · GPA from file | Enter a student ID and full name to calculate GPA from [`data/grades.csv`](data/grades.csv). | `reports/file_gpa.txt` |
| **0** · Exit | Close UniTrack. | — |

UniTrack creates the `reports/` folder automatically. Running an option again replaces its previous report. Student ID and name are used to match a record.

## Data files

The demonstration dataset contains **240 student profiles**, **12 sections**, **108 scheduled meetings**, and **1,200 course grades**.

| File | CSV header | Contents |
| --- | --- | --- |
| [`students.csv`](data/students.csv) | `id,name,program,year,section,recorded_gpa` | Profiles, section assignments, and recorded GPAs |
| [`schedules.csv`](data/schedules.csv) | `section,day,start,end,course,title,instructor,room` | Weekly meeting times, instructors, and rooms by section |
| [`grades.csv`](data/grades.csv) | `id,course,credits,grade` | Course grades and credits by student |
| [`grade_scale.csv`](data/grade_scale.csv) | `grade,points` | Grade-to-point mapping |
| [`requests.csv`](data/requests.csv) | `id,name` | Student lookups for batch reports |

Keep the files in `data/` with the same headers and column order. Use unique numeric student IDs, existing section numbers, English weekdays, and 24-hour times such as `09:00`. Each grade row must reference an existing student. Use one row per course per student, with credits greater than zero and at most six.

Restart UniTrack after editing profiles, schedules, grades, or the grade scale. Option 2 reads `requests.csv` each time it runs.

To generate a batch report just for the quick-start student, use the following contents in `data/requests.csv`.

```csv
id,name
202614804,Dina Maher
```

## GPA calculation

The supplied scale follows the Lab 11 teaching example. It assigns 4 points to A, 3 to B, 2.7 to C, 2 to D, and 0 to F.

UniTrack multiplies each course’s grade points by its credits, adds the results, and divides by the total credits. For three credits of A and four credits of B, the GPA is `(3 × 4 + 4 × 3) ÷ 7 = 3.43`. With no courses, the result is `N/A`. The recorded GPA stays stored in the student profile, and the calculated GPA reflects the course grades supplied for that calculation.

## Project structure and tests

| File | Responsibility |
| --- | --- |
| [`main.py`](main.py) | Runs the menu and coordinates student reports and GPA calculations. |
| [`gui.py`](gui.py) | Provides the desktop window for lookups, GPA calculations, and reports. |
| [`academic.py`](academic.py) | Handles student matching, schedule sorting, data validation, and GPA calculations. |
| [`files.py`](files.py) | Reads CSV records and saves text reports. |
| [`tests.py`](tests.py) | Checks dataset integrity, lookups, schedules, GPA calculations, and report output. |
| [`DESIGN.md`](DESIGN.md) | Documents the design and each function’s role. |

Run the test suite from the project folder.

```sh
python3 -m unittest -v
```

## Team Members

| Student ID | Student Name | University Email |
| :--- | :--- | :--- |
| `202614421` | Khalid Abd Elnasser | [s-k.hamouda21@zewailcity.edu.eg](mailto:s-k.hamouda21@zewailcity.edu.eg) |
| `202613919` | Yassin Hussein | [s-y.ahmed19@zewailcity.edu.eg](mailto:s-y.ahmed19@zewailcity.edu.eg) |
| `202613720` | Belal Ahmed | [s-b.sayed20@zewailcity.edu.eg](mailto:s-b.sayed20@zewailcity.edu.eg) |
