import csv
from pathlib import Path

FOLDER = Path(__file__).resolve().parent


def read_rows(filename, columns):
    path = FOLDER / 'data' / filename
    rows = []
    with open(path, encoding='utf-8-sig', newline='') as file:
        reader = csv.DictReader(file, strict=True)
        if reader.fieldnames != columns:
            raise ValueError(filename + ': incorrect column names or order')
        for number, row in enumerate(reader, 2):
            if None in row:
                raise ValueError(filename + ': extra columns on row ' + str(number))
            cleaned = {}
            for column in columns:
                value = row[column]
                if value is None or value.strip() == '':
                    raise ValueError(filename + ': missing value on row ' + str(number))
                cleaned[column] = value.strip()
            rows.append(cleaned)
    return rows


def read_students():
    columns = ['id', 'name', 'program', 'year', 'section', 'recorded_gpa']
    students = read_rows('students.csv', columns)
    ids = []
    for student in students:
        sid = student['id']
        if not sid.isascii() or not sid.isdigit():
            raise ValueError('Student ID must contain digits only')
        if sid in ids:
            raise ValueError('Duplicate student ID: ' + sid)
        ids.append(sid)
        year = int(student['year'])
        if not 1 <= year <= 6:
            raise ValueError('Study year must be between 1 and 6')
        student['year'] = year
        gpa = float(student['recorded_gpa'])
        if not 0 <= gpa <= 4:
            raise ValueError('Recorded GPA must be between 0 and 4')
        student['recorded_gpa'] = gpa
    return students


def read_schedule():
    columns = ['section', 'day', 'start', 'end', 'course', 'title', 'instructor', 'room']
    return read_rows('schedules.csv', columns)


def read_grades():
    return read_rows('grades.csv', ['id', 'course', 'credits', 'grade'])


def read_scale():
    rows = read_rows('grade_scale.csv', ['grade', 'points'])
    scale = {}
    for row in rows:
        letter = row['grade'].upper()
        points = float(row['points'])
        if letter in scale or not 0 <= points <= 4:
            raise ValueError('Duplicate grade or invalid grade points')
        scale[letter] = points
    if not scale:
        raise ValueError('The grade scale cannot be empty')
    return scale


def read_requests():
    return read_rows('requests.csv', ['id', 'name'])


def save_report(text, filename):
    folder = FOLDER / 'reports'
    folder.mkdir(exist_ok=True)
    path = folder / filename
    with open(path, 'w', encoding='utf-8') as file:
        file.write(text + '\n')
    return path


def print_and_save(text, filename):
    print('\n' + text)
    path = save_report(text, filename)
    print('\nReport saved to:', path)
