#new connetcion file 
import mysql.connector  # MySQL se connect karne ke liye


def connect():
    # Database se connection banata hai
    return mysql.connector.connect(
        host="localhost",  # Apna PC
        user="root",  # Username
        password="My@612ReNFbR@8g4DOD7Y1@1",  # Password
        database="gpa_portal",  # Database ka naam
    )


def view_marks():
    db = connect()  # Connect kiya
    cur = db.cursor()  # Query chalane wala tool

    # 3 tables jor kar marks laye
    cur.execute("""
        SELECT s.name, s.reg_no, c.course_name, m.hours_studied, m.marks
        FROM marks m
        INNER JOIN students s ON m.std_id = s.std_id
        INNER JOIN courses c ON m.course_id = c.course_id
        ORDER BY s.name
    """)
    rows = cur.fetchall()  # Saare records liye

    if not rows:  # Kuch na mile to
        print("\nNo marks records found.")
        db.close()  # Band kiya
        return

    print("\nName | Reg No | Course | Hours | Marks")
    for name, reg, course, hours, marks in rows:
        print(name, "|", reg, "|", course, "|", hours, "|", marks)  # Har row print ki

    db.close()  # Connection band kiya


def course_averages():
    db = connect()  # Connect kiya
    cur = db.cursor()  # Tool banaya

    # Har course ka average nikala
    cur.execute("""
        SELECT c.course_name, AVG(m.marks)
        FROM marks m
        INNER JOIN courses c ON m.course_id = c.course_id
        GROUP BY c.course_name
    """)
    rows = cur.fetchall()

    if not rows:
        print("\nNo course averages available yet.")
        db.close()
        return

    print("\nCourse averages:")
    for course, avg in rows:
        print(course, ":", round(float(avg), 2))  # 2 decimal tak round

    db.close()

def add_score():
    db = connect()
    cur = db.cursor()

    # Students ki list dikhai
    cur.execute("SELECT std_id, reg_no, name FROM students ORDER BY std_id")
    students = cur.fetchall()
    print("\nStudents:")
    for std_id, reg_no, name in students:
        print(std_id, "-", reg_no, "-", name)

    # Courses ki list dikhai
    cur.execute("SELECT course_id, course_name FROM courses ORDER BY course_id")
    courses = cur.fetchall()
    print("\nCourses:")
    for course_id, course_name in courses:
        print(course_id, "-", course_name)

    # User se input liya
    std_id = int(input("\nStudent ID: ").strip())
    course_id = int(input("Course ID: ").strip())
    hours = float(input("Hours studied: ").strip())
    marks = int(input("Marks (0-100): ").strip())

    if marks < 0 or marks > 100:  # Range check
        print("Marks 0 se 100 ke darmiyan hon.")
        db.close()
        return

    # Check karein ke Student ID aur Course ID database mein hain ya nahi
    cur.execute("SELECT 1 FROM students WHERE std_id = %s", (std_id,))
    if not cur.fetchone():
        print("Error: Yeh Student ID database mein mojood nahi hai!")
        db.close()
        return

    cur.execute("SELECT 1 FROM courses WHERE course_id = %s", (course_id,))
    if not cur.fetchone():
        print("Error: Yeh Course ID database mein mojood nahi hai! (Sirf 1, 2, ya 3 dalein)")
        db.close()
        return

    # Pehle se record ho to update, warna insert
    cur.execute(
        "SELECT 1 FROM marks WHERE std_id = %s AND course_id = %s",
        (std_id, course_id),
    )
    if cur.fetchone():
        cur.execute(
            "UPDATE marks SET hours_studied = %s, marks = %s WHERE std_id = %s AND course_id = %s",
            (hours, marks, std_id, course_id),
        )
        print("Score update ho gaya.")
    else:
        cur.execute(
            "INSERT INTO marks (std_id, course_id, hours_studied, marks) VALUES (%s, %s, %s, %s)",
            (std_id, course_id, hours, marks),
        )
        print("Score add ho gaya.")

    db.commit()  # Save kiya
    db.close()  # Band kiya



def main():
    while True:  # Menu chalta rahega
        print("\n1. View all marks")
        print("2. View course averages")
        print("3. Add / update score")
        print("4. Exit")

        choice = input("Option: ").strip()  # Choice li
        if choice == "1":
            view_marks()
        elif choice == "2":
            course_averages()
        elif choice == "3":
            add_score()
        elif choice == "4":
            print("Bye!")
            break  # Loop band
        else:
            print("Wrong option.")


main()  # Program shuru