import mysql.connector  # Import MySQL Connector/Python driver to interact with the database


def connect():
    # Open and return a new connection to the gpa_portal MySQL database
    return mysql.connector.connect(
        host="localhost",  # Database server host (local machine)
        user="root",  # MySQL username
        password="MyNewPass123",  # MySQL password
        database="gpa_portal",  # Target database name
    )


def view_marks():
    db = connect()  # Establish database connection
    try:
        with db.cursor() as cur:  # Create a cursor and auto-close it on block exit
            # Join marks, students, and courses to fetch readable mark records
            cur.execute("""
                SELECT s.name, s.reg_no, c.course_name, m.hours_studied, m.marks
                FROM marks m
                INNER JOIN students s ON m.std_id = s.std_id
                INNER JOIN courses c ON m.course_id = c.course_id
                ORDER BY s.name, c.course_name
            """)
            rows = cur.fetchall()  # Retrieve all matching rows

        if not rows:  # Handle empty result sets cleanly
            print("\nNo marks records found.")
            return

        print(f"\n{'Name':<38}{'Reg No':<12}{'Course':<15}{'Hours':<8}{'Marks'}")  # Print table header
        print("-" * 78)  # Print divider line
        for name, reg, course, hours, marks in rows:
            hours_str = f"{float(hours):.1f}" if hours is not None else "N/A"  # Guard against NULL hours
            marks_str = str(marks) if marks is not None else "N/A"  # Guard against NULL marks
            print(f"{name:<38}{reg:<12}{course:<15}{hours_str:<8}{marks_str}")  # Print aligned row
    finally:
        db.close()  # Always close the connection even if an error occurs


def course_averages():
    db = connect()  # Establish database connection
    try:
        with db.cursor() as cur:  # Create a cursor and auto-close it on block exit
            # Calculate average marks per course across existing mark entries
            cur.execute("""
                SELECT c.course_name, AVG(m.marks)
                FROM marks m
                INNER JOIN courses c ON m.course_id = c.course_id
                GROUP BY c.course_name
                ORDER BY c.course_name
            """)
            rows = cur.fetchall()  # Retrieve all grouped averages

        if not rows:  # Handle empty result sets cleanly
            print("\nNo course averages available yet.")
            return

        print("\nCourse averages:")
        for course, avg in rows:
            avg_str = f"{float(avg):.2f}" if avg is not None else "N/A"  # Format average to 2 decimals
            print(f"{course}: {avg_str}")
    finally:
        db.close()  # Always close the connection even if an error occurs


def add_score():
    db = connect()  # Establish database connection
    try:
        with db.cursor() as cur:  # Create a cursor and auto-close it on block exit
            cur.execute("SELECT std_id, reg_no, name FROM students ORDER BY std_id")  # Fetch all students
            students = cur.fetchall()
            if not students:  # Stop if no students exist in the DB
                print("The Students table is empty!")
                return

            print("\nAvailable Students:")
            for idx, (std_id, reg_no, name) in enumerate(students, start=1):  # Display numbered student list
                print(f"  {idx}. [{reg_no}] {name}")

            cur.execute("SELECT course_id, course_name FROM courses ORDER BY course_id")  # Fetch all courses
            courses = cur.fetchall()
            if not courses:  # Stop if no courses exist in the DB
                print("The course table is empty!")
                return

            print("\nAvailable Courses:")
            for idx, (course_id, course_name) in enumerate(courses, start=1):  # Display numbered course list
                print(f"  {idx}. {course_name}")

            stu_choice = input("\nEnter Student number or reg_no:").strip()  # Read and trim student input
            course_choice = input("Enter Course name or no: ").strip()  # Read and trim course input

            # Resolve student by list number or reg_no
            student_id = None
            if stu_choice.isdigit():  # Check if user entered a numeric menu choice
                num = int(stu_choice)
                if 1 <= num <= len(students):
                    student_id = students[num - 1][0]  # Map 1-based index to std_id
            if student_id is None:  # Fallback to case-insensitive registration number lookup
                cur.execute(
                    "SELECT std_id FROM students WHERE LOWER(reg_no) = LOWER(%s)",
                    (stu_choice,),
                )
                row = cur.fetchone()
                if row:
                    student_id = row[0]

            # Resolve course by list number or name
            course_id = None
            if course_choice.isdigit():  # Check if user entered a numeric menu choice
                num = int(course_choice)
                if 1 <= num <= len(courses):
                    course_id = courses[num - 1][0]  # Map 1-based index to course_id
            if course_id is None:  # Fallback to case-insensitive course name lookup
                cur.execute(
                    "SELECT course_id FROM courses WHERE LOWER(course_name) = LOWER(%s)",
                    (course_choice,),
                )
                row = cur.fetchone()
                if row:
                    course_id = row[0]

            if student_id is None or course_id is None:  # Abort if either lookup failed
                print("No Student or Course found")
                return

            try:
                hours = float(input("Hours studied: "))  # Parse study hours as float
                marks = int(input("Marks (0-100): "))  # Parse marks as integer
            except ValueError:  # Reject non-numeric inputs
                print("Enter no for Hours and Marks:")
                return

            if not 0 <= marks <= 100:  # Enforce valid marks range
                print("Marks should be between 0 and 100")
                return

            # Check if a marks record already exists for this student-course pair
            cur.execute(
                "SELECT 1 FROM marks WHERE std_id = %s AND course_id = %s",
                (student_id, course_id),
            )
            exists = cur.fetchone() is not None

            if exists:  # Update existing record to prevent duplicates
                cur.execute(
                    "UPDATE marks SET hours_studied = %s, marks = %s "
                    "WHERE std_id = %s AND course_id = %s",
                    (hours, marks, student_id, course_id),
                )
                print("Score has been updated")
            else:  # Insert a new marks record
                cur.execute(
                    "INSERT INTO marks (std_id, course_id, hours_studied, marks) "
                    "VALUES (%s, %s, %s, %s)",
                    (student_id, course_id, hours, marks),
                )
                print("Score has been added")

            db.commit()  # Persist INSERT or UPDATE changes to MySQL
    finally:
        db.close()  # Always close the connection even if an error occurs


def main():
    while True:  # Keep CLI menu running until the user exits
        print("\n=== University Exam & GPA Predictor ===")
        print("1. View all marks")
        print("2. View course averages")
        print("3. Add a new exam score")
        print("4. Exit")
        choice = input("select option: ").strip()  # Read menu selection
        if choice == "1":
            view_marks()  # Display all recorded marks
        elif choice == "2":
            course_averages()  # Display average marks per course
        elif choice == "3":
            add_score()  # Add or update a student's score
        elif choice == "4":
            print("you exited successfully!")
            break  # Exit the loop and end the program
        else:
            print("wrong option, try again---!")  # Handle invalid menu input


if __name__ == "__main__":  # Run main() only when executed directly as a script
    main()