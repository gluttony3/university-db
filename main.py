import sqlite3
connection = sqlite3.connect("university.db")
cursor = connection.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS students(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
age INTEGER,
major TEXT )''')

cursor.execute('''CREATE TABLE IF NOT EXISTS courses(
courses_id INTEGER PRIMARY KEY AUTOINCREMENT,
courses_name TEXT,
insructor TEXT 
)''')
cursor.execute('''CREATE TABLE IF NOT EXISTS students_courses(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER,
                course_id INTEGER,
                FOREIGN KEY (student_id) REFERENCES students (id),
                FOREIGN KEY (course_id) REFERENCES courses (course_id)
            )''')