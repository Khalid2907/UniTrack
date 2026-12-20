import unittest
from files import read_students, read_schedule, read_grades, read_scale, read_requests
from academic import (
    normalize_name,
    find_student,
    clock_minutes,
    get_schedule,
    validate_course,
    add_course,
    get_courses,
    validate_database,
    calculate_gpa,
    format_calculation,
    build_report,
)
from main import student_report, file_lookup


class TestUniTrack(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.students = read_students()
        cls.schedule = read_schedule()
        cls.grades = read_grades()
        cls.scale = read_scale()
        cls.requests = read_requests()

    def test_database_valid(self):
        validate_database(self.students, self.schedule, self.grades, self.scale)
        self.assertEqual(len(self.students), 240)
        self.assertEqual(len(self.schedule), 108)
        self.assertEqual(len(self.grades), 1200)
        self.assertEqual(len(self.requests), 24)

    def test_find_student(self):
        student = find_student(self.students, '202614421', '  khalid   abd elnasser ')
        self.assertIsNotNone(student)
        self.assertEqual(student['program'], 'CSAI')
        self.assertEqual(student['year'], 1)
        self.assertEqual(student['section'], '21')
        self.assertIsNone(find_student(self.students, '202614421', 'Wrong Name'))
        with self.assertRaises(ValueError):
            find_student(self.students, '', 'Khalid Abd Elnasser')

    def test_schedule_sorted_and_non_overlapping(self):
        for section in sorted({s['section'] for s in self.students}):
            meetings = get_schedule(self.schedule, section)
            self.assertEqual(len(meetings), 9)
            for i in range(len(meetings) - 1):
                a, b = meetings[i], meetings[i + 1]
                if a['day'] == b['day']:
                    self.assertLessEqual(clock_minutes(a['end']), clock_minutes(b['start']))

    def test_course_validation_and_duplicates(self):
        courses = []
        c1 = validate_course('csai 111', '3', 'a', self.scale)
        add_course(courses, c1)
        with self.assertRaises(ValueError):
            add_course(courses, validate_course('CSAI 111', '3', 'B', self.scale))
        with self.assertRaises(ValueError):
            validate_course('CSAI 112', '7', 'A', self.scale)
        with self.assertRaises(ValueError):
            validate_course('CSAI 112', '3', 'Z', self.scale)

    def test_gpa_calculations(self):
        self.assertIsNone(calculate_gpa([], self.scale))
        all_f = [validate_course('CSAI 111', '3', 'F', self.scale)]
        self.assertEqual(calculate_gpa(all_f, self.scale), 0.0)
        khalid_courses = get_courses(self.grades, '202614421', self.scale)
        self.assertAlmostEqual(calculate_gpa(khalid_courses, self.scale), 3.64, places=2)

    def test_reports_and_file_lookup(self):
        report = student_report(
            self.students, self.schedule, self.grades, self.scale,
            '202614421', 'Khalid Abd Elnasser'
        )
        self.assertIn('Program: CSAI', report)
        self.assertIn('Year: 1', report)
        self.assertIn('Calculated GPA: 3.64', report)
        not_found = student_report(
            self.students, self.schedule, self.grades, self.scale,
            '202614421', 'Unknown Person'
        )
        self.assertIn('No matching student', not_found)
        batch = file_lookup(self.students, self.schedule, self.grades, self.scale)
        for req in self.requests:
            self.assertIn('Request for ID ' + req['id'], batch)


if __name__ == '__main__':
    unittest.main()
