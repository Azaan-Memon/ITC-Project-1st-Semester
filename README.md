# ITC-Project-1st-Semester GradeWise: University Exam & GPA Predictor Portal

A 1st semester group project that combines a website, a MySQL database, a Python console app and a simple linear regression model that predicts final exam marks from hours studied.

## Features

- View all student marks by course
- View the average marks for each course
- Update a student's score
- Predict final exam marks from hours studied
- Plot the regression line with your prediction

## Technologies

- HTML, CSS, Bootstrap
- MySQL
- Python (mysql-connector-python, NumPy, scikit-learn, Matplotlib)

## Project Structure

```
ITC-Project-1st-Semester/
├── htmlpages/
│   ├── images/
│   ├── index.html           # Home page
│   ├── course.html          # Courses
│   ├── erd.html             # ER diagram
│   ├── AI-regression.html   # Regression model
│   ├── Study-tips.html      # Study tips
│   └── style.css
├── python/
│   ├── connection.py        # Console app connected to MySQL
│   └── AI.py                # Marks prediction
├── report/                  # Project report
├── database.sql             # Tables, sample data and queries
└── README.md
```

## Database

| Table | Columns |
|---|---|
| students | std_id, name, reg_no |
| courses | course_id, course_name, credits_hr |
| marks | mark_id, std_id, course_id, hours_studied, marks |

`marks` links to `students` and `courses` using foreign keys.

## Prediction Model

`AI.py` trains a linear regression model on 20 sample records of hours studied and marks. These records are written in the script and are not read from the database. The program prints the equation, R² score and mean absolute error, asks for your study hours, and saves the graph as `regression_plot.png`.

## Team

Naimal Fatima
Saeeda Ahmed 
Syed Omer Ali
Muhammad Azaan Memon