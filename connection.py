import mysql.connector

# 1. Database se connect karne ka function
def connect():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Newpassword2213",
        database="gpa_portal"
    )

# 2. Tamam students ke marks dekhne ke liye (INNER JOIN)
def view_marks():
    db = connect()
    cursor = db.cursor()
    
    query = """
    SELECT students.name, students.reg_no, courses.course_name, marks.hours_studied, marks.marks
    FROM marks
    INNER JOIN students ON marks.std_id = students.std_id
    INNER JOIN courses ON marks.course_id = courses.course_id
    """
    cursor.execute(query)
    results = cursor.fetchall()
    
    print("\n--- All Student Marks ---")
    for row in results:
        print(f"Name: {row[0]} | Reg: {row[1]} | Course: {row[2]} | Hours: {row[3]} | Marks: {row[4]}")
        
    cursor.close()
    db.close()

# 3. Har course ke average marks nikalne ke liye (AVG + GROUP BY)
def course_averages():
    db = connect()
    cursor = db.cursor()
    
    query = """
    SELECT courses.course_name, ROUND(AVG(marks.marks), 2)
    FROM marks
    INNER JOIN courses ON marks.course_id = courses.course_id
    GROUP BY courses.course_name
    """
    cursor.execute(query)
    results = cursor.fetchall()
    
    print("\n--- Course Averages ---")
    for row in results:
        print(f"Course: {row[0]} | Average Marks: {row[1]}")
        
    cursor.close()
    db.close()

# 4. Naya exam score add karne ke liye (INSERT)
def add_score():
    db = connect()
    cursor = db.cursor()
    
    std_id = int(input("Enter Student ID (e.g. 1 to 12): "))
    course_id = int(input("Enter Course ID (1=Programming, 2=English, 3=Database): "))
    hours = float(input("Enter Hours Studied: "))
    marks = int(input("Enter Marks (0-100): "))
    
    if marks < 0 or marks > 100:
        print("Error: Marks must be between 0 and 100!")
    else:
        query = "INSERT INTO marks (std_id, course_id, hours_studied, marks) VALUES (%s, %s, %s, %s)"
        values = (std_id, course_id, hours, marks)
        cursor.execute(query, values)
        db.commit()  # Data save karne ke liye zaroori hai
        print("Score added successfully!")
        
    cursor.close()
    db.close()

# 5. Top performers dekhne ke liye (WHERE >= 80)
def top_performers():
    db = connect()
    cursor = db.cursor()
    
    query = """
    SELECT students.name, courses.course_name, marks.marks
    FROM marks
    INNER JOIN students ON marks.std_id = students.std_id
    INNER JOIN courses ON marks.course_id = courses.course_id
    WHERE marks.marks >= 80
    """
    cursor.execute(query)
    results = cursor.fetchall()
    
    print("\n--- Top Performers (80+ Marks) ---")
    for row in results:
        print(f"Student: {row[0]} | Course: {row[1]} | Marks: {row[2]}")
        
    cursor.close()
    db.close()

# Main Menu
while True:
    print("\n=== University GPA Portal ===")
    print("1. View all marks")
    print("2. View course averages")
    print("3. Add new exam score")
    print("4. View top performers")
    print("5. Exit")
    
    choice = input("Enter your choice (1-5): ")
    
    if choice == "1":
        view_marks()
    elif choice == "2":
        course_averages()
    elif choice == "3":
        add_score()
    elif choice == "4":
        top_performers()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice! Try again.")
