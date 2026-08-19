import customtkinter as ctk
from tkinter import ttk, messagebox, filedialog
import sqlite3
import csv
from datetime import datetime


# ============================================================
# SMART SCHOOL MANAGEMENT SYSTEM
# SINGLE FILE
# ============================================================

APP_NAME = "Smart School Management System"
DB_NAME = "school.db"

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# ============================================================
# DATABASE
# ============================================================

class Database:

    def __init__(self):
        self.conn = sqlite3.connect(DB_NAME)
        self.cursor = self.conn.cursor()
        self.create_tables()

    def create_tables(self):

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                class_name TEXT,
                section TEXT,
                gender TEXT,
                phone TEXT,
                parent_name TEXT,
                parent_phone TEXT,
                email TEXT,
                address TEXT,
                admission_date TEXT
            )
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS teachers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                teacher_id TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                subject TEXT,
                department TEXT,
                phone TEXT,
                email TEXT,
                joining_date TEXT
            )
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS attendance (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT,
                student_name TEXT,
                date TEXT,
                status TEXT
            )
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS fees (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT,
                student_name TEXT,
                total_fee REAL DEFAULT 0,
                paid REAL DEFAULT 0,
                pending REAL DEFAULT 0,
                status TEXT,
                date TEXT
            )
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS exams (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT,
                student_name TEXT,
                subject TEXT,
                marks REAL DEFAULT 0,
                total_marks REAL DEFAULT 100,
                grade TEXT,
                exam_name TEXT
            )
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS timetable (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                class_name TEXT,
                day TEXT,
                period TEXT,
                subject TEXT,
                teacher TEXT
            )
        """)

        # FIXED NOTICES TABLE
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS notices (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                message TEXT,
                date TEXT
            )
        """)

        self.conn.commit()

    def execute(self, query, values=()):
        self.cursor.execute(query, values)
        self.conn.commit()

    def fetchone(self, query, values=()):
        self.cursor.execute(query, values)
        return self.cursor.fetchone()

    def fetchall(self, query, values=()):
        self.cursor.execute(query, values)
        return self.cursor.fetchall()

    def close(self):
        self.conn.close()


# ============================================================
# APPLICATION
# ============================================================

