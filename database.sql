CREATE DATABASE gpa_portal ;
USE gpa_portal ;

CREATE TABLE students(
std_id INT auto_increment PRIMARY KEY,
name VARCHAR(100) NOT NULL,
reg_no VARCHAR(20) UNIQUE NOT NULL);

CREATE TABLE courses(
course_id INT auto_increment PRIMARY KEY,
course_name VARCHAR(100) NOT NULL,
credits_hr INT NOT NULL);

CREATE TABLE marks(
mark_id INT auto_increment PRIMARY KEY,
std_id INT NOT NULL,
course_id INT NOT NULL,
hours_studied DECIMAL(4,1) NOT NULL,
marks INT NOT NULL CHECK (marks BETWEEN 0 AND 100),
FOREIGN KEY (std_id) REFERENCES students(std_id),
FOREIGN KEY (course_id) references courses(course_id)
);

INSERT INTO students 
(name, reg_no) 
VALUES
('Ayesha Khan',   'S001'),
('Hamza Ali',     'S002'),
('Sara Ahmed',    'S003'),
('Bilal Raza',    'S004'),
('Fatima Noor',   'S005'),
('Usman Tariq',   'S006'),
('Hira Malik',    'S007'),
('Zain Sheikh',   'S008'),
('Mariam Siddiqui','S009'),
('Danish Qureshi','S010');

INSERT INTO courses (course_name, credits_hr) 
VALUES
('Programming', 3),
('English', 3);

INSERT INTO marks 
(std_id, course_id, hours_studied, marks) 
VALUES
-- Programming (course 1)
(1,1,2.0,50), (2,1,5.0,70), (3,1,8.0,88), (4,1,3.5,58), (5,1,6.0,75),
(6,1,1.5,42), (7,1,7.5,84), (8,1,4.0,62), (9,1,9.0,93), (10,1,5.5,72),
-- English (course 2)
(1,2,3.0,60), (2,2,4.0,65), (3,2,7.0,82), (4,2,2.5,52), (5,2,6.5,77),
(6,2,1.0,40), (7,2,8.0,86), (8,2,5.0,68), (9,2,9.5,95), (10,2,4.5,64);

-- Sample queries
-- 1. INNER JOIN: student, course and marks together
SELECT students.name, courses.course_name, marks.hours_studied, marks.marks
FROM marks
INNER JOIN students ON marks.std_id = students.std_id
INNER JOIN courses ON marks.course_id = courses.course_id;

-- 2. AVG + GROUP BY: course averages
SELECT c.course_name, ROUND(AVG(m.marks), 2) AS average_marks
FROM marks m
INNER JOIN courses c ON m.course_id = c.course_id
GROUP BY c.course_name;

-- Added new course (Course ID will be 3)
INSERT INTO courses (course_name, credits_hr) 
VALUES ('Database Systems', 3);

-- Added marks for Database Systems (course_id = 3)
INSERT INTO marks (std_id, course_id, hours_studied, marks) 
VALUES
(1, 3, 4.5, 66),
(2, 3, 6.0, 78),
(3, 3, 8.5, 91),
(4, 3, 3.0, 55),
(5, 3, 7.0, 82);

-- Added 2 more students (IDs 11 and 12)
INSERT INTO students (name, reg_no) 
VALUES
('Areeba Tariq', 'S011'),
('Hamza Nadeem', 'S012');

-- Added their marks for Programming (1) and English (2)
INSERT INTO marks (std_id, course_id, hours_studied, marks) 
VALUES
(11, 1, 7.0, 85),
(11, 2, 6.5, 80),
(12, 1, 4.5, 64),
(12, 2, 5.0, 70);
