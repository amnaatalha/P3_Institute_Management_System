import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from abc import ABC, abstractmethod
from datetime import datetime
import hashlib


# Abstract Person class demonstrating Abstraction
class Person(ABC):
    def __init__(self, name, email, phone):
        self._name = name
        self._email = email
        self._phone = phone

    # Encapsulation - Getter methods
    def get_name(self):
        return self._name

    def get_email(self):
        return self._email

    def get_phone(self):
        return self._phone

    # Encapsulation - Setter methods
    def set_name(self, name):
        self._name = name

    def set_email(self, email):
        self._email = email

    def set_phone(self, phone):
        self._phone = phone

    # Abstract method - must be implemented by subclasses
    @abstractmethod
    def get_details(self):
        pass


# Student class demonstrating Inheritance and Polymorphism
class Student(Person):
    def __init__(self, student_id, name, email, phone, registration_date=None):
        super().__init__(name, email, phone)
        self._student_id = student_id
        self._registration_date = registration_date or datetime.now().strftime("%Y-%m-%d")

    def get_student_id(self):
        return self._student_id

    def get_registration_date(self):
        return self._registration_date

    # Polymorphism - Different implementation of get_details()
    def get_details(self):
        return f"Student ID: {self._student_id}, Name: {self._name}, Email: {self._email}, Phone: {self._phone}, Registration: {self._registration_date}"


# Teacher class demonstrating Inheritance and Polymorphism
class Teacher(Person):
    def __init__(self, teacher_id, name, email, phone, expertise, hire_date=None):
        super().__init__(name, email, phone)
        self._teacher_id = teacher_id
        self._expertise = expertise
        self._hire_date = hire_date or datetime.now().strftime("%Y-%m-%d")

    def get_teacher_id(self):
        return self._teacher_id

    def get_expertise(self):
        return self._expertise

    def get_hire_date(self):
        return self._hire_date

    def set_expertise(self, expertise):
        self._expertise = expertise

    # Polymorphism - Different implementation of get_details()
    def get_details(self):
        return f"Teacher ID: {self._teacher_id}, Name: {self._name}, Email: {self._email}, Phone: {self._phone}, Expertise: {self._expertise}, Hire Date: {self._hire_date}"


# Course class
class Course:
    def __init__(self, course_id, course_name, description, teacher_id=None, duration=None):
        self._course_id = course_id
        self._course_name = course_name
        self._description = description
        self._teacher_id = teacher_id
        self._duration = duration

    def get_course_id(self):
        return self._course_id

    def get_course_name(self):
        return self._course_name

    def get_description(self):
        return self._description

    def get_teacher_id(self):
        return self._teacher_id

    def get_duration(self):
        return self._duration

    def set_teacher_id(self, teacher_id):
        self._teacher_id = teacher_id


# User class for authentication
class User:
    def __init__(self, username, password, role, full_name):
        self.username = username
        self.password_hash = self._hash_password(password)
        self.role = role  # 'admin', 'teacher', 'student'
        self.full_name = full_name

    def _hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def verify_password(self, password):
        return self.password_hash == self._hash_password(password)


