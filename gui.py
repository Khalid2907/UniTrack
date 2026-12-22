import csv
import tkinter as tk
from tkinter import messagebox, ttk
from tkinter.scrolledtext import ScrolledText

from academic import add_course, format_calculation, validate_course
from files import save_report
from main import file_lookup, load_database, student_gpa_report, student_report


def build_window(root, students, schedule, grades, scale):
    root.title('UniTrack')
    window = ttk.Frame(root, padding=16)
    window.pack(fill='both', expand=True)

    lookup = ttk.LabelFrame(window, text='Student lookup', padding=10)
    lookup.pack(fill='x', pady=(0, 12))
    lookup.columnconfigure(1, weight=1)
    ttk.Label(lookup, text='University ID').grid(row=0, column=0, sticky='w', padx=(0, 8))
    sid = ttk.Entry(lookup)
    sid.grid(row=0, column=1, sticky='ew', pady=(0, 4))
    ttk.Label(lookup, text='Full name').grid(row=1, column=0, sticky='w')
    name = ttk.Entry(lookup)
    name.grid(row=1, column=1, sticky='ew')

    lookup_buttons = ttk.Frame(lookup)
    lookup_buttons.grid(row=2, column=0, columnspan=2, sticky='w', pady=(8, 0))

    manual = ttk.LabelFrame(window, text='Manual GPA', padding=10)
    manual.pack(fill='x', pady=(0, 12))
    ttk.Label(manual, text='One course per line, for example CSAI 111, 3, A').pack(anchor='w')
    course_input = tk.Text(manual, height=3, width=55, wrap='word', undo=True)
    course_input.pack(fill='x', pady=4)

    result = ttk.LabelFrame(window, text='Report', padding=10)
    result.pack(fill='both', expand=True)
    output = ScrolledText(result, height=14, width=65, wrap='word', state='disabled')
    output.pack(fill='both', expand=True)
    status = tk.StringVar()
    ttk.Label(result, textvariable=status).pack(anchor='w', pady=(4, 0))

    def display_report(make_report, filename):
        status.set('')
        try:
            text = make_report()
            path = save_report(text, filename)
        except (OSError, ValueError, csv.Error) as error:
            messagebox.showerror('UniTrack', str(error), parent=root)
            return
        output.configure(state='normal')
        output.delete('1.0', 'end')
        output.insert('1.0', text)
        output.configure(state='disabled')
        status.set(f'Saved to reports/{path.name}')

    def manual_gpa():
        courses = []
        for number, line in enumerate(course_input.get('1.0', 'end-1c').splitlines(), 1):
            if not line.strip():
                continue
            fields = line.rsplit(',', 2)
            if len(fields) != 3:
                raise ValueError(f'Line {number} needs a course code, credits, and grade.')
            try:
                code, credits, grade = fields
                add_course(courses, validate_course(code, credits, grade, scale))
            except ValueError as error:
                raise ValueError(f'Line {number}: {error}') from error
        return format_calculation(courses, scale)

    ttk.Button(
        lookup_buttons, text='Student report',
        command=lambda: display_report(
            lambda: student_report(students, schedule, grades, scale, sid.get(), name.get()),
            'student_report.txt',
        ),
    ).pack(side='left')
    ttk.Button(
        lookup_buttons, text='GPA from file',
        command=lambda: display_report(
            lambda: student_gpa_report(students, grades, scale, sid.get(), name.get()),
            'file_gpa.txt',
        ),
    ).pack(side='left', padx=6)
    ttk.Button(
        lookup_buttons, text='Batch reports',
        command=lambda: display_report(
            lambda: file_lookup(students, schedule, grades, scale), 'file_reports.txt',
        ),
    ).pack(side='left')
    ttk.Button(
        manual, text='Calculate GPA',
        command=lambda: display_report(manual_gpa, 'keyboard_gpa.txt'),
    ).pack(anchor='w')

    sid.focus_set()


def main():
    root = tk.Tk()
    root.withdraw()
    try:
        database = load_database()
    except (OSError, ValueError, csv.Error) as error:
        messagebox.showerror('UniTrack', f'Cannot load data: {error}', parent=root)
        root.destroy()
        return
    build_window(root, *database)
    root.deiconify()
    root.mainloop()


if __name__ == '__main__':
    main()