class SmartSchoolApp(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.db = Database()

        # REAL TKINTER WINDOW TITLE
        self.title(APP_NAME)

        self.geometry("1450x850")
        self.minsize(1100, 700)

        self.configure(
            fg_color="#0B1120"
        )

        # IMPORTANT:
        # Create the interface BEFORE changing page title.
        self.create_layout()

        self.show_dashboard()

    # ========================================================
    # LAYOUT
    # ========================================================

    def create_layout(self):

        self.sidebar = ctk.CTkFrame(
            self,
            width=240,
            corner_radius=0,
            fg_color="#111827"
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )

        self.sidebar.pack_propagate(False)

        self.main = ctk.CTkFrame(
            self,
            corner_radius=0,
            fg_color="#0B1120"
        )

        self.main.pack(
            side="right",
            fill="both",
            expand=True
        )

        self.create_sidebar()
        self.create_topbar()

        self.content = ctk.CTkFrame(
            self.main,
            fg_color="transparent"
        )

        self.content.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=20
        )

    # ========================================================
    # SIDEBAR
    # ========================================================

    def create_sidebar(self):

        logo_frame = ctk.CTkFrame(
            self.sidebar,
            fg_color="transparent"
        )

        logo_frame.pack(
            fill="x",
            padx=20,
            pady=25
        )

        ctk.CTkLabel(
            logo_frame,
            text="🏫",
            font=ctk.CTkFont(size=34)
        ).pack(
            side="left"
        )

        ctk.CTkLabel(
            logo_frame,
            text="Smart School",
            font=ctk.CTkFont(
                size=19,
                weight="bold"
            )
        ).pack(
            side="left",
            padx=10
        )

        ctk.CTkLabel(
            self.sidebar,
            text="MAIN MENU",
            text_color="#64748B",
            font=ctk.CTkFont(
                size=11,
                weight="bold"
            )
        ).pack(
            anchor="w",
            padx=25,
            pady=(5, 8)
        )

        self.add_menu_button(
            "🏠   Dashboard",
            self.show_dashboard
        )

        self.add_menu_button(
            "👨‍🎓   Students",
            self.show_students
        )

        self.add_menu_button(
            "👩‍🏫   Teachers",
            self.show_teachers
        )

        self.add_menu_button(
            "📋   Attendance",
            self.show_attendance
        )

        self.add_menu_button(
            "💰   Fees",
            self.show_fees
        )

        self.add_menu_button(
            "📝   Exams & Results",
            self.show_exams
        )

        self.add_menu_button(
            "🕐   Timetable",
            self.show_timetable
        )

        self.add_menu_button(
            "🔔   Notices",
            self.show_notices
        )

        self.add_menu_button(
            "📊   Reports",
            self.show_reports
        )

        bottom = ctk.CTkFrame(
            self.sidebar,
            fg_color="transparent"
        )

        bottom.pack(
            side="bottom",
            fill="x",
            padx=15,
            pady=20
        )

        ctk.CTkButton(
            bottom,
            text="⚙   Settings",
            height=42,
            fg_color="#1E293B",
            hover_color="#334155",
            command=self.show_settings
        ).pack(
            fill="x",
            pady=4
        )

        ctk.CTkButton(
            bottom,
            text="↪   Exit",
            height=42,
            fg_color="#991B1B",
            hover_color="#B91C1C",
            command=self.close_app
        ).pack(
            fill="x",
            pady=4
        )

    def add_menu_button(self, text, command):

        ctk.CTkButton(
            self.sidebar,
            text=text,
            height=43,
            anchor="w",
            fg_color="transparent",
            hover_color="#1E3A5F",
            corner_radius=8,
            font=ctk.CTkFont(size=14),
            command=command
        ).pack(
            fill="x",
            padx=15,
            pady=3
        )

    # ========================================================
    # TOP BAR
    # ========================================================

    def create_topbar(self):

        self.topbar = ctk.CTkFrame(
            self.main,
            height=72,
            corner_radius=0,
            fg_color="#0F172A"
        )

        self.topbar.pack(
            fill="x"
        )

        self.topbar.pack_propagate(False)

        # THIS IS CREATED BEFORE show_dashboard()
        self.page_title = ctk.CTkLabel(
            self.topbar,
            text="Dashboard",
            font=ctk.CTkFont(
                size=24,
                weight="bold"
            )
        )

        self.page_title.pack(
            side="left",
            padx=25
        )

        self.search = ctk.CTkEntry(
            self.topbar,
            width=300,
            height=38,
            placeholder_text="🔍 Search students..."
        )

        self.search.pack(
            side="left",
            padx=20
        )

        ctk.CTkButton(
            self.topbar,
            text="Search",
            width=80,
            command=self.search_students
        ).pack(
            side="left"
        )

        ctk.CTkButton(
            self.topbar,
            text="🔔",
            width=45,
            height=38,
            fg_color="#1E293B",
            hover_color="#334155",
            command=self.show_notices
        ).pack(
            side="right",
            padx=8
        )

        ctk.CTkButton(
            self.topbar,
            text="👤 Admin",
            width=100,
            height=38,
            command=self.show_settings
        ).pack(
            side="right",
            padx=20
        )

    # ========================================================
    # PAGE TITLE
    # ========================================================

    def set_page_title(self, text):

        # SAFE: does not override Tkinter's title()
        self.page_title.configure(
            text=text
        )

    # ========================================================
    # COMMON FUNCTIONS
    # ========================================================

    def clear_content(self):

        for widget in self.content.winfo_children():
            widget.destroy()

    def heading(self, title, subtitle=""):

        frame = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )

        frame.pack(
            fill="x",
            pady=(0, 20)
        )

        ctk.CTkLabel(
            frame,
            text=title,
            font=ctk.CTkFont(
                size=27,
                weight="bold"
            )
        ).pack(
            anchor="w"
        )

        if subtitle:

            ctk.CTkLabel(
                frame,
                text=subtitle,
                text_color="#94A3B8"
            ).pack(
                anchor="w",
                pady=(4, 0)
            )

    def make_card(
        self,
        parent,
        label,
        value,
        icon
    ):

        card = ctk.CTkFrame(
            parent,
            corner_radius=15,
            fg_color="#111827"
        )

        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=6
        )

        ctk.CTkLabel(
            card,
            text=icon,
            font=ctk.CTkFont(size=28)
        ).pack(
            anchor="w",
            padx=20,
            pady=(15, 2)
        )

        ctk.CTkLabel(
            card,
            text=str(value),
            font=ctk.CTkFont(
                size=25,
                weight="bold"
            )
        ).pack(
            anchor="w",
            padx=20
        )

        ctk.CTkLabel(
            card,
            text=label,
            text_color="#94A3B8"
        ).pack(
            anchor="w",
            padx=20,
            pady=(0, 15)
        )

    def create_table(
        self,
        parent,
        columns,
        headings
    ):

        style = ttk.Style()

        try:
            style.theme_use("clam")
        except:
            pass

        style.configure(
            "Treeview",
            background="#111827",
            foreground="#E2E8F0",
            fieldbackground="#111827",
            rowheight=38,
            borderwidth=0
        )

        style.configure(
            "Treeview.Heading",
            background="#1E293B",
            foreground="white",
            font=("Arial", 10, "bold")
        )

        style.map(
            "Treeview",
            background=[
                ("selected", "#2563EB")
            ]
        )

        tree = ttk.Treeview(
            parent,
            columns=columns,
            show="headings"
        )

        for column, heading in zip(
            columns,
            headings
        ):

            tree.heading(
                column,
                text=heading
            )

            tree.column(
                column,
                width=140,
                anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            parent,
            orient="vertical",
            command=tree.yview
        )

        tree.configure(
            yscrollcommand=scrollbar.set
        )

        tree.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        return tree

    # ========================================================
    # DASHBOARD
    # ========================================================

    def show_dashboard(self):

        self.clear_content()
        self.set_page_title("Dashboard")

        self.heading(
            "Welcome back, Admin 👋",
            "Here's what's happening in your school today."
        )

        stats = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )

        stats.pack(
            fill="x"
        )

        students = self.db.fetchone(
            "SELECT COUNT(*) FROM students"
        )[0]

        teachers = self.db.fetchone(
            "SELECT COUNT(*) FROM teachers"
        )[0]

        classes = self.db.fetchone(
            "SELECT COUNT(DISTINCT class_name) FROM students"
        )[0]

        attendance = self.db.fetchone(
            "SELECT COUNT(*) FROM attendance WHERE status='Present'"
        )[0]

        self.make_card(
            stats,
            "Total Students",
            students,
            "👨‍🎓"
        )

        self.make_card(
            stats,
            "Total Teachers",
            teachers,
            "👩‍🏫"
        )

        self.make_card(
            stats,
            "Classes",
            classes,
            "🏫"
        )

        self.make_card(
            stats,
            "Present Records",
            attendance,
            "📋"
        )

        lower = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )

        lower.pack(
            fill="both",
            expand=True,
            pady=20
        )

        recent = ctk.CTkFrame(
            lower,
            corner_radius=15,
            fg_color="#111827"
        )

        recent.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 10)
        )

        ctk.CTkLabel(
            recent,
            text="Recent Students",
            font=ctk.CTkFont(
                size=19,
                weight="bold"
            )
        ).pack(
            anchor="w",
            padx=20,
            pady=20
        )

        tree = self.create_table(
            recent,
            (
                "student_id",
                "name",
                "class",
                "section"
            ),
            (
                "Student ID",
                "Name",
                "Class",
                "Section"
            )
        )

        rows = self.db.fetchall("""
            SELECT student_id,
                   name,
                   class_name,
                   section
            FROM students
            ORDER BY id DESC
            LIMIT 8
        """)

        for row in rows:
            tree.insert(
                "",
                "end",
                values=row
            )

        notice_frame = ctk.CTkFrame(
            lower,
            width=330,
            corner_radius=15,
            fg_color="#111827"
        )

        notice_frame.pack(
            side="right",
            fill="y"
        )

        notice_frame.pack_propagate(False)

        ctk.CTkLabel(
            notice_frame,
            text="🔔 Notifications",
            font=ctk.CTkFont(
                size=19,
                weight="bold"
            )
        ).pack(
            anchor="w",
            padx=20,
            pady=20
        )

        messages = [
            "Parent meeting tomorrow",
            "Mid-term exams coming soon",
            "Fee deadline approaching",
            "New timetable published",
            "Annual day registration open"
        ]

        for message in messages:

            item = ctk.CTkFrame(
                notice_frame,
                corner_radius=10,
                fg_color="#1E293B"
            )

            item.pack(
                fill="x",
                padx=15,
                pady=5
            )

            ctk.CTkLabel(
                item,
                text="🔔",
                font=ctk.CTkFont(size=16)
            ).pack(
                side="left",
                padx=10,
                pady=12
            )

            ctk.CTkLabel(
                item,
                text=message,
                anchor="w"
            ).pack(
                side="left"
            )

    # ========================================================
    # STUDENTS
    # ========================================================

    def show_students(self):

        self.clear_content()
        self.set_page_title("Students")

        self.heading(
            "Student Management",
            "Add, edit, delete and manage student information."
        )

        toolbar = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )

        toolbar.pack(
            fill="x",
            pady=(0, 12)
        )

        ctk.CTkButton(
            toolbar,
            text="＋ Add Student",
            command=self.add_student
        ).pack(
            side="left"
        )

        ctk.CTkButton(
            toolbar,
            text="↻ Refresh",
            fg_color="#334155",
            command=self.show_students
        ).pack(
            side="left",
            padx=10
        )

        frame = ctk.CTkFrame(
            self.content,
            corner_radius=15,
            fg_color="#111827"
        )

        frame.pack(
            fill="both",
            expand=True
        )

        tree = self.create_table(
            frame,
            (
                "id",
                "name",
                "class",
                "section",
                "gender",
                "phone"
            ),
            (
                "Student ID",
                "Name",
                "Class",
                "Section",
                "Gender",
                "Phone"
            )
        )

        rows = self.db.fetchall("""
            SELECT student_id,
                   name,
                   class_name,
                   section,
                   gender,
                   phone
            FROM students
            ORDER BY id DESC
        """)

        for row in rows:

            tree.insert(
                "",
                "end",
                values=row
            )

        buttons = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )

        buttons.pack(
            fill="x",
            pady=10
        )

        ctk.CTkButton(
            buttons,
            text="✏ Edit Selected",
            command=lambda: self.edit_student(tree)
        ).pack(
            side="left",
            padx=5
        )

        ctk.CTkButton(
            buttons,
            text="🗑 Delete Selected",
            fg_color="#991B1B",
            hover_color="#B91C1C",
            command=lambda: self.delete_student(tree)
        ).pack(
            side="left",
            padx=5
        )

    def add_student(self):

        self.student_form()

    def student_form(self, old_data=None):

        window = ctk.CTkToplevel(self)

        window.title(
            "Student Information"
        )

        window.geometry(
            "650x720"
        )

        window.grab_set()

        ctk.CTkLabel(
            window,
            text="Student Information",
            font=ctk.CTkFont(
                size=24,
                weight="bold"
            )
        ).pack(
            pady=20
        )

        fields = [
            ("Student ID", "student_id"),
            ("Full Name", "name"),
            ("Class", "class_name"),
            ("Section", "section"),
            ("Gender", "gender"),
            ("Phone", "phone"),
            ("Parent Name", "parent_name"),
            ("Parent Phone", "parent_phone"),
            ("Email", "email"),
            ("Address", "address")
        ]

        entries = {}

        for label, key in fields:

            row = ctk.CTkFrame(
                window,
                fg_color="transparent"
            )

            row.pack(
                fill="x",
                padx=40,
                pady=5
            )

            ctk.CTkLabel(
                row,
                text=label,
                width=130,
                anchor="w"
            ).pack(
                side="left"
            )

            entry = ctk.CTkEntry(
                row,
                height=36
            )

            entry.pack(
                side="right",
                fill="x",
                expand=True
            )

            entries[key] = entry

        if old_data:

            for key in entries:

                if key in old_data:

                    entries[key].insert(
                        0,
                        old_data[key]
                    )

        def save():

            data = {
                key: entry.get().strip()
                for key, entry in entries.items()
            }

            if not data["student_id"]:
                messagebox.showwarning(
                    "Missing",
                    "Student ID is required."
                )
                return

            if not data["name"]:
                messagebox.showwarning(
                    "Missing",
                    "Student name is required."
                )
                return

            try:

                if old_data:

                    self.db.execute("""
                        UPDATE students
                        SET student_id=?,
                            name=?,
                            class_name=?,
                            section=?,
                            gender=?,
                            phone=?,
                            parent_name=?,
                            parent_phone=?,
                            email=?,
                            address=?
                        WHERE student_id=?
                    """, (
                        data["student_id"],
                        data["name"],
                        data["class_name"],
                        data["section"],
                        data["gender"],
                        data["phone"],
                        data["parent_name"],
                        data["parent_phone"],
                        data["email"],
                        data["address"],
                        old_data["student_id"]
                    ))

                else:

                    self.db.execute("""
                        INSERT INTO students (
                            student_id,
                            name,
                            class_name,
                            section,
                            gender,
                            phone,
                            parent_name,
                            parent_phone,
                            email,
                            address,
                            admission_date
                        )
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """, (
                        data["student_id"],
                        data["name"],
                        data["class_name"],
                        data["section"],
                        data["gender"],
                        data["phone"],
                        data["parent_name"],
                        data["parent_phone"],
                        data["email"],
                        data["address"],
                        datetime.now().strftime("%Y-%m-%d")
                    ))

                window.destroy()
                self.show_students()

                messagebox.showinfo(
                    "Success",
                    "Student saved successfully."
                )

            except sqlite3.IntegrityError:

                messagebox.showerror(
                    "Error",
                    "Student ID already exists."
                )

        ctk.CTkButton(
            window,
            text="Save Student",
            height=45,
            command=save
        ).pack(
            fill="x",
            padx=40,
            pady=25
        )

    def edit_student(self, tree):

        selected = tree.selection()

        if not selected:

            messagebox.showwarning(
                "Select Student",
                "Please select a student."
            )

            return

        student_id = tree.item(
            selected[0]
        )["values"][0]

        row = self.db.fetchone(
            "SELECT * FROM students WHERE student_id=?",
            (student_id,)
        )

        if not row:
            return

        old_data = {
            "student_id": row[1],
            "name": row[2],
            "class_name": row[3],
            "section": row[4],
            "gender": row[5],
            "phone": row[6],
            "parent_name": row[7],
            "parent_phone": row[8],
            "email": row[9],
            "address": row[10]
        }

        self.student_form(
            old_data
        )

    def delete_student(self, tree):

        selected = tree.selection()

        if not selected:

            messagebox.showwarning(
                "Select Student",
                "Please select a student."
            )

            return

        values = tree.item(
            selected[0]
        )["values"]

        if messagebox.askyesno(
            "Delete Student",
            f"Delete {values[1]}?"
        ):

            self.db.execute(
                "DELETE FROM students WHERE student_id=?",
                (values[0],)
            )

            self.show_students()

    # ========================================================
    # TEACHERS
    # ========================================================

    def show_teachers(self):

        self.clear_content()
        self.set_page_title("Teachers")

        self.heading(
            "Teacher Management",
            "Manage school faculty."
        )

        ctk.CTkButton(
            self.content,
            text="＋ Add Teacher",
            command=self.add_teacher
        ).pack(
            anchor="w",
            pady=(0, 12)
        )

        frame = ctk.CTkFrame(
            self.content,
            corner_radius=15,
            fg_color="#111827"
        )

        frame.pack(
            fill="both",
            expand=True
        )

        tree = self.create_table(
            frame,
            (
                "id",
                "name",
                "subject",
                "department",
                "phone",
                "email"
            ),
            (
                "Teacher ID",
                "Name",
                "Subject",
                "Department",
                "Phone",
                "Email"
            )
        )

        rows = self.db.fetchall("""
            SELECT teacher_id,
                   name,
                   subject,
                   department,
                   phone,
                   email
            FROM teachers
            ORDER BY id DESC
        """)

        for row in rows:

            tree.insert(
                "",
                "end",
                values=row
            )

    def add_teacher(self):

        window = ctk.CTkToplevel(self)

        window.title(
            "Add Teacher"
        )

        window.geometry(
            "550x550"
        )

        window.grab_set()

        ctk.CTkLabel(
            window,
            text="Add Teacher",
            font=ctk.CTkFont(
                size=24,
                weight="bold"
            )
        ).pack(
            pady=25
        )

        fields = [
            ("Teacher ID", "teacher_id"),
            ("Name", "name"),
            ("Subject", "subject"),
            ("Department", "department"),
            ("Phone", "phone"),
            ("Email", "email")
        ]

        entries = {}

        for label, key in fields:

            row = ctk.CTkFrame(
                window,
                fg_color="transparent"
            )

            row.pack(
                fill="x",
                padx=40,
                pady=6
            )

            ctk.CTkLabel(
                row,
                text=label,
                width=120
            ).pack(
                side="left"
            )

            entry = ctk.CTkEntry(row)

            entry.pack(
                side="right",
                fill="x",
                expand=True
            )

            entries[key] = entry

        def save():

            teacher_id = entries["teacher_id"].get().strip()
            name = entries["name"].get().strip()

            if not teacher_id or not name:

                messagebox.showwarning(
                    "Missing",
                    "Teacher ID and name are required."
                )

                return

            try:

                self.db.execute("""
                    INSERT INTO teachers (
                        teacher_id,
                        name,
                        subject,
                        department,
                        phone,
                        email,
                        joining_date
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (
                    teacher_id,
                    name,
                    entries["subject"].get(),
                    entries["department"].get(),
                    entries["phone"].get(),
                    entries["email"].get(),
                    datetime.now().strftime("%Y-%m-%d")
                ))

                window.destroy()
                self.show_teachers()

            except sqlite3.IntegrityError:

                messagebox.showerror(
                    "Error",
                    "Teacher ID already exists."
                )

        ctk.CTkButton(
            window,
            text="Save Teacher",
            height=45,
            command=save
        ).pack(
            fill="x",
            padx=40,
            pady=25
        )

    # ========================================================
    # ATTENDANCE
    # ========================================================

    def show_attendance(self):

        self.clear_content()
        self.set_page_title("Attendance")

        self.heading(
            "Attendance",
            "Track daily student attendance."
        )

        ctk.CTkButton(
            self.content,
            text="＋ Mark Attendance",
            command=self.mark_attendance
        ).pack(
            anchor="w",
            pady=(0, 12)
        )

        frame = ctk.CTkFrame(
            self.content,
            corner_radius=15,
            fg_color="#111827"
        )

        frame.pack(
            fill="both",
            expand=True
        )

        tree = self.create_table(
            frame,
            (
                "student_id",
                "student",
                "date",
                "status"
            ),
            (
                "Student ID",
                "Student Name",
                "Date",
                "Status"
            )
        )

        rows = self.db.fetchall("""
            SELECT student_id,
                   student_name,
                   date,
                   status
            FROM attendance
            ORDER BY id DESC
        """)

        for row in rows:

            tree.insert(
                "",
                "end",
                values=row
            )

    def mark_attendance(self):

        window = ctk.CTkToplevel(self)

        window.title(
            "Mark Attendance"
        )

        window.geometry(
            "500x400"
        )

        window.grab_set()

        ctk.CTkLabel(
            window,
            text="Mark Attendance",
            font=ctk.CTkFont(
                size=24,
                weight="bold"
            )
        ).pack(
            pady=25
        )

        students = self.db.fetchall("""
            SELECT student_id, name
            FROM students
            ORDER BY name
        """)

        student_box = ctk.CTkComboBox(
            window,
            values=[
                f"{sid} - {name}"
                for sid, name in students
            ],
            width=350
        )

        student_box.pack(
            pady=15
        )

        status_box = ctk.CTkComboBox(
            window,
            values=[
                "Present",
                "Absent",
                "Late"
            ],
            width=350
        )

        status_box.set(
            "Present"
        )

        status_box.pack(
            pady=15
        )

        def save():

            selected = student_box.get()

            if not selected:

                messagebox.showwarning(
                    "Missing",
                    "Select a student."
                )

                return

            student_id = selected.split(
                " - "
            )[0]

            student = self.db.fetchone(
                "SELECT name FROM students WHERE student_id=?",
                (student_id,)
            )

            self.db.execute("""
                INSERT INTO attendance (
                    student_id,
                    student_name,
                    date,
                    status
                )
                VALUES (?, ?, ?, ?)
            """, (
                student_id,
                student[0],
                datetime.now().strftime("%Y-%m-%d"),
                status_box.get()
            ))

            window.destroy()
            self.show_attendance()

        ctk.CTkButton(
            window,
            text="Save Attendance",
            height=45,
            command=save
        ).pack(
            fill="x",
            padx=50,
            pady=25
        )

    # ========================================================
    # FEES
    # ========================================================

    def show_fees(self):

        self.clear_content()
        self.set_page_title("Fees")

        self.heading(
            "Fee Management",
            "Manage student fee payments."
        )

        ctk.CTkButton(
            self.content,
            text="＋ Add Fee Record",
            command=self.add_fee
        ).pack(
            anchor="w",
            pady=(0, 12)
        )

        frame = ctk.CTkFrame(
            self.content,
            corner_radius=15,
            fg_color="#111827"
        )

        frame.pack(
            fill="both",
            expand=True
        )

        tree = self.create_table(
            frame,
            (
                "student_id",
                "student",
                "total",
                "paid",
                "pending",
                "status"
            ),
            (
                "Student ID",
                "Student",
                "Total Fee",
                "Paid",
                "Pending",
                "Status"
            )
        )

        rows = self.db.fetchall("""
            SELECT student_id,
                   student_name,
                   total_fee,
                   paid,
                   pending,
                   status
            FROM fees
            ORDER BY id DESC
        """)

        for row in rows:

            tree.insert(
                "",
                "end",
                values=row
            )

    def add_fee(self):

        window = ctk.CTkToplevel(self)

        window.title(
            "Add Fee"
        )

        window.geometry(
            "500x500"
        )

        window.grab_set()

        ctk.CTkLabel(
            window,
            text="Fee Record",
            font=ctk.CTkFont(
                size=24,
                weight="bold"
            )
        ).pack(
            pady=25
        )

        students = self.db.fetchall(
            "SELECT student_id, name FROM students"
        )

        student_box = ctk.CTkComboBox(
            window,
            values=[
                f"{sid} - {name}"
                for sid, name in students
            ],
            width=350
        )

        student_box.pack(
            pady=10
        )

        total = ctk.CTkEntry(
            window,
            width=350,
            placeholder_text="Total Fee"
        )

        total.pack(
            pady=10
        )

        paid = ctk.CTkEntry(
            window,
            width=350,
            placeholder_text="Paid Amount"
        )

        paid.pack(
            pady=10
        )

        def save():

            selected = student_box.get()

            if not selected:
                return

            try:

                total_fee = float(
                    total.get()
                )

                paid_fee = float(
                    paid.get()
                )

            except ValueError:

                messagebox.showerror(
                    "Error",
                    "Enter valid amounts."
                )

                return

            student_id = selected.split(
                " - "
            )[0]

            student = self.db.fetchone(
                "SELECT name FROM students WHERE student_id=?",
                (student_id,)
            )

            pending = max(
                0,
                total_fee - paid_fee
            )

            status = (
                "Paid"
                if pending == 0
                else "Pending"
            )

            self.db.execute("""
                INSERT INTO fees (
                    student_id,
                    student_name,
                    total_fee,
                    paid,
                    pending,
                    status,
                    date
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                student_id,
                student[0],
                total_fee,
                paid_fee,
                pending,
                status,
                datetime.now().strftime("%Y-%m-%d")
            ))

            window.destroy()
            self.show_fees()

        ctk.CTkButton(
            window,
            text="Save Fee",
            height=45,
            command=save
        ).pack(
            fill="x",
            padx=50,
            pady=25
        )

    # ========================================================
    # EXAMS
    # ========================================================

    def show_exams(self):

        self.clear_content()
        self.set_page_title("Exams & Results")

        self.heading(
            "Exams & Results",
            "Manage student examination results."
        )

        ctk.CTkButton(
            self.content,
            text="＋ Add Result",
            command=self.add_exam
        ).pack(
            anchor="w",
            pady=(0, 12)
        )

        frame = ctk.CTkFrame(
            self.content,
            corner_radius=15,
            fg_color="#111827"
        )

        frame.pack(
            fill="both",
            expand=True
        )

        tree = self.create_table(
            frame,
            (
                "student_id",
                "student",
                "subject",
                "marks",
                "total",
                "grade",
                "exam"
            ),
            (
                "Student ID",
                "Student",
                "Subject",
                "Marks",
                "Total",
                "Grade",
                "Exam"
            )
        )

        rows = self.db.fetchall("""
            SELECT student_id,
                   student_name,
                   subject,
                   marks,
                   total_marks,
                   grade,
                   exam_name
            FROM exams
            ORDER BY id DESC
        """)

        for row in rows:

            tree.insert(
                "",
                "end",
                values=row
            )

    def add_exam(self):

        window = ctk.CTkToplevel(self)

        window.title(
            "Add Result"
        )

        window.geometry(
            "550x600"
        )

        window.grab_set()

        ctk.CTkLabel(
            window,
            text="Add Examination Result",
            font=ctk.CTkFont(
                size=24,
                weight="bold"
            )
        ).pack(
            pady=20
        )

        students = self.db.fetchall(
            "SELECT student_id, name FROM students"
        )

        student_box = ctk.CTkComboBox(
            window,
            values=[
                f"{sid} - {name}"
                for sid, name in students
            ],
            width=380
        )

        student_box.pack(
            pady=8
        )

        subject = ctk.CTkEntry(
            window,
            width=380,
            placeholder_text="Subject"
        )

        subject.pack(
            pady=8
        )

        exam = ctk.CTkEntry(
            window,
            width=380,
            placeholder_text="Exam Name"
        )

        exam.pack(
            pady=8
        )

        marks = ctk.CTkEntry(
            window,
            width=380,
            placeholder_text="Marks Obtained"
        )

        marks.pack(
            pady=8
        )

        total = ctk.CTkEntry(
            window,
            width=380,
            placeholder_text="Total Marks"
        )

        total.pack(
            pady=8
        )

        def save():

            try:

                selected = student_box.get()

                if not selected:
                    raise ValueError

                student_id = selected.split(
                    " - "
                )[0]

                student = self.db.fetchone(
                    "SELECT name FROM students WHERE student_id=?",
                    (student_id,)
                )

                obtained = float(
                    marks.get()
                )

                total_marks = float(
                    total.get()
                )

                percentage = (
                    obtained /
                    total_marks
                ) * 100

                if percentage >= 90:
                    grade = "A+"
                elif percentage >= 80:
                    grade = "A"
                elif percentage >= 70:
                    grade = "B"
                elif percentage >= 60:
                    grade = "C"
                elif percentage >= 50:
                    grade = "D"
                else:
                    grade = "F"

                self.db.execute("""
                    INSERT INTO exams (
                        student_id,
                        student_name,
                        subject,
                        marks,
                        total_marks,
                        grade,
                        exam_name
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (
                    student_id,
                    student[0],
                    subject.get(),
                    obtained,
                    total_marks,
                    grade,
                    exam.get()
                ))

                window.destroy()
                self.show_exams()

            except Exception:

                messagebox.showerror(
                    "Error",
                    "Please enter valid result information."
                )

        ctk.CTkButton(
            window,
            text="Save Result",
            height=45,
            command=save
        ).pack(
            fill="x",
            padx=50,
            pady=20
        )

    # ========================================================
    # TIMETABLE
    # ========================================================

    def show_timetable(self):

        self.clear_content()
        self.set_page_title("Timetable")

        self.heading(
            "Class Timetable",
            "Manage daily class schedules."
        )

        ctk.CTkButton(
            self.content,
            text="＋ Add Period",
            command=self.add_timetable
        ).pack(
            anchor="w",
            pady=(0, 12)
        )

        frame = ctk.CTkFrame(
            self.content,
            corner_radius=15,
            fg_color="#111827"
        )

        frame.pack(
            fill="both",
            expand=True
        )

        tree = self.create_table(
            frame,
            (
                "class",
                "day",
                "period",
                "subject",
                "teacher"
            ),
            (
                "Class",
                "Day",
                "Period",
                "Subject",
                "Teacher"
            )
        )

        rows = self.db.fetchall("""
            SELECT class_name,
                   day,
                   period,
                   subject,
                   teacher
            FROM timetable
            ORDER BY id DESC
        """)

        for row in rows:

            tree.insert(
                "",
                "end",
                values=row
            )

    def add_timetable(self):

        window = ctk.CTkToplevel(self)

        window.title(
            "Add Timetable"
        )

        window.geometry(
            "500x550"
        )

        window.grab_set()

        ctk.CTkLabel(
            window,
            text="Add Timetable",
            font=ctk.CTkFont(
                size=24,
                weight="bold"
            )
        ).pack(
            pady=25
        )

        class_entry = ctk.CTkEntry(
            window,
            width=350,
            placeholder_text="Class"
        )

        class_entry.pack(
            pady=8
        )

        day = ctk.CTkComboBox(
            window,
            values=[
                "Monday",
                "Tuesday",
                "Wednesday",
                "Thursday",
                "Friday",
                "Saturday"
            ],
            width=350
        )

        day.pack(
            pady=8
        )

        period = ctk.CTkEntry(
            window,
            width=350,
            placeholder_text="Period"
        )

        period.pack(
            pady=8
        )

        subject = ctk.CTkEntry(
            window,
            width=350,
            placeholder_text="Subject"
        )

        subject.pack(
            pady=8
        )

        teacher = ctk.CTkEntry(
            window,
            width=350,
            placeholder_text="Teacher"
        )

        teacher.pack(
            pady=8
        )

        def save():

            self.db.execute("""
                INSERT INTO timetable (
                    class_name,
                    day,
                    period,
                    subject,
                    teacher
                )
                VALUES (?, ?, ?, ?, ?)
            """, (
                class_entry.get(),
                day.get(),
                period.get(),
                subject.get(),
                teacher.get()
            ))

            window.destroy()
            self.show_timetable()

        ctk.CTkButton(
            window,
            text="Save Period",
            height=45,
            command=save
        ).pack(
            fill="x",
            padx=50,
            pady=25
        )

    # ========================================================
    # NOTICES
    # ========================================================

    def show_notices(self):

        self.clear_content()
        self.set_page_title("Notices")

        self.heading(
            "School Notices",
            "Important school announcements."
        )

        ctk.CTkButton(
            self.content,
            text="＋ Create Notice",
            command=self.add_notice
        ).pack(
            anchor="w",
            pady=(0, 15)
        )

        rows = self.db.fetchall("""
            SELECT title,
                   message,
                   date
            FROM notices
            ORDER BY id DESC
        """)

        for title, message, date in rows:

            card = ctk.CTkFrame(
                self.content,
                corner_radius=14,
                fg_color="#111827"
            )

            card.pack(
                fill="x",
                pady=6
            )

            ctk.CTkLabel(
                card,
                text="📢  " + title,
                font=ctk.CTkFont(
                    size=17,
                    weight="bold"
                )
            ).pack(
                anchor="w",
                padx=20,
                pady=(15, 5)
            )

            ctk.CTkLabel(
                card,
                text=message,
                wraplength=950,
                justify="left",
                text_color="#CBD5E1"
            ).pack(
                anchor="w",
                padx=20,
                pady=5
            )

            ctk.CTkLabel(
                card,
                text=date,
                text_color="#64748B"
            ).pack(
                anchor="w",
                padx=20,
                pady=(0, 15)
            )

    def add_notice(self):

        window = ctk.CTkToplevel(self)

        window.title(
            "Create Notice"
        )

        window.geometry(
            "550x500"
        )

        window.grab_set()

        ctk.CTkLabel(
            window,
            text="Create Notice",
            font=ctk.CTkFont(
                size=24,
                weight="bold"
            )
        ).pack(
            pady=25
        )

        title_entry = ctk.CTkEntry(
            window,
            width=400,
            placeholder_text="Notice title"
        )

        title_entry.pack(
            pady=10
        )

        message_entry = ctk.CTkTextbox(
            window,
            width=400,
            height=180
        )

        message_entry.pack(
            pady=10
        )

        def save():

            title = title_entry.get().strip()

            message = message_entry.get(
                "1.0",
                "end"
            ).strip()

            if not title:

                messagebox.showwarning(
                    "Missing",
                    "Enter a notice title."
                )

                return

            self.db.execute("""
                INSERT INTO notices (
                    title,
                    message,
                    date
                )
                VALUES (?, ?, ?)
            """, (
                title,
                message,
                datetime.now().strftime("%Y-%m-%d")
            ))

            window.destroy()
            self.show_notices()

        ctk.CTkButton(
            window,
            text="Publish Notice",
            height=45,
            command=save
        ).pack(
            fill="x",
            padx=50,
            pady=20
        )

    # ========================================================
    # REPORTS
    # ========================================================

    def show_reports(self):

        self.clear_content()
        self.set_page_title("Reports")

        self.heading(
            "Reports & Analytics",
            "View school statistics and export CSV files."
        )

        stats = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )

        stats.pack(
            fill="x"
        )

        students = self.db.fetchone(
            "SELECT COUNT(*) FROM students"
        )[0]

        teachers = self.db.fetchone(
            "SELECT COUNT(*) FROM teachers"
        )[0]

        fees = self.db.fetchone(
            "SELECT COALESCE(SUM(paid),0) FROM fees"
        )[0]

        attendance = self.db.fetchone(
            "SELECT COUNT(*) FROM attendance"
        )[0]

        self.make_card(
            stats,
            "Students",
            students,
            "👨‍🎓"
        )

        self.make_card(
            stats,
            "Teachers",
            teachers,
            "👩‍🏫"
        )

        self.make_card(
            stats,
            "Fees Collected",
            f"₹{fees:,.0f}",
            "💰"
        )

        self.make_card(
            stats,
            "Attendance Records",
            attendance,
            "📋"
        )

        export_frame = ctk.CTkFrame(
            self.content,
            corner_radius=15,
            fg_color="#111827"
        )

        export_frame.pack(
            fill="both",
            expand=True,
            pady=20
        )

        ctk.CTkLabel(
            export_frame,
            text="Export Reports",
            font=ctk.CTkFont(
                size=20,
                weight="bold"
            )
        ).pack(
            anchor="w",
            padx=25,
            pady=25
        )

        for table_name in [
            "students",
            "teachers",
            "attendance",
            "fees",
            "exams"
        ]:

            ctk.CTkButton(
                export_frame,
                text=f"📤 Export {table_name.title()}",
                width=230,
                command=lambda t=table_name:
                    self.export_csv(t)
            ).pack(
                anchor="w",
                padx=25,
                pady=5
            )

    def export_csv(self, table_name):

        rows = self.db.fetchall(
            f"SELECT * FROM {table_name}"
        )

        if not rows:

            messagebox.showinfo(
                "No Data",
                "There is no data to export."
            )

            return

        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[
                ("CSV Files", "*.csv")
            ],
            initialfile=f"{table_name}_report.csv"
        )

        if not filename:
            return

        with open(
            filename,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                description[0]
                for description in self.db.cursor.description
            ])

            writer.writerows(
                rows
            )

        messagebox.showinfo(
            "Success",
            "CSV exported successfully."
        )

    # ========================================================
    # SEARCH
    # ========================================================

    def search_students(self):

        query = self.search.get().strip()

        if not query:

            self.show_students()
            return

        rows = self.db.fetchall("""
            SELECT student_id,
                   name,
                   class_name,
                   section,
                   gender,
                   phone
            FROM students
            WHERE student_id LIKE ?
               OR name LIKE ?
               OR class_name LIKE ?
               OR section LIKE ?
            ORDER BY name
        """, (
            f"%{query}%",
            f"%{query}%",
            f"%{query}%",
            f"%{query}%"
        ))

        self.clear_content()
        self.set_page_title("Search Results")

        self.heading(
            "Search Results",
            f"Results for: {query}"
        )

        frame = ctk.CTkFrame(
            self.content,
            corner_radius=15,
            fg_color="#111827"
        )

        frame.pack(
            fill="both",
            expand=True
        )

        tree = self.create_table(
            frame,
            (
                "id",
                "name",
                "class",
                "section",
                "gender",
                "phone"
            ),
            (
                "Student ID",
                "Name",
                "Class",
                "Section",
                "Gender",
                "Phone"
            )
        )

        for row in rows:

            tree.insert(
                "",
                "end",
                values=row
            )

    # ========================================================
    # SETTINGS
    # ========================================================

    def show_settings(self):

        self.clear_content()
        self.set_page_title("Settings")

        self.heading(
            "Settings",
            "Application preferences."
        )

        frame = ctk.CTkFrame(
            self.content,
            corner_radius=15,
            fg_color="#111827"
        )

        frame.pack(
            fill="x",
            pady=10
        )

        ctk.CTkLabel(
            frame,
            text="Appearance",
            font=ctk.CTkFont(
                size=19,
                weight="bold"
            )
        ).pack(
            anchor="w",
            padx=25,
            pady=(25, 10)
        )

        mode = ctk.CTkOptionMenu(
            frame,
            values=[
                "Dark",
                "Light",
                "System"
            ],
            command=ctk.set_appearance_mode
        )

        mode.set("Dark")

        mode.pack(
            anchor="w",
            padx=25,
            pady=(0, 25)
        )

    # ========================================================
    # CLOSE
    # ========================================================

    def close_app(self):

        if messagebox.askyesno(
            "Exit",
            "Are you sure you want to exit?"
        ):

            self.db.close()
            self.destroy()


# ============================================================
# START
# ============================================================

if __name__ == "__main__":

    app = SmartSchoolApp()

    app.protocol(
        "WM_DELETE_WINDOW",
        app.close_app
    )

    app.mainloop()