# Database Manager
class DatabaseManager:
    def __init__(self, db_name="corvit_institute.db"):
        self.db_name = db_name
        self.init_database()

    def init_database(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        # Users table
        cursor.execute('''
                       CREATE TABLE IF NOT EXISTS users
                       (
                           username
                           TEXT
                           PRIMARY
                           KEY,
                           password_hash
                           TEXT
                           NOT
                           NULL,
                           role
                           TEXT
                           NOT
                           NULL,
                           full_name
                           TEXT
                           NOT
                           NULL,
                           created_at
                           TIMESTAMP
                           DEFAULT
                           CURRENT_TIMESTAMP
                       )
                       ''')

        # Students table
        cursor.execute('''
                       CREATE TABLE IF NOT EXISTS students
                       (
                           student_id
                           TEXT
                           PRIMARY
                           KEY,
                           name
                           TEXT
                           NOT
                           NULL,
                           email
                           TEXT
                           NOT
                           NULL,
                           phone
                           TEXT
                           NOT
                           NULL,
                           registration_date
                           TEXT
                           NOT
                           NULL
                       )
                       ''')

        # Teachers table
        cursor.execute('''
                       CREATE TABLE IF NOT EXISTS teachers
                       (
                           teacher_id
                           TEXT
                           PRIMARY
                           KEY,
                           name
                           TEXT
                           NOT
                           NULL,
                           email
                           TEXT
                           NOT
                           NULL,
                           phone
                           TEXT
                           NOT
                           NULL,
                           expertise
                           TEXT
                           NOT
                           NULL,
                           hire_date
                           TEXT
                           NOT
                           NULL
                       )
                       ''')

        # Courses table
        cursor.execute('''
                       CREATE TABLE IF NOT EXISTS courses
                       (
                           course_id
                           TEXT
                           PRIMARY
                           KEY,
                           course_name
                           TEXT
                           NOT
                           NULL,
                           description
                           TEXT,
                           teacher_id
                           TEXT,
                           duration
                           TEXT,
                           FOREIGN
                           KEY
                       (
                           teacher_id
                       ) REFERENCES teachers
                       (
                           teacher_id
                       )
                           )
                       ''')

        # Enrollments table
        cursor.execute('''
                       CREATE TABLE IF NOT EXISTS enrollments
                       (
                           id
                           INTEGER
                           PRIMARY
                           KEY
                           AUTOINCREMENT,
                           student_id
                           TEXT
                           NOT
                           NULL,
                           course_id
                           TEXT
                           NOT
                           NULL,
                           enrollment_date
                           TEXT
                           NOT
                           NULL,
                           FOREIGN
                           KEY
                       (
                           student_id
                       ) REFERENCES students
                       (
                           student_id
                       ),
                           FOREIGN KEY
                       (
                           course_id
                       ) REFERENCES courses
                       (
                           course_id
                       ),
                           UNIQUE
                       (
                           student_id,
                           course_id
                       )
                           )
                       ''')

        # Create default admin user if not exists
        cursor.execute('SELECT COUNT(*) FROM users WHERE username = ?', ('admin',))
        if cursor.fetchone()[0] == 0:
            admin_password_hash = hashlib.sha256('admin123'.encode()).hexdigest()
            cursor.execute('''
                           INSERT INTO users (username, password_hash, role, full_name)
                           VALUES (?, ?, ?, ?)
                           ''', ('admin', admin_password_hash, 'admin', 'System Administrator'))

        conn.commit()
        conn.close()


# Login Window
class LoginWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Corvit Institute Management System - Login")
        self.root.geometry("450x350")
        self.root.resizable(False, False)

        # Configure style
        self.root.configure(bg='#f0f0f0')

        # Center the window
        self.center_window()

        # Current user
        self.current_user = None
        self.db_manager = DatabaseManager()

        self.create_login_ui()

    def center_window(self):
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (450 // 2)
        y = (self.root.winfo_screenheight() // 2) - (350 // 2)
        self.root.geometry(f"450x350+{x}+{y}")

    def create_login_ui(self):
        # Header Frame
        header_frame = tk.Frame(self.root, bg='#2c3e50', height=80)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)

        # Header Labels
        title_label = tk.Label(header_frame, text="CORVIT INSTITUTE MANAGEMENT SYSTEM",
                               font=('Arial', 14, 'bold'), fg='white', bg='#2c3e50')
        title_label.pack(pady=10)

        subtitle_label = tk.Label(header_frame, text="Product Developed by: Amna Talha",
                                  font=('Arial', 10), fg='#ecf0f1', bg='#2c3e50')
        subtitle_label.pack()

        # Main container
        main_frame = tk.Frame(self.root, bg='#f0f0f0', padx=50, pady=30)
        main_frame.pack(fill='both', expand=True)

        # Login title
        login_title = tk.Label(main_frame, text="LOGIN", font=('Arial', 18, 'bold'),
                               bg='#f0f0f0', fg='#2c3e50')
        login_title.pack(pady=(0, 20))

        # Username frame
        username_frame = tk.Frame(main_frame, bg='#f0f0f0')
        username_frame.pack(fill='x', pady=5)

        tk.Label(username_frame, text="Username:", font=('Arial', 11),
                 bg='#f0f0f0', width=12, anchor='w').pack(side='left')
        self.username_entry = tk.Entry(username_frame, font=('Arial', 11), width=25)
        self.username_entry.pack(side='right', fill='x', expand=True)

        # Password frame
        password_frame = tk.Frame(main_frame, bg='#f0f0f0')
        password_frame.pack(fill='x', pady=5)

        tk.Label(password_frame, text="Password:", font=('Arial', 11),
                 bg='#f0f0f0', width=12, anchor='w').pack(side='left')
        self.password_entry = tk.Entry(password_frame, font=('Arial', 11), width=25, show='*')
        self.password_entry.pack(side='right', fill='x', expand=True)

        # Login button
        login_btn = tk.Button(main_frame, text="LOGIN", command=self.login,
                              font=('Arial', 12, 'bold'), bg='#3498db', fg='white',
                              padx=20, pady=10, cursor='hand2')
        login_btn.pack(pady=20)

        # Info label
        info_label = tk.Label(main_frame, text="Default Login: admin / admin123",
                              font=('Arial', 9), bg='#f0f0f0', fg='#7f8c8d')
        info_label.pack(pady=(10, 0))

        # Bind Enter key
        self.root.bind('<Return>', lambda e: self.login())

        # Focus on username entry
        self.username_entry.focus()

    def login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password")
            return

        # Verify credentials
        conn = sqlite3.connect(self.db_manager.db_name)
        cursor = conn.cursor()

        cursor.execute('''
                       SELECT username, password_hash, role, full_name
                       FROM users
                       WHERE username = ?
                       ''', (username,))

        user_data = cursor.fetchone()
        conn.close()

        if user_data:
            stored_hash = user_data[1]
            entered_hash = hashlib.sha256(password.encode()).hexdigest()

            if stored_hash == entered_hash:
                self.current_user = {
                    'username': user_data[0],
                    'role': user_data[2],
                    'full_name': user_data[3]
                }
                self.open_main_application()
            else:
                messagebox.showerror("Error", "Invalid password")
        else:
            messagebox.showerror("Error", "Username not found")

    def open_main_application(self):
        self.root.destroy()
        app = InstituteManagementSystem(self.current_user)
        app.run()

    def run(self):
        self.root.mainloop()


# Main Application
class InstituteManagementSystem:
    def __init__(self, current_user):
        self.root = tk.Tk()
        self.root.title("Corvit Institute Management System - Dashboard")
        self.root.geometry("1200x700")
        self.root.state('zoomed') if self.root.tk.call('tk', 'windowingsystem') == 'win32' else None

        self.current_user = current_user
        self.db_manager = DatabaseManager()

        # Configure style
        self.configure_styles()

        # Create main UI
        self.create_header()
        self.create_main_interface()

        # Apply role-based restrictions
        self.apply_role_restrictions()

    def configure_styles(self):
        style = ttk.Style()
        style.theme_use('clam')

        # Configure custom styles
        style.configure('Header.TLabel', font=('Arial', 12, 'bold'))
        style.configure('Title.TLabel', font=('Arial', 14, 'bold'))
        style.configure('Custom.TButton', padding=10)

    def create_header(self):
        # Main header frame
        header_frame = tk.Frame(self.root, bg='#2c3e50', height=100)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)

        # Header content frame
        header_content = tk.Frame(header_frame, bg='#2c3e50')
        header_content.pack(fill='both', expand=True, padx=20, pady=10)

        # Left side - Institute info
        left_frame = tk.Frame(header_content, bg='#2c3e50')
        left_frame.pack(side='left', fill='y')

        title_label = tk.Label(left_frame, text="CORVIT INSTITUTE MANAGEMENT SYSTEM",
                               font=('Arial', 16, 'bold'), fg='white', bg='#2c3e50')
        title_label.pack(anchor='w')

        subtitle_label = tk.Label(left_frame, text="Product Developed by: Amna Talha",
                                  font=('Arial', 11), fg='#ecf0f1', bg='#2c3e50')
        subtitle_label.pack(anchor='w', pady=(5, 0))

        # Right side - User info and logout
        right_frame = tk.Frame(header_content, bg='#2c3e50')
        right_frame.pack(side='right', fill='y')

        user_info = tk.Label(right_frame, text=f"Welcome, {self.current_user['full_name']}",
                             font=('Arial', 12, 'bold'), fg='white', bg='#2c3e50')
        user_info.pack(anchor='e')

        role_info = tk.Label(right_frame, text=f"Role: {self.current_user['role'].title()}",
                             font=('Arial', 10), fg='#ecf0f1', bg='#2c3e50')
        role_info.pack(anchor='e')

        logout_btn = tk.Button(right_frame, text="LOGOUT", command=self.logout,
                               font=('Arial', 10, 'bold'), bg='#e74c3c', fg='white',
                               padx=15, pady=5, cursor='hand2')
        logout_btn.pack(anchor='e', pady=(10, 0))

    def create_main_interface(self):
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)

        # Create tabs
        self.create_dashboard_tab()
        self.create_students_tab()
        self.create_teachers_tab()
        self.create_courses_tab()
        self.create_enrollments_tab()
        self.create_reports_tab()
        self.create_user_management_tab()

    def create_dashboard_tab(self):
        # Dashboard tab
        dashboard_frame = ttk.Frame(self.notebook)
        self.notebook.add(dashboard_frame, text="Dashboard")

        # Dashboard header
        header_frame = tk.Frame(dashboard_frame, bg='#ecf0f1', height=60)
        header_frame.pack(fill='x', pady=(0, 10))
        header_frame.pack_propagate(False)

        header_label = tk.Label(header_frame, text="Dashboard Overview",
                                font=('Arial', 16, 'bold'), bg='#ecf0f1', fg='#2c3e50')
        header_label.pack(pady=15)

        # Statistics frame
        stats_frame = tk.Frame(dashboard_frame)
        stats_frame.pack(fill='x', padx=20, pady=10)

        # Get statistics
        stats = self.get_dashboard_statistics()

        # Create statistic cards
        stat_cards = [
            ("Total Students", stats['students'], "#3498db"),
            ("Total Teachers", stats['teachers'], "#2ecc71"),
            ("Total Courses", stats['courses'], "#f39c12"),
            ("Total Enrollments", stats['enrollments'], "#9b59b6")
        ]

        for i, (title, count, color) in enumerate(stat_cards):
            card_frame = tk.Frame(stats_frame, bg=color, padx=20, pady=15)
            card_frame.grid(row=0, column=i, padx=10, sticky='ew')

            title_label = tk.Label(card_frame, text=title, font=('Arial', 12, 'bold'),
                                   fg='white', bg=color)
            title_label.pack()

            count_label = tk.Label(card_frame, text=str(count), font=('Arial', 24, 'bold'),
                                   fg='white', bg=color)
            count_label.pack()

        # Configure grid weights
        for i in range(4):
            stats_frame.columnconfigure(i, weight=1)

        # Recent activities frame
        activities_frame = tk.LabelFrame(dashboard_frame, text="Quick Actions",
                                         font=('Arial', 12, 'bold'), padx=10, pady=10)
        activities_frame.pack(fill='both', expand=True, padx=20, pady=20)

        # Quick action buttons
        actions_frame = tk.Frame(activities_frame)
        actions_frame.pack(pady=20)

        actions = [
            ("Add New Student", lambda: self.notebook.select(1)),
            ("Add New Teacher", lambda: self.notebook.select(2)),
            ("Create Course", lambda: self.notebook.select(3)),
            ("View Reports", lambda: self.notebook.select(5))
        ]

        for i, (text, command) in enumerate(actions):
            btn = tk.Button(actions_frame, text=text, command=command,
                            font=('Arial', 11, 'bold'), bg='#34495e', fg='white',
                            padx=20, pady=10, cursor='hand2', width=15)
            btn.grid(row=i // 2, column=i % 2, padx=10, pady=5, sticky='ew')

    def get_dashboard_statistics(self):
        conn = sqlite3.connect(self.db_manager.db_name)
        cursor = conn.cursor()

        # Get counts
        cursor.execute('SELECT COUNT(*) FROM students')
        students_count = cursor.fetchone()[0]

        cursor.execute('SELECT COUNT(*) FROM teachers')
        teachers_count = cursor.fetchone()[0]

        cursor.execute('SELECT COUNT(*) FROM courses')
        courses_count = cursor.fetchone()[0]

        cursor.execute('SELECT COUNT(*) FROM enrollments')
        enrollments_count = cursor.fetchone()[0]

        conn.close()

        return {
            'students': students_count,
            'teachers': teachers_count,
            'courses': courses_count,
            'enrollments': enrollments_count
        }

    def create_students_tab(self):
        # Students tab
        students_frame = ttk.Frame(self.notebook)
        self.notebook.add(students_frame, text="Students")

        # Students header
        header_frame = tk.Frame(students_frame, bg='#ecf0f1', height=60)
        header_frame.pack(fill='x', pady=(0, 10))
        header_frame.pack_propagate(False)

        header_label = tk.Label(header_frame, text="Student Management",
                                font=('Arial', 16, 'bold'), bg='#ecf0f1', fg='#2c3e50')
        header_label.pack(pady=15)

        # Create paned window
        paned = ttk.PanedWindow(students_frame, orient='horizontal')
        paned.pack(fill='both', expand=True, padx=10, pady=5)

        # Left frame - Student form
        left_frame = ttk.LabelFrame(paned, text="Student Information", padding=10)
        paned.add(left_frame, weight=1)

        # Student form fields
        tk.Label(left_frame, text="Student ID:").grid(row=0, column=0, sticky='w', pady=5)
        self.student_id_entry = tk.Entry(left_frame, font=('Arial', 11))
        self.student_id_entry.grid(row=0, column=1, sticky='ew', pady=5, padx=(10, 0))

        tk.Label(left_frame, text="Name:").grid(row=1, column=0, sticky='w', pady=5)
        self.student_name_entry = tk.Entry(left_frame, font=('Arial', 11))
        self.student_name_entry.grid(row=1, column=1, sticky='ew', pady=5, padx=(10, 0))

        tk.Label(left_frame, text="Email:").grid(row=2, column=0, sticky='w', pady=5)
        self.student_email_entry = tk.Entry(left_frame, font=('Arial', 11))
        self.student_email_entry.grid(row=2, column=1, sticky='ew', pady=5, padx=(10, 0))

        tk.Label(left_frame, text="Phone:").grid(row=3, column=0, sticky='w', pady=5)
        self.student_phone_entry = tk.Entry(left_frame, font=('Arial', 11))
        self.student_phone_entry.grid(row=3, column=1, sticky='ew', pady=5, padx=(10, 0))

        # Buttons frame
        student_buttons_frame = tk.Frame(left_frame)
        student_buttons_frame.grid(row=4, column=0, columnspan=2, pady=20)

        tk.Button(student_buttons_frame, text="Add Student", command=self.add_student,
                  bg='#27ae60', fg='white', font=('Arial', 10, 'bold'), padx=20, pady=5).pack(side='left', padx=5)
        tk.Button(student_buttons_frame, text="Update Student", command=self.update_student,
                  bg='#f39c12', fg='white', font=('Arial', 10, 'bold'), padx=20, pady=5).pack(side='left', padx=5)
        tk.Button(student_buttons_frame, text="Delete Student", command=self.delete_student,
                  bg='#e74c3c', fg='white', font=('Arial', 10, 'bold'), padx=20, pady=5).pack(side='left', padx=5)
        tk.Button(student_buttons_frame, text="Clear Form", command=self.clear_student_form,
                  bg='#95a5a6', fg='white', font=('Arial', 10, 'bold'), padx=20, pady=5).pack(side='left', padx=5)

        left_frame.columnconfigure(1, weight=1)

        # Right frame - Students list
        right_frame = ttk.LabelFrame(paned, text="Students List", padding=10)
        paned.add(right_frame, weight=2)

        # Students treeview
        columns = ('ID', 'Name', 'Email', 'Phone', 'Registration Date')
        self.students_tree = ttk.Treeview(right_frame, columns=columns, show='headings', height=15)

        for col in columns:
            self.students_tree.heading(col, text=col)
            self.students_tree.column(col, width=120)

        # Scrollbar for students treeview
        students_scrollbar = ttk.Scrollbar(right_frame, orient='vertical', command=self.students_tree.yview)
        self.students_tree.configure(yscrollcommand=students_scrollbar.set)

        self.students_tree.grid(row=0, column=0, sticky='nsew')
        students_scrollbar.grid(row=0, column=1, sticky='ns')

        right_frame.rowconfigure(0, weight=1)
        right_frame.columnconfigure(0, weight=1)

        # Bind selection event
        self.students_tree.bind('<<TreeviewSelect>>', self.on_student_select)

        # Load initial data
        self.load_students()

    def create_teachers_tab(self):
        # Teachers tab
        teachers_frame = ttk.Frame(self.notebook)
        self.notebook.add(teachers_frame, text="Teachers")

        # Teachers header
        header_frame = tk.Frame(teachers_frame, bg='#ecf0f1', height=60)
        header_frame.pack(fill='x', pady=(0, 10))
        header_frame.pack_propagate(False)

        header_label = tk.Label(header_frame, text="Teacher Management",
                                font=('Arial', 16, 'bold'), bg='#ecf0f1', fg='#2c3e50')
        header_label.pack(pady=15)

        # Create paned window
        paned = ttk.PanedWindow(teachers_frame, orient='horizontal')
        paned.pack(fill='both', expand=True, padx=10, pady=5)

        # Left frame - Teacher form
        left_frame = ttk.LabelFrame(paned, text="Teacher Information", padding=10)
        paned.add(left_frame, weight=1)

        # Teacher form fields
        tk.Label(left_frame, text="Teacher ID:").grid(row=0, column=0, sticky='w', pady=5)
        self.teacher_id_entry = tk.Entry(left_frame, font=('Arial', 11))
        self.teacher_id_entry.grid(row=0, column=1, sticky='ew', pady=5, padx=(10, 0))

        tk.Label(left_frame, text="Name:").grid(row=1, column=0, sticky='w', pady=5)
        self.teacher_name_entry = tk.Entry(left_frame, font=('Arial', 11))
        self.teacher_name_entry.grid(row=1, column=1, sticky='ew', pady=5, padx=(10, 0))

        tk.Label(left_frame, text="Email:").grid(row=2, column=0, sticky='w', pady=5)
        self.teacher_email_entry = tk.Entry(left_frame, font=('Arial', 11))
        self.teacher_email_entry.grid(row=2, column=1, sticky='ew', pady=5, padx=(10, 0))

        tk.Label(left_frame, text="Phone:").grid(row=3, column=0, sticky='w', pady=5)
        self.teacher_phone_entry = tk.Entry(left_frame, font=('Arial', 11))
        self.teacher_phone_entry.grid(row=3, column=1, sticky='ew', pady=5, padx=(10, 0))

        tk.Label(left_frame, text="Expertise:").grid(row=4, column=0, sticky='w', pady=5)
        self.teacher_expertise_entry = tk.Entry(left_frame, font=('Arial', 11))
        self.teacher_expertise_entry.grid(row=4, column=1, sticky='ew', pady=5, padx=(10, 0))

        # Buttons frame
        teacher_buttons_frame = tk.Frame(left_frame)
        teacher_buttons_frame.grid(row=5, column=0, columnspan=2, pady=20)

        tk.Button(teacher_buttons_frame, text="Add Teacher", command=self.add_teacher,
                  bg='#27ae60', fg='white', font=('Arial', 10, 'bold'), padx=20, pady=5).pack(side='left', padx=5)
        tk.Button(teacher_buttons_frame, text="Update Teacher", command=self.update_teacher,
                  bg='#f39c12', fg='white', font=('Arial', 10, 'bold'), padx=20, pady=5).pack(side='left', padx=5)
        tk.Button(teacher_buttons_frame, text="Delete Teacher", command=self.delete_teacher,
                  bg='#e74c3c', fg='white', font=('Arial', 10, 'bold'), padx=20, pady=5).pack(side='left', padx=5)
        tk.Button(teacher_buttons_frame, text="Clear Form", command=self.clear_teacher_form,
                  bg='#95a5a6', fg='white', font=('Arial', 10, 'bold'), padx=20, pady=5).pack(side='left', padx=5)

        left_frame.columnconfigure(1, weight=1)

        # Right frame - Teachers list
        right_frame = ttk.LabelFrame(paned, text="Teachers List", padding=10)
        paned.add(right_frame, weight=2)

        # Teachers treeview
        columns = ('ID', 'Name', 'Email', 'Phone', 'Expertise', 'Hire Date')
        self.teachers_tree = ttk.Treeview(right_frame, columns=columns, show='headings', height=15)

        for col in columns:
            self.teachers_tree.heading(col, text=col)
            self.teachers_tree.column(col, width=120)

        # Scrollbar for teachers treeview
        teachers_scrollbar = ttk.Scrollbar(right_frame, orient='vertical', command=self.teachers_tree.yview)
        self.teachers_tree.configure(yscrollcommand=teachers_scrollbar.set)

        self.teachers_tree.grid(row=0, column=0, sticky='nsew')
        teachers_scrollbar.grid(row=0, column=1, sticky='ns')

        right_frame.rowconfigure(0, weight=1)
        right_frame.columnconfigure(0, weight=1)

        # Bind selection event
        self.teachers_tree.bind('<<TreeviewSelect>>', self.on_teacher_select)

        # Load initial data
        self.load_teachers()

    def create_courses_tab(self):
        # Courses tab
        courses_frame = ttk.Frame(self.notebook)
        self.notebook.add(courses_frame, text="Courses")

        # Courses header
        header_frame = tk.Frame(courses_frame, bg='#ecf0f1', height=60)
        header_frame.pack(fill='x', pady=(0, 10))
        header_frame.pack_propagate(False)

        header_label = tk.Label(header_frame, text="Course Management",
                                font=('Arial', 16, 'bold'), bg='#ecf0f1', fg='#2c3e50')
        header_label.pack(pady=15)

        # Create paned window
        paned = ttk.PanedWindow(courses_frame, orient='horizontal')
        paned.pack(fill='both', expand=True, padx=10, pady=5)

        # Left frame - Course form
        left_frame = ttk.LabelFrame(paned, text="Course Information", padding=10)
        paned.add(left_frame, weight=1)

        # Course form fields
        tk.Label(left_frame, text="Course ID:").grid(row=0, column=0, sticky='w', pady=5)
        self.course_id_entry = tk.Entry(left_frame, font=('Arial', 11))
        self.course_id_entry.grid(row=0, column=1, sticky='ew', pady=5, padx=(10, 0))

        tk.Label(left_frame, text="Course Name:").grid(row=1, column=0, sticky='w', pady=5)
        self.course_name_entry = tk.Entry(left_frame, font=('Arial', 11))
        self.course_name_entry.grid(row=1, column=1, sticky='ew', pady=5, padx=(10, 0))

        tk.Label(left_frame, text="Description:").grid(row=2, column=0, sticky='w', pady=5)
        self.course_description_text = tk.Text(left_frame, height=4, font=('Arial', 11))
        self.course_description_text.grid(row=2, column=1, sticky='ew', pady=5, padx=(10, 0))

        tk.Label(left_frame, text="Duration:").grid(row=3, column=0, sticky='w', pady=5)
        self.course_duration_entry = tk.Entry(left_frame, font=('Arial', 11))
        self.course_duration_entry.grid(row=3, column=1, sticky='ew', pady=5, padx=(10, 0))

        tk.Label(left_frame, text="Assign Teacher:").grid(row=4, column=0, sticky='w', pady=5)
        self.course_teacher_combo = ttk.Combobox(left_frame, font=('Arial', 11), state='readonly')
        self.course_teacher_combo.grid(row=4, column=1, sticky='ew', pady=5, padx=(10, 0))

        # Buttons frame
        course_buttons_frame = tk.Frame(left_frame)
        course_buttons_frame.grid(row=5, column=0, columnspan=2, pady=20)

        tk.Button(course_buttons_frame, text="Add Course", command=self.add_course,
                  bg='#27ae60', fg='white', font=('Arial', 10, 'bold'), padx=20, pady=5).pack(side='left', padx=5)
        tk.Button(course_buttons_frame, text="Update Course", command=self.update_course,
                  bg='#f39c12', fg='white', font=('Arial', 10, 'bold'), padx=20, pady=5).pack(side='left', padx=5)
        tk.Button(course_buttons_frame, text="Delete Course", command=self.delete_course,
                  bg='#e74c3c', fg='white', font=('Arial', 10, 'bold'), padx=20, pady=5).pack(side='left', padx=5)
        tk.Button(course_buttons_frame, text="Clear Form", command=self.clear_course_form,
                  bg='#95a5a6', fg='white', font=('Arial', 10, 'bold'), padx=20, pady=5).pack(side='left', padx=5)

        left_frame.columnconfigure(1, weight=1)

        # Right frame - Courses list
        right_frame = ttk.LabelFrame(paned, text="Courses List", padding=10)
        paned.add(right_frame, weight=2)

        # Courses treeview
        columns = ('Course ID', 'Course Name', 'Duration', 'Teacher', 'Description')
        self.courses_tree = ttk.Treeview(right_frame, columns=columns, show='headings', height=15)

        for col in columns:
            self.courses_tree.heading(col, text=col)
            self.courses_tree.column(col, width=120)

        # Scrollbar for courses treeview
        courses_scrollbar = ttk.Scrollbar(right_frame, orient='vertical', command=self.courses_tree.yview)
        self.courses_tree.configure(yscrollcommand=courses_scrollbar.set)

        self.courses_tree.grid(row=0, column=0, sticky='nsew')
        courses_scrollbar.grid(row=0, column=1, sticky='ns')

        right_frame.rowconfigure(0, weight=1)
        right_frame.columnconfigure(0, weight=1)

        # Bind selection event
        self.courses_tree.bind('<<TreeviewSelect>>', self.on_course_select)

        # Load initial data
        self.load_courses()
        self.load_teachers_for_combo()

    def create_enrollments_tab(self):
        # Enrollments tab
        enrollments_frame = ttk.Frame(self.notebook)
        self.notebook.add(enrollments_frame, text="Enrollments")

        # Enrollments header
        header_frame = tk.Frame(enrollments_frame, bg='#ecf0f1', height=60)
        header_frame.pack(fill='x', pady=(0, 10))
        header_frame.pack_propagate(False)

        header_label = tk.Label(header_frame, text="Student Enrollment Management",
                                font=('Arial', 16, 'bold'), bg='#ecf0f1', fg='#2c3e50')
        header_label.pack(pady=15)

        # Create paned window
        paned = ttk.PanedWindow(enrollments_frame, orient='horizontal')
        paned.pack(fill='both', expand=True, padx=10, pady=5)

        # Left frame - Enrollment form
        left_frame = ttk.LabelFrame(paned, text="Enroll Student", padding=10)
        paned.add(left_frame, weight=1)

        # Enrollment form fields
        tk.Label(left_frame, text="Select Student:").grid(row=0, column=0, sticky='w', pady=5)
        self.enrollment_student_combo = ttk.Combobox(left_frame, font=('Arial', 11), state='readonly')
        self.enrollment_student_combo.grid(row=0, column=1, sticky='ew', pady=5, padx=(10, 0))

        tk.Label(left_frame, text="Select Course:").grid(row=1, column=0, sticky='w', pady=5)
        self.enrollment_course_combo = ttk.Combobox(left_frame, font=('Arial', 11), state='readonly')
        self.enrollment_course_combo.grid(row=1, column=1, sticky='ew', pady=5, padx=(10, 0))

        # Buttons frame
        enrollment_buttons_frame = tk.Frame(left_frame)
        enrollment_buttons_frame.grid(row=2, column=0, columnspan=2, pady=20)

        tk.Button(enrollment_buttons_frame, text="Enroll Student", command=self.enroll_student,
                  bg='#27ae60', fg='white', font=('Arial', 10, 'bold'), padx=20, pady=5).pack(side='left', padx=5)
        tk.Button(enrollment_buttons_frame, text="Remove Enrollment", command=self.remove_enrollment,
                  bg='#e74c3c', fg='white', font=('Arial', 10, 'bold'), padx=20, pady=5).pack(side='left', padx=5)
        tk.Button(enrollment_buttons_frame, text="Refresh Lists", command=self.refresh_enrollment_combos,
                  bg='#3498db', fg='white', font=('Arial', 10, 'bold'), padx=20, pady=5).pack(side='left', padx=5)

        left_frame.columnconfigure(1, weight=1)

        # Right frame - Enrollments list
        right_frame = ttk.LabelFrame(paned, text="Current Enrollments", padding=10)
        paned.add(right_frame, weight=2)

        # Enrollments treeview
        columns = ('Student ID', 'Student Name', 'Course ID', 'Course Name', 'Enrollment Date')
        self.enrollments_tree = ttk.Treeview(right_frame, columns=columns, show='headings', height=15)

        for col in columns:
            self.enrollments_tree.heading(col, text=col)
            self.enrollments_tree.column(col, width=120)

        # Scrollbar for enrollments treeview
        enrollments_scrollbar = ttk.Scrollbar(right_frame, orient='vertical', command=self.enrollments_tree.yview)
        self.enrollments_tree.configure(yscrollcommand=enrollments_scrollbar.set)

        self.enrollments_tree.grid(row=0, column=0, sticky='nsew')
        enrollments_scrollbar.grid(row=0, column=1, sticky='ns')

        right_frame.rowconfigure(0, weight=1)
        right_frame.columnconfigure(0, weight=1)

        # Load initial data
        self.load_enrollments()
        self.refresh_enrollment_combos()

    def create_reports_tab(self):
        # Reports tab
        reports_frame = ttk.Frame(self.notebook)
        self.notebook.add(reports_frame, text="Reports")

        # Reports header
        header_frame = tk.Frame(reports_frame, bg='#ecf0f1', height=60)
        header_frame.pack(fill='x', pady=(0, 10))
        header_frame.pack_propagate(False)

        header_label = tk.Label(header_frame, text="Reports and Analytics",
                                font=('Arial', 16, 'bold'), bg='#ecf0f1', fg='#2c3e50')
        header_label.pack(pady=15)

        # Reports selection frame
        selection_frame = tk.Frame(reports_frame)
        selection_frame.pack(fill='x', padx=20, pady=10)

        tk.Label(selection_frame, text="Select Report Type:", font=('Arial', 12, 'bold')).pack(side='left')

        self.report_type_combo = ttk.Combobox(selection_frame, font=('Arial', 11), state='readonly',
                                              values=['All Students with Courses', 'All Teachers with Courses',
                                                      'All Courses with Details', 'Detailed Enrollment Report'])
        self.report_type_combo.pack(side='left', padx=10)

        tk.Button(selection_frame, text="Generate Report", command=self.generate_report,
                  bg='#3498db', fg='white', font=('Arial', 10, 'bold'), padx=20, pady=5).pack(side='left', padx=10)

        # Reports display frame
        reports_display_frame = tk.Frame(reports_frame)
        reports_display_frame.pack(fill='both', expand=True, padx=20, pady=10)

        # Reports text widget with scrollbar
        self.reports_text = tk.Text(reports_display_frame, font=('Courier', 10), wrap='none')
        reports_text_scrollbar_y = ttk.Scrollbar(reports_display_frame, orient='vertical',
                                                 command=self.reports_text.yview)
        reports_text_scrollbar_x = ttk.Scrollbar(reports_display_frame, orient='horizontal',
                                                 command=self.reports_text.xview)

        self.reports_text.configure(yscrollcommand=reports_text_scrollbar_y.set,
                                    xscrollcommand=reports_text_scrollbar_x.set)

        self.reports_text.grid(row=0, column=0, sticky='nsew')
        reports_text_scrollbar_y.grid(row=0, column=1, sticky='ns')
        reports_text_scrollbar_x.grid(row=1, column=0, sticky='ew')

        reports_display_frame.rowconfigure(0, weight=1)
        reports_display_frame.columnconfigure(0, weight=1)

        # Set default report
        self.report_type_combo.set('All Students with Courses')
        self.generate_report()

    def create_user_management_tab(self):
        # User Management tab (only for admins)
        user_mgmt_frame = ttk.Frame(self.notebook)
        self.notebook.add(user_mgmt_frame, text="User Management")

        # User Management header
        header_frame = tk.Frame(user_mgmt_frame, bg='#ecf0f1', height=60)
        header_frame.pack(fill='x', pady=(0, 10))
        header_frame.pack_propagate(False)

        header_label = tk.Label(header_frame, text="User Account Management",
                                font=('Arial', 16, 'bold'), bg='#ecf0f1', fg='#2c3e50')
        header_label.pack(pady=15)

        # Create paned window
        paned = ttk.PanedWindow(user_mgmt_frame, orient='horizontal')
        paned.pack(fill='both', expand=True, padx=10, pady=5)

        # Left frame - User form
        left_frame = ttk.LabelFrame(paned, text="User Information", padding=10)
        paned.add(left_frame, weight=1)

        # User form fields
        tk.Label(left_frame, text="Username:").grid(row=0, column=0, sticky='w', pady=5)
        self.user_username_entry = tk.Entry(left_frame, font=('Arial', 11))
        self.user_username_entry.grid(row=0, column=1, sticky='ew', pady=5, padx=(10, 0))

        tk.Label(left_frame, text="Password:").grid(row=1, column=0, sticky='w', pady=5)
        self.user_password_entry = tk.Entry(left_frame, font=('Arial', 11), show='*')
        self.user_password_entry.grid(row=1, column=1, sticky='ew', pady=5, padx=(10, 0))

        tk.Label(left_frame, text="Full Name:").grid(row=2, column=0, sticky='w', pady=5)
        self.user_fullname_entry = tk.Entry(left_frame, font=('Arial', 11))
        self.user_fullname_entry.grid(row=2, column=1, sticky='ew', pady=5, padx=(10, 0))

        tk.Label(left_frame, text="Role:").grid(row=3, column=0, sticky='w', pady=5)
        self.user_role_combo = ttk.Combobox(left_frame, font=('Arial', 11), state='readonly',
                                            values=['admin', 'teacher', 'student'])
        self.user_role_combo.grid(row=3, column=1, sticky='ew', pady=5, padx=(10, 0))

        # Buttons frame
        user_buttons_frame = tk.Frame(left_frame)
        user_buttons_frame.grid(row=4, column=0, columnspan=2, pady=20)

        tk.Button(user_buttons_frame, text="Add User", command=self.add_user,
                  bg='#27ae60', fg='white', font=('Arial', 10, 'bold'), padx=20, pady=5).pack(side='left', padx=5)
        tk.Button(user_buttons_frame, text="Update User", command=self.update_user,
                  bg='#f39c12', fg='white', font=('Arial', 10, 'bold'), padx=20, pady=5).pack(side='left', padx=5)
        tk.Button(user_buttons_frame, text="Delete User", command=self.delete_user,
                  bg='#e74c3c', fg='white', font=('Arial', 10, 'bold'), padx=20, pady=5).pack(side='left', padx=5)
        tk.Button(user_buttons_frame, text="Clear Form", command=self.clear_user_form,
                  bg='#95a5a6', fg='white', font=('Arial', 10, 'bold'), padx=20, pady=5).pack(side='left', padx=5)

        left_frame.columnconfigure(1, weight=1)

        # Right frame - Users list
        right_frame = ttk.LabelFrame(paned, text="System Users", padding=10)
        paned.add(right_frame, weight=2)

        # Users treeview
        columns = ('Username', 'Full Name', 'Role', 'Created At')
        self.users_tree = ttk.Treeview(right_frame, columns=columns, show='headings', height=15)

        for col in columns:
            self.users_tree.heading(col, text=col)
            self.users_tree.column(col, width=120)

        # Scrollbar for users treeview
        users_scrollbar = ttk.Scrollbar(right_frame, orient='vertical', command=self.users_tree.yview)
        self.users_tree.configure(yscrollcommand=users_scrollbar.set)

        self.users_tree.grid(row=0, column=0, sticky='nsew')
        users_scrollbar.grid(row=0, column=1, sticky='ns')

        right_frame.rowconfigure(0, weight=1)
        right_frame.columnconfigure(0, weight=1)

        # Bind selection event
        self.users_tree.bind('<<TreeviewSelect>>', self.on_user_select)

        # Load initial data
        self.load_users()

    def apply_role_restrictions(self):
        """Apply role-based access restrictions"""
        role = self.current_user['role']

        if role == 'student':
            # Students can only view certain tabs
            self.notebook.forget(1)  # Students tab
            self.notebook.forget(1)  # Teachers tab (index shifts after removing previous)
            self.notebook.forget(1)  # Courses tab
            self.notebook.forget(1)  # Enrollments tab
            self.notebook.forget(2)  # User Management tab

        elif role == 'teacher':
            # Teachers can view most tabs but not user management
            self.notebook.forget(6)  # User Management tab

        elif role == 'admin':
            # Admins have access to everything
            pass

    # Authentication Methods
    def logout(self):
        """Logout and return to login screen"""
        if messagebox.askyesno("Logout", "Are you sure you want to logout?"):
            self.root.destroy()
            login_app = LoginWindow()
            login_app.run()

    # Student Management Methods
    def add_student(self):
        student_id = self.student_id_entry.get().strip()
        name = self.student_name_entry.get().strip()
        email = self.student_email_entry.get().strip()
        phone = self.student_phone_entry.get().strip()

        if not all([student_id, name, email, phone]):
            messagebox.showerror("Error", "Please fill all fields")
            return

        try:
            student = Student(student_id, name, email, phone)
            conn = sqlite3.connect(self.db_manager.db_name)
            cursor = conn.cursor()

            cursor.execute('''
                           INSERT INTO students (student_id, name, email, phone, registration_date)
                           VALUES (?, ?, ?, ?, ?)
                           ''', (student.get_student_id(), student.get_name(), student.get_email(),
                                 student.get_phone(), student.get_registration_date()))

            conn.commit()
            conn.close()

            messagebox.showinfo("Success", f"Student {name} added successfully!")
            self.clear_student_form()
            self.load_students()

        except sqlite3.IntegrityError:
            messagebox.showerror("Error", f"Student ID {student_id} already exists!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add student: {str(e)}")

    def update_student(self):
        selected = self.students_tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select a student to update")
            return

        student_id = self.student_id_entry.get().strip()
        name = self.student_name_entry.get().strip()
        email = self.student_email_entry.get().strip()
        phone = self.student_phone_entry.get().strip()

        if not all([student_id, name, email, phone]):
            messagebox.showerror("Error", "Please fill all fields")
            return

        try:
            conn = sqlite3.connect(self.db_manager.db_name)
            cursor = conn.cursor()

            cursor.execute('''
                           UPDATE students
                           SET name=?,
                               email=?,
                               phone=?
                           WHERE student_id = ?
                           ''', (name, email, phone, student_id))

            conn.commit()
            conn.close()

            messagebox.showinfo("Success", f"Student {name} updated successfully!")
            self.clear_student_form()
            self.load_students()

        except Exception as e:
            messagebox.showerror("Error", f"Failed to update student: {str(e)}")

    def delete_student(self):
        selected = self.students_tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select a student to delete")
            return

        item = self.students_tree.item(selected[0])
        student_id = item['values'][0]
        student_name = item['values'][1]

        if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete student {student_name}?"):
            try:
                conn = sqlite3.connect(self.db_manager.db_name)
                cursor = conn.cursor()

                # Delete enrollments first
                cursor.execute('DELETE FROM enrollments WHERE student_id=?', (student_id,))
                # Delete student
                cursor.execute('DELETE FROM students WHERE student_id=?', (student_id,))

                conn.commit()
                conn.close()

                messagebox.showinfo("Success", f"Student {student_name} deleted successfully!")
                self.clear_student_form()
                self.load_students()

            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete student: {str(e)}")

    def clear_student_form(self):
        self.student_id_entry.delete(0, tk.END)
        self.student_name_entry.delete(0, tk.END)
        self.student_email_entry.delete(0, tk.END)
        self.student_phone_entry.delete(0, tk.END)

    def on_student_select(self, event):
        selected = self.students_tree.selection()
        if selected:
            item = self.students_tree.item(selected[0])
            values = item['values']

            self.clear_student_form()
            self.student_id_entry.insert(0, values[0])
            self.student_name_entry.insert(0, values[1])
            self.student_email_entry.insert(0, values[2])
            self.student_phone_entry.insert(0, values[3])

    def load_students(self):
        # Clear existing items
        for item in self.students_tree.get_children():
            self.students_tree.delete(item)

        # Load students from database
        conn = sqlite3.connect(self.db_manager.db_name)
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM students ORDER BY student_id')

        for row in cursor.fetchall():
            self.students_tree.insert('', 'end', values=row)

        conn.close()

    # Teacher Management Methods
    def add_teacher(self):
        teacher_id = self.teacher_id_entry.get().strip()
        name = self.teacher_name_entry.get().strip()
        email = self.teacher_email_entry.get().strip()
        phone = self.teacher_phone_entry.get().strip()
        expertise = self.teacher_expertise_entry.get().strip()

        if not all([teacher_id, name, email, phone, expertise]):
            messagebox.showerror("Error", "Please fill all fields")
            return

        try:
            teacher = Teacher(teacher_id, name, email, phone, expertise)
            conn = sqlite3.connect(self.db_manager.db_name)
            cursor = conn.cursor()

            cursor.execute('''
                           INSERT INTO teachers (teacher_id, name, email, phone, expertise, hire_date)
                           VALUES (?, ?, ?, ?, ?, ?)
                           ''', (teacher.get_teacher_id(), teacher.get_name(), teacher.get_email(),
                                 teacher.get_phone(), teacher.get_expertise(), teacher.get_hire_date()))

            conn.commit()
            conn.close()

            messagebox.showinfo("Success", f"Teacher {name} added successfully!")
            self.clear_teacher_form()
            self.load_teachers()
            self.load_teachers_for_combo()

        except sqlite3.IntegrityError:
            messagebox.showerror("Error", f"Teacher ID {teacher_id} already exists!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add teacher: {str(e)}")

    def update_teacher(self):
        selected = self.teachers_tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select a teacher to update")
            return

        teacher_id = self.teacher_id_entry.get().strip()
        name = self.teacher_name_entry.get().strip()
        email = self.teacher_email_entry.get().strip()
        phone = self.teacher_phone_entry.get().strip()
        expertise = self.teacher_expertise_entry.get().strip()

        if not all([teacher_id, name, email, phone, expertise]):
            messagebox.showerror("Error", "Please fill all fields")
            return

        try:
            conn = sqlite3.connect(self.db_manager.db_name)
            cursor = conn.cursor()

            cursor.execute('''
                           UPDATE teachers
                           SET name=?,
                               email=?,
                               phone=?,
                               expertise=?
                           WHERE teacher_id = ?
                           ''', (name, email, phone, expertise, teacher_id))

            conn.commit()
            conn.close()

            messagebox.showinfo("Success", f"Teacher {name} updated successfully!")
            self.clear_teacher_form()
            self.load_teachers()
            self.load_teachers_for_combo()

        except Exception as e:
            messagebox.showerror("Error", f"Failed to update teacher: {str(e)}")

    def delete_teacher(self):
        selected = self.teachers_tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select a teacher to delete")
            return

        item = self.teachers_tree.item(selected[0])
        teacher_id = item['values'][0]
        teacher_name = item['values'][1]

        if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete teacher {teacher_name}?"):
            try:
                conn = sqlite3.connect(self.db_manager.db_name)
                cursor = conn.cursor()

                # Update courses to remove teacher assignment
                cursor.execute('UPDATE courses SET teacher_id=NULL WHERE teacher_id=?', (teacher_id,))
                # Delete teacher
                cursor.execute('DELETE FROM teachers WHERE teacher_id=?', (teacher_id,))

                conn.commit()
                conn.close()

                messagebox.showinfo("Success", f"Teacher {teacher_name} deleted successfully!")
                self.clear_teacher_form()
                self.load_teachers()
                self.load_teachers_for_combo()
                self.load_courses()

            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete teacher: {str(e)}")

    def clear_teacher_form(self):
        self.teacher_id_entry.delete(0, tk.END)
        self.teacher_name_entry.delete(0, tk.END)
        self.teacher_email_entry.delete(0, tk.END)
        self.teacher_phone_entry.delete(0, tk.END)
        self.teacher_expertise_entry.delete(0, tk.END)

    def on_teacher_select(self, event):
        selected = self.teachers_tree.selection()
        if selected:
            item = self.teachers_tree.item(selected[0])
            values = item['values']

            self.clear_teacher_form()
            self.teacher_id_entry.insert(0, values[0])
            self.teacher_name_entry.insert(0, values[1])
            self.teacher_email_entry.insert(0, values[2])
            self.teacher_phone_entry.insert(0, values[3])
            self.teacher_expertise_entry.insert(0, values[4])

    def load_teachers(self):
        # Clear existing items
        for item in self.teachers_tree.get_children():
            self.teachers_tree.delete(item)

        # Load teachers from database
        conn = sqlite3.connect(self.db_manager.db_name)
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM teachers ORDER BY teacher_id')

        for row in cursor.fetchall():
            self.teachers_tree.insert('', 'end', values=row)

        conn.close()

    def load_teachers_for_combo(self):
        conn = sqlite3.connect(self.db_manager.db_name)
        cursor = conn.cursor()
        cursor.execute('SELECT teacher_id, name FROM teachers ORDER BY name')

        teachers = cursor.fetchall()
        teacher_list = [f"{teacher[0]} - {teacher[1]}" for teacher in teachers]
        teacher_list.insert(0, "")  # Add empty option

        self.course_teacher_combo['values'] = teacher_list

        conn.close()

    # Course Management Methods
    def add_course(self):
        course_id = self.course_id_entry.get().strip()
        course_name = self.course_name_entry.get().strip()
        description = self.course_description_text.get('1.0', tk.END).strip()
        duration = self.course_duration_entry.get().strip()
        teacher_selection = self.course_teacher_combo.get()

        if not all([course_id, course_name, description, duration]):
            messagebox.showerror("Error", "Please fill all required fields")
            return

        teacher_id = None
        if teacher_selection:
            teacher_id = teacher_selection.split(' - ')[0]

        try:
            course = Course(course_id, course_name, description, teacher_id, duration)
            conn = sqlite3.connect(self.db_manager.db_name)
            cursor = conn.cursor()

            cursor.execute('''
                           INSERT INTO courses (course_id, course_name, description, teacher_id, duration)
                           VALUES (?, ?, ?, ?, ?)
                           ''', (course.get_course_id(), course.get_course_name(), course.get_description(),
                                 course.get_teacher_id(), course.get_duration()))

            conn.commit()
            conn.close()

            messagebox.showinfo("Success", f"Course {course_name} added successfully!")
            self.clear_course_form()
            self.load_courses()

        except sqlite3.IntegrityError:
            messagebox.showerror("Error", f"Course ID {course_id} already exists!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add course: {str(e)}")

    def update_course(self):
        selected = self.courses_tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select a course to update")
            return

        course_id = self.course_id_entry.get().strip()
        course_name = self.course_name_entry.get().strip()
        description = self.course_description_text.get('1.0', tk.END).strip()
        duration = self.course_duration_entry.get().strip()
        teacher_selection = self.course_teacher_combo.get()

        if not all([course_id, course_name, description, duration]):
            messagebox.showerror("Error", "Please fill all required fields")
            return

        teacher_id = None
        if teacher_selection:
            teacher_id = teacher_selection.split(' - ')[0]

        try:
            conn = sqlite3.connect(self.db_manager.db_name)
            cursor = conn.cursor()

            cursor.execute('''
                           UPDATE courses
                           SET course_name=?,
                               description=?,
                               teacher_id=?,
                               duration=?
                           WHERE course_id = ?
                           ''', (course_name, description, teacher_id, duration, course_id))

            conn.commit()
            conn.close()

            messagebox.showinfo("Success", f"Course {course_name} updated successfully!")
            self.clear_course_form()
            self.load_courses()

        except Exception as e:
            messagebox.showerror("Error", f"Failed to update course: {str(e)}")

    def delete_course(self):
        selected = self.courses_tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select a course to delete")
            return

        item = self.courses_tree.item(selected[0])
        course_id = item['values'][0]
        course_name = item['values'][1]

        if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete course {course_name}?"):
            try:
                conn = sqlite3.connect(self.db_manager.db_name)
                cursor = conn.cursor()

                # Delete enrollments first
                cursor.execute('DELETE FROM enrollments WHERE course_id=?', (course_id,))
                # Delete course
                cursor.execute('DELETE FROM courses WHERE course_id=?', (course_id,))

                conn.commit()
                conn.close()

                messagebox.showinfo("Success", f"Course {course_name} deleted successfully!")
                self.clear_course_form()
                self.load_courses()

            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete course: {str(e)}")

    def clear_course_form(self):
        self.course_id_entry.delete(0, tk.END)
        self.course_name_entry.delete(0, tk.END)
        self.course_description_text.delete('1.0', tk.END)
        self.course_duration_entry.delete(0, tk.END)
        self.course_teacher_combo.set('')

    def on_course_select(self, event):
        selected = self.courses_tree.selection()
        if selected:
            item = self.courses_tree.item(selected[0])
            values = item['values']

            self.clear_course_form()
            self.course_id_entry.insert(0, values[0])
            self.course_name_entry.insert(0, values[1])
            self.course_duration_entry.insert(0, values[2])
            self.course_description_text.insert('1.0', values[4])

            # Set teacher combo
            if values[3]:  # If teacher is assigned
                conn = sqlite3.connect(self.db_manager.db_name)
                cursor = conn.cursor()
                cursor.execute('SELECT name FROM teachers WHERE teacher_id=?', (values[3],))
                teacher_name = cursor.fetchone()
                if teacher_name:
                    self.course_teacher_combo.set(f"{values[3]} - {teacher_name[0]}")
                conn.close()

    def load_courses(self):
        # Clear existing items
        for item in self.courses_tree.get_children():
            self.courses_tree.delete(item)

        # Load courses from database
        conn = sqlite3.connect(self.db_manager.db_name)
        cursor = conn.cursor()
        cursor.execute('''
                       SELECT c.course_id,
                              c.course_name,
                              c.duration,
                              CASE WHEN t.name IS NULL THEN 'Not Assigned' ELSE t.name END as teacher_name,
                              c.description
                       FROM courses c
                                LEFT JOIN teachers t ON c.teacher_id = t.teacher_id
                       ORDER BY c.course_id
                       ''')

        for row in cursor.fetchall():
            self.courses_tree.insert('', 'end', values=row)

        conn.close()

    # Enrollment Management Methods
    def enroll_student(self):
        student_selection = self.enrollment_student_combo.get()
        course_selection = self.enrollment_course_combo.get()

        if not student_selection or not course_selection:
            messagebox.showerror("Error", "Please select both student and course")
            return

        student_id = student_selection.split(' - ')[0]
        course_id = course_selection.split(' - ')[0]

        try:
            conn = sqlite3.connect(self.db_manager.db_name)
            cursor = conn.cursor()

            cursor.execute('''
                           INSERT INTO enrollments (student_id, course_id, enrollment_date)
                           VALUES (?, ?, ?)
                           ''', (student_id, course_id, datetime.now().strftime("%Y-%m-%d")))

            conn.commit()
            conn.close()

            messagebox.showinfo("Success", "Student enrolled successfully!")
            self.load_enrollments()

        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "Student is already enrolled in this course!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to enroll student: {str(e)}")

    def remove_enrollment(self):
        selected = self.enrollments_tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select an enrollment to remove")
            return

        item = self.enrollments_tree.item(selected[0])
        student_id = item['values'][0]
        course_id = item['values'][2]
        student_name = item['values'][1]
        course_name = item['values'][3]

        if messagebox.askyesno("Confirm Remove",
                               f"Remove enrollment of {student_name} from {course_name}?"):
            try:
                conn = sqlite3.connect(self.db_manager.db_name)
                cursor = conn.cursor()

                cursor.execute('DELETE FROM enrollments WHERE student_id=? AND course_id=?',
                               (student_id, course_id))

                conn.commit()
                conn.close()

                messagebox.showinfo("Success", "Enrollment removed successfully!")
                self.load_enrollments()

            except Exception as e:
                messagebox.showerror("Error", f"Failed to remove enrollment: {str(e)}")

    def refresh_enrollment_combos(self):
        # Load students for combo
        conn = sqlite3.connect(self.db_manager.db_name)
        cursor = conn.cursor()

        cursor.execute('SELECT student_id, name FROM students ORDER BY name')
        students = cursor.fetchall()
        student_list = [f"{student[0]} - {student[1]}" for student in students]
        self.enrollment_student_combo['values'] = student_list

        cursor.execute('SELECT course_id, course_name FROM courses ORDER BY course_name')
        courses = cursor.fetchall()
        course_list = [f"{course[0]} - {course[1]}" for course in courses]
        self.enrollment_course_combo['values'] = course_list

        conn.close()

    def load_enrollments(self):
        # Clear existing items
        for item in self.enrollments_tree.get_children():
            self.enrollments_tree.delete(item)

        # Load enrollments from database
        conn = sqlite3.connect(self.db_manager.db_name)
        cursor = conn.cursor()
        cursor.execute('''
                       SELECT e.student_id,
                              s.name as student_name,
                              e.course_id,
                              c.course_name,
                              e.enrollment_date
                       FROM enrollments e
                                JOIN students s ON e.student_id = s.student_id
                                JOIN courses c ON e.course_id = c.course_id
                       ORDER BY e.enrollment_date DESC
                       ''')

        for row in cursor.fetchall():
            self.enrollments_tree.insert('', 'end', values=row)

        conn.close()

    # Reports Methods
    def generate_report(self):
        report_type = self.report_type_combo.get()

        self.reports_text.delete('1.0', tk.END)

        if report_type == 'All Students with Courses':
            self.generate_students_report()
        elif report_type == 'All Teachers with Courses':
            self.generate_teachers_report()
        elif report_type == 'All Courses with Details':
            self.generate_courses_report()
        elif report_type == 'Detailed Enrollment Report':
            self.generate_enrollment_report()

    def generate_students_report(self):
        conn = sqlite3.connect(self.db_manager.db_name)
        cursor = conn.cursor()

        report = "=" * 80 + "\n"
        report += "STUDENTS REPORT WITH ENROLLED COURSES\n"
        report += "=" * 80 + "\n\n"

        cursor.execute('''
                       SELECT s.student_id, s.name, s.email, s.phone, s.registration_date
                       FROM students s
                       ORDER BY s.student_id
                       ''')

        students = cursor.fetchall()

        for student in students:
            report += f"Student ID: {student[0]}\n"
            report += f"Name: {student[1]}\n"
            report += f"Email: {student[2]}\n"
            report += f"Phone: {student[3]}\n"
            report += f"Registration Date: {student[4]}\n"

            # Get enrolled courses
            cursor.execute('''
                           SELECT c.course_id, c.course_name, e.enrollment_date
                           FROM enrollments e
                                    JOIN courses c ON e.course_id = c.course_id
                           WHERE e.student_id = ?
                           ORDER BY e.enrollment_date
                           ''', (student[0],))

            courses = cursor.fetchall()

            if courses:
                report += "Enrolled Courses:\n"
                for course in courses:
                    report += f"  - {course[0]}: {course[1]} (Enrolled: {course[2]})\n"
            else:
                report += "No courses enrolled\n"

            report += "-" * 50 + "\n\n"

        conn.close()

        self.reports_text.insert('1.0', report)

    def generate_teachers_report(self):
        conn = sqlite3.connect(self.db_manager.db_name)
        cursor = conn.cursor()

        report = "=" * 80 + "\n"
        report += "TEACHERS REPORT WITH ASSIGNED COURSES\n"
        report += "=" * 80 + "\n\n"

        cursor.execute('''
                       SELECT t.teacher_id, t.name, t.email, t.phone, t.expertise, t.hire_date
                       FROM teachers t
                       ORDER BY t.teacher_id
                       ''')

        teachers = cursor.fetchall()

        for teacher in teachers:
            report += f"Teacher ID: {teacher[0]}\n"
            report += f"Name: {teacher[1]}\n"
            report += f"Email: {teacher[2]}\n"
            report += f"Phone: {teacher[3]}\n"
            report += f"Expertise: {teacher[4]}\n"
            report += f"Hire Date: {teacher[5]}\n"

            # Get assigned courses
            cursor.execute('''
                           SELECT c.course_id, c.course_name, c.duration
                           FROM courses c
                           WHERE c.teacher_id = ?
                           ORDER BY c.course_name
                           ''', (teacher[0],))

            courses = cursor.fetchall()

            if courses:
                report += "Assigned Courses:\n"
                for course in courses:
                    report += f"  - {course[0]}: {course[1]} (Duration: {course[2]})\n"
            else:
                report += "No courses assigned\n"

            report += "-" * 50 + "\n\n"

        conn.close()

        self.reports_text.insert('1.0', report)

    def generate_courses_report(self):
        conn = sqlite3.connect(self.db_manager.db_name)
        cursor = conn.cursor()

        report = "=" * 80 + "\n"
        report += "COURSES REPORT WITH DETAILS\n"
        report += "=" * 80 + "\n\n"

        cursor.execute('''
                       SELECT c.course_id,
                              c.course_name,
                              c.description,
                              c.duration,
                              t.name as teacher_name
                       FROM courses c
                                LEFT JOIN teachers t ON c.teacher_id = t.teacher_id
                       ORDER BY c.course_id
                       ''')

        courses = cursor.fetchall()

        for course in courses:
            report += f"Course ID: {course[0]}\n"
            report += f"Course Name: {course[1]}\n"
            report += f"Description: {course[2]}\n"
            report += f"Duration: {course[3]}\n"
            report += f"Teacher: {course[4] if course[4] else 'Not Assigned'}\n"

            # Get enrolled students
            cursor.execute('''
                           SELECT s.student_id, s.name, e.enrollment_date
                           FROM enrollments e
                                    JOIN students s ON e.student_id = s.student_id
                           WHERE e.course_id = ?
                           ORDER BY e.enrollment_date
                           ''', (course[0],))

            students = cursor.fetchall()

            report += f"Total Enrolled Students: {len(students)}\n"

            if students:
                report += "Enrolled Students:\n"
                for student in students:
                    report += f"  - {student[0]}: {student[1]} (Enrolled: {student[2]})\n"
            else:
                report += "No students enrolled\n"

            report += "-" * 50 + "\n\n"

        conn.close()

        self.reports_text.insert('1.0', report)

    def generate_enrollment_report(self):
        conn = sqlite3.connect(self.db_manager.db_name)
        cursor = conn.cursor()

        report = "=" * 80 + "\n"
        report += "DETAILED ENROLLMENT REPORT\n"
        report += "=" * 80 + "\n\n"

        cursor.execute('''
                       SELECT e.enrollment_date,
                              s.student_id,
                              s.name as student_name,
                              c.course_id,
                              c.course_name,
                              t.name as teacher_name
                       FROM enrollments e
                                JOIN students s ON e.student_id = s.student_id
                                JOIN courses c ON e.course_id = c.course_id
                                LEFT JOIN teachers t ON c.teacher_id = t.teacher_id
                       ORDER BY e.enrollment_date DESC, s.name
                       ''')

        enrollments = cursor.fetchall()

        # Summary statistics
        cursor.execute('SELECT COUNT(*) FROM enrollments')
        total_enrollments = cursor.fetchone()[0]

        cursor.execute('SELECT COUNT(DISTINCT student_id) FROM enrollments')
        active_students = cursor.fetchone()[0]

        cursor.execute('SELECT COUNT(DISTINCT course_id) FROM enrollments')
        active_courses = cursor.fetchone()[0]

        report += f"ENROLLMENT SUMMARY:\n"
        report += f"Total Enrollments: {total_enrollments}\n"
        report += f"Active Students: {active_students}\n"
        report += f"Active Courses: {active_courses}\n"
        report += "\n" + "=" * 50 + "\n\n"

        report += "DETAILED ENROLLMENTS:\n\n"

        for enrollment in enrollments:
            report += f"Enrollment Date: {enrollment[0]}\n"
            report += f"Student: {enrollment[1]} - {enrollment[2]}\n"
            report += f"Course: {enrollment[3]} - {enrollment[4]}\n"
            report += f"Teacher: {enrollment[5] if enrollment[5] else 'Not Assigned'}\n"
            report += "-" * 40 + "\n\n"

        conn.close()

        self.reports_text.insert('1.0', report)

    # User Management Methods
    def add_user(self):
        username = self.user_username_entry.get().strip()
        password = self.user_password_entry.get().strip()
        full_name = self.user_fullname_entry.get().strip()
        role = self.user_role_combo.get()

        if not all([username, password, full_name, role]):
            messagebox.showerror("Error", "Please fill all fields")
            return

        if len(password) < 6:
            messagebox.showerror("Error", "Password must be at least 6 characters long")
            return

        try:
            conn = sqlite3.connect(self.db_manager.db_name)
            cursor = conn.cursor()

            password_hash = hashlib.sha256(password.encode()).hexdigest()

            cursor.execute('''
                           INSERT INTO users (username, password_hash, role, full_name)
                           VALUES (?, ?, ?, ?)
                           ''', (username, password_hash, role, full_name))

            conn.commit()
            conn.close()

            messagebox.showinfo("Success", f"User {username} added successfully!")
            self.clear_user_form()
            self.load_users()

        except sqlite3.IntegrityError:
            messagebox.showerror("Error", f"Username {username} already exists!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add user: {str(e)}")

    def update_user(self):
        selected = self.users_tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select a user to update")
            return

        username = self.user_username_entry.get().strip()
        password = self.user_password_entry.get().strip()
        full_name = self.user_fullname_entry.get().strip()
        role = self.user_role_combo.get()

        if not all([username, full_name, role]):
            messagebox.showerror("Error", "Please fill required fields")
            return

        try:
            conn = sqlite3.connect(self.db_manager.db_name)
            cursor = conn.cursor()

            if password:  # If password is provided, update it
                if len(password) < 6:
                    messagebox.showerror("Error", "Password must be at least 6 characters long")
                    return
                password_hash = hashlib.sha256(password.encode()).hexdigest()
                cursor.execute('''
                               UPDATE users
                               SET password_hash=?,
                                   role=?,
                                   full_name=?
                               WHERE username = ?
                               ''', (password_hash, role, full_name, username))
            else:  # Don't update password if not provided
                cursor.execute('''
                               UPDATE users
                               SET role=?,
                                   full_name=?
                               WHERE username = ?
                               ''', (role, full_name, username))

            conn.commit()
            conn.close()

            messagebox.showinfo("Success", f"User {username} updated successfully!")
            self.clear_user_form()
            self.load_users()

        except Exception as e:
            messagebox.showerror("Error", f"Failed to update user: {str(e)}")

    def delete_user(self):
        selected = self.users_tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select a user to delete")
            return

        item = self.users_tree.item(selected[0])
        username = item['values'][0]

        if username == 'admin':
            messagebox.showerror("Error", "Cannot delete the admin user!")
            return

        if username == self.current_user['username']:
            messagebox.showerror("Error", "Cannot delete your own account!")
            return

        if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete user {username}?"):
            try:
                conn = sqlite3.connect(self.db_manager.db_name)
                cursor = conn.cursor()

                cursor.execute('DELETE FROM users WHERE username=?', (username,))

                conn.commit()
                conn.close()

                messagebox.showinfo("Success", f"User {username} deleted successfully!")
                self.clear_user_form()
                self.load_users()

            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete user: {str(e)}")

    def clear_user_form(self):
        self.user_username_entry.delete(0, tk.END)
        self.user_password_entry.delete(0, tk.END)
        self.user_fullname_entry.delete(0, tk.END)
        self.user_role_combo.set('')

    def on_user_select(self, event):
        selected = self.users_tree.selection()
        if selected:
            item = self.users_tree.item(selected[0])
            values = item['values']

            self.clear_user_form()
            self.user_username_entry.insert(0, values[0])
            self.user_fullname_entry.insert(0, values[1])
            self.user_role_combo.set(values[2])
            # Don't populate password for security

    def load_users(self):
        # Clear existing items
        for item in self.users_tree.get_children():
            self.users_tree.delete(item)

        # Load users from database
        conn = sqlite3.connect(self.db_manager.db_name)
        cursor = conn.cursor()
        cursor.execute('SELECT username, full_name, role, created_at FROM users ORDER BY username')

        for row in cursor.fetchall():
            self.users_tree.insert('', 'end', values=row)

        conn.close()

    def run(self):
        self.root.mainloop()


# Main execution
if __name__ == "__main__":
    # Start with login window
    login_app = LoginWindow()
    login_app.run()