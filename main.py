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
while True:
    print("\n1. Додати нового студента")
    print("2. Додати новий курс")
    print("3. Показати список студентів")
    print("4. Показати список курсів")
    print("5. 3aреєструвати студента на курс")
    print("6. Показати студентів на конкретному курсі")
    print("7. Вийти")

    choice = input("Оберіть опцію (1-7): ")

    # Додавання нового студента
    if choice == "1":
        name = input("")
        age = int(input(""))
        major = input("")
        cursor.execute("INSERT INTO students (name, age, major) VALUES (?, ?, ?)", (name, age, major))
        connection.commit()
        print("Студента додано")

    elif choice == "2":
        courses_name = input("")
        insructor = input("")
        cursor.execute("INSERT INTO courses (courses_name, insructor) VALUES (?, ?)", (courses_name, insructor))
        connection.commit()
        print("Курс додано")

    elif choice == "3":
        # Показати список студентів
        students = cursor.execute("SELECT * FROM students").fetchall
        print(students)

    elif choice == "4":
        # Показати список курсів
        courses = cursor.execute("SELECT * FROM courses").fetchall()
        for course in courses:
            print(course)
    elif choice == "5":
        # Зареєструвати студента на курс
        student_id = int(input(""))
        course_id = int(input(""))
        cursor.execute("INSERT INTO students_courses (student_id, course_id) VALUES (?, ?)", (student_id, course_id))
        connection.commit()
        print("Студента зареєстровано на курс")
    elif choice == "6":
        # Показати студентів на конкретному курсі
        course_id = int(input(""))
        students = cursor.execute('''
            SELECT students.id, students.name, students.age, students.major
            FROM students
            JOIN students_courses ON students.id = students_courses.student_id
            WHERE students_courses.course_id = ?
        ''', (course_id,)).fetchall()
        for student in students:
            print(student)
    elif choice == "7":
        break
    else:
        print("Некоректний вибір. Будь ласка, введіть число від 1 до 7.")