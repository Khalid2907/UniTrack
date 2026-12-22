import csv
from files import (read_students, read_schedule, read_grades, read_scale,
                   read_requests, print_and_save)
from academic import (find_student, validate_database, validate_course, add_course,
                      get_courses, format_calculation, build_report)


def show_menu():
    print('\nUNITRACK — STUDENT ACADEMIC SYSTEM')
    print('1. Student report: type ID and full name')
    print('2. Student reports: read ID and name from requests.csv')
    print('3. GPA calculator: type courses and grades')
    print('4. GPA calculator: read grades.csv for a student')
    print('0. Exit')
    return input('Choose: ').strip()


def ask_student_details():
    sid = input('University ID: ').strip()
    name = input('Full name: ').strip()
    return sid, name


def read_console_courses(scale):
    courses = []
    print('Supported grades:', ', '.join(scale))
    print('Leave course code empty to finish.')
    while True:
        code = input('Course code: ').strip()
        if code == '':
            break
        credits = input('Credits: ').strip()
        grade = input('Letter grade: ').strip()
        try:
            course = validate_course(code, credits, grade, scale)
            add_course(courses, course)
        except ValueError as error:
            print('Invalid course:', error)
    return courses


def student_report(students, schedule, grades, scale, sid, name):
    student = find_student(students, sid, name)
    if student is None:
        return 'No matching student. Check both ID and full name.'
    courses = get_courses(grades, student['id'], scale)
    return build_report(student, schedule, courses, scale)


def file_lookup(students, schedule, grades, scale):
    requests = read_requests()
    reports = []
    for request in requests:
        text = student_report(students, schedule, grades, scale,
                              request['id'], request['name'])
        reports.append('Request for ID ' + request['id'] + '\n' + text)
    if not reports:
        return 'No lookup requests in requests.csv.'
    return '\n\n'.join(reports)


def student_gpa_report(students, grades, scale, sid, name):
    student = find_student(students, sid, name)
    if student is None:
        return 'No matching student. Check both ID and full name.'
    courses = get_courses(grades, student['id'], scale)
    return format_calculation(courses, scale)


def run_choice(choice, students, schedule, grades, scale):
    if choice == '1':
        sid, name = ask_student_details()
        text = student_report(students, schedule, grades, scale, sid, name)
        filename = 'student_report.txt'
    elif choice == '2':
        text = file_lookup(students, schedule, grades, scale)
        filename = 'file_reports.txt'
    elif choice == '3':
        courses = read_console_courses(scale)
        text = format_calculation(courses, scale)
        filename = 'keyboard_gpa.txt'
    elif choice == '4':
        sid, name = ask_student_details()
        text = student_gpa_report(students, grades, scale, sid, name)
        filename = 'file_gpa.txt'
    else:
        print('Please choose 0, 1, 2, 3, or 4.')
        return
    print_and_save(text, filename)


def load_database():
    students = read_students()
    schedule = read_schedule()
    grades = read_grades()
    scale = read_scale()
    validate_database(students, schedule, grades, scale)
    return students, schedule, grades, scale


def main():
    try:
        students, schedule, grades, scale = load_database()
    except (OSError, ValueError, csv.Error, UnicodeError) as error:
        print('Cannot load data:', error)
        return
    while True:
        try:
            choice = show_menu()
            if choice == '0':
                print('Goodbye!')
                break
            run_choice(choice, students, schedule, grades, scale)
        except (OSError, ValueError, csv.Error, UnicodeError) as error:
            print('Could not complete action:', error)
        except (EOFError, KeyboardInterrupt):
            print('\nGoodbye!')
            break


if __name__ == '__main__':
    main()
