DAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']


def normalize_name(name):
    return ' '.join(name.split()).lower()


def find_student(students, sid, name):
    sid = sid.strip()
    if sid == '' or name.strip() == '':
        raise ValueError('Both ID and full name are required')
    for student in students:
        same_id = student['id'] == sid
        same_name = normalize_name(student['name']) == normalize_name(name)
        if same_id and same_name:
            return student
    return None


def clock_minutes(text):
    if len(text) != 5 or text[2] != ':':
        raise ValueError('Schedule times must use HH:MM')
    digits = text[:2] + text[3:]
    if not digits.isascii() or not digits.isdigit():
        raise ValueError('Invalid schedule time')
    hour = int(text[:2])
    minute = int(text[3:])
    if hour > 23 or minute > 59:
        raise ValueError('Invalid schedule time')
    return hour * 60 + minute


def meeting_order(meeting):
    return DAYS.index(meeting['day']), meeting['start']


def get_schedule(schedule, section):
    meetings = []
    for meeting in schedule:
        if meeting['section'] == section:
            meetings.append(meeting)
    return sorted(meetings, key=meeting_order)


def validate_course(course, credits, grade, scale):
    course = course.strip().upper()
    grade = grade.strip().upper()
    if course == '':
        raise ValueError('Course code cannot be empty')
    hours = float(credits)
    if not 0 < hours <= 6:
        raise ValueError('Credits must be greater than 0 and at most 6')
    if grade not in scale:
        raise ValueError('Unknown grade; choose: ' + ', '.join(scale))
    return {'course': course, 'credits': hours, 'grade': grade}


def add_course(courses, course):
    for existing in courses:
        if existing['course'] == course['course']:
            raise ValueError('Duplicate course: ' + course['course'])
    courses.append(course)


def get_courses(grades, sid, scale):
    courses = []
    for row in grades:
        if row['id'] == sid:
            course = validate_course(row['course'], row['credits'], row['grade'], scale)
            add_course(courses, course)
    return courses


def validate_database(students, schedule, grades, scale):
    ids = []
    for student in students:
        ids.append(student['id'])
        if len(get_schedule(schedule, student['section'])) == 0:
            raise ValueError('No schedule for section ' + student['section'])
    for meeting in schedule:
        if meeting['day'] not in DAYS:
            raise ValueError('Unknown weekday: ' + meeting['day'])
        start = clock_minutes(meeting['start'])
        end = clock_minutes(meeting['end'])
        if start >= end:
            raise ValueError('A meeting must end after it starts')
    for row in grades:
        if row['id'] not in ids:
            raise ValueError('Grade row references an unknown student ID')
    for sid in ids:
        get_courses(grades, sid, scale)


def calculate_gpa(courses, scale):
    total_points = 0
    total_credits = 0
    for course in courses:
        credits = course['credits']
        points = scale[course['grade']]
        total_points += credits * points
        total_credits += credits
    if total_credits == 0:
        return None
    return total_points / total_credits


def format_calculation(courses, scale):
    lines = ['GPA CALCULATION']
    mapping = []
    for grade, points in scale.items():
        mapping.append(f'{grade}={points:g}')
    lines.append(', '.join(mapping))
    for course in courses:
        lines.append(f"{course['course']}: {course['credits']:g} credits, grade {course['grade']}")
    gpa = calculate_gpa(courses, scale)
    if gpa is None:
        lines.append('Calculated GPA: N/A (no courses)')
    else:
        lines.append(f'Calculated GPA: {gpa:.2f}')
    lines.append('This estimate does not change the recorded GPA.')
    return '\n'.join(lines)


def build_report(student, schedule, courses, scale):
    lines = ['UNITRACK — STUDENT REPORT', '=' * 45]
    lines.append('Name: ' + student['name'])
    lines.append('University ID: ' + student['id'])
    lines.append('Program: ' + student['program'])
    lines.append('Year: ' + str(student['year']))
    lines.append('Section: ' + student['section'])
    lines.append(f"Recorded GPA: {student['recorded_gpa']:.2f}")
    lines.append('\nWEEKLY SCHEDULE')
    meetings = get_schedule(schedule, student['section'])
    for meeting in meetings:
        lines.append(f"{meeting['day']} {meeting['start']}-{meeting['end']}")
        lines.append(meeting['course'] + ' — ' + meeting['title'])
        lines.append('Instructor: ' + meeting['instructor'] + ' | Room: ' + meeting['room'])
    lines.append('\n' + format_calculation(courses, scale))
    return '\n'.join(lines)
