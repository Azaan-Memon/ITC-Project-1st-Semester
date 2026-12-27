#new connetcion file 
import mysql.connector  # Used to connect to MySQL


def connect():
    # Creates a connection to the database
    return mysql.connector.connect(
        host="localhost",  # Your own computer
        user="root",  # Username
        password="My@612ReNFbR@8g4DOD7Y1",  # Password
        database="gpa_portal",  # Database name
    )


def view_marks():
    db = connect()  # Connect to the database
    cur = db.cursor()  # Tool for running queries

    # 3 Fetch marks by joining 3 table
    cur.execute("""
        SELECT s.name, s.reg_no, c.course_name, m.hours_studied, m.marks
        FROM marks m
        INNER JOIN students s ON m.std_id = s.std_id
        INNER JOIN courses c ON m.course_id = c.course_id
        ORDER BY s.name
    """)
    rows = cur.fetchall()  # Get all records

    if not rows:  #  If nothing is found
        print("\nNo marks records found.")
        db.close()  # Close the connection
        return

    print("\nName | Reg No | Course | Hours | Marks")
    for name, reg, course, hours, marks in rows:
        print(name, "|", reg, "|", course, "|", hours, "|", marks)  # Print each row

    db.close()  # Close the connection


def course_averages():
    db = connect()  # Connect to the database
    cur = db.cursor()  # Create the cursor

    # Calculate the average for each course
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
        print(course, ":", round(float(avg), 2))  # Round to 2 decimal places

    db.close()

def add_score():
    db = connect()
    cur = db.cursor()

    # Show the list of students
    cur.execute("SELECT std_id, reg_no, name FROM students ORDER BY std_id")
    students = cur.fetchall()
    print("\nStudents:")
    for std_id, reg_no, name in students:
        print(std_id, "-", reg_no, "-", name)

    # Show the list of courses
    cur.execute("SELECT course_id, course_name FROM courses ORDER BY course_id")
    courses = cur.fetchall()
    print("\nCourses:")
    for course_id, course_name in courses:
        print(course_id, "-", course_name)

    # Take input from the user
    std_id = int(input("\nStudent ID: ").strip())
    course_id = int(input("Course ID: ").strip())
    hours = float(input("Hours studied: ").strip())
    marks = int(input("Marks (0-100): ").strip())

    if marks < 0 or marks > 100:  # Range check
        print("Marks should be between 0 and 100.")
        db.close()
        return

    # Check that the Student ID and Course ID exist in the database
    cur.execute("SELECT 1 FROM students WHERE std_id = %s", (std_id,))
    if not cur.fetchone():
        print("Error: This student does not exist in the database.")
        db.close()
        return

    cur.execute("SELECT 1 FROM courses WHERE course_id = %s", (course_id,))
    if not cur.fetchone():
        print("Error: This course id is not present in this database. (Please enter 1,2 or 3)")
        db.close()
        return

    # Update if the record already exists, otherwise insert
    cur.execute(
        "SELECT 1 FROM marks WHERE std_id = %s AND course_id = %s",
        (std_id, course_id),
    )
    if cur.fetchone():
        cur.execute(
            "UPDATE marks SET hours_studied = %s, marks = %s WHERE std_id = %s AND course_id = %s",
            (hours, marks, std_id, course_id),
        )
        print("Score has been updated!")
    else:
        cur.execute(
            "INSERT INTO marks (std_id, course_id, hours_studied, marks) VALUES (%s, %s, %s, %s)",
            (std_id, course_id, hours, marks),
        )
        print("Score has been updated!")

    db.commit()  # Save the changes
    db.close()  # Close the connection
    
def add_student():
    db = connect()
    cur = db.cursor()

    name = input("Student name: ")
    reg_no = input("Reg No: ")

    cur.execute("INSERT INTO students (name, reg_no) VALUES (%s, %s)",
                (name, reg_no))
    db.commit()
    print("Student has been added to database", cur.lastrowid)
    db.close()



def main():
    while True:  #Keep showing the menu
        print("\n1. View all marks")
        print("2. View course averages")
        print("3. Update score")
        print("4. Add new student")
        print("5. Exit")

        choice = input("Option: ").strip()  #  Read the user's choice
        if choice == "1":
            view_marks()
        elif choice == "2":
            course_averages()
        elif choice == "3":
            add_score()
        elif choice == "4":
            add_student()
        elif choice == "5":
            print("Bye!")
            break  #  Exit the loop
        else:
            print("Wrong option.")


main()  #  Start the program
