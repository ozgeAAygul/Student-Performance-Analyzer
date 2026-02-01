# Student Performance Analyzer 

## Description 
Student Performance Analyzer is a command-line based Python application that analyzes student' academic performance using structured data.
The project processes student grades, calculates averages, identifies successful student, and provides subject-based class ststistics.

This project is designed to practice Python fundamentals with a focus on data structures, functions, and clean modular design.

---

## Features 
- List all student names
- Calculate average grade for a specific student
- Compute class average for each subject
- Identify students who passed based on average score 
- Find the top-performing student
- Clear separation between data, logic, and execution layers

---

## Data Structure
Student data is stored as a list of dictionaries with nested dictionaries for grades:

```python
{
  "id": 1,
  "name": "Student Name",
  "grades": {
    "Math": 90,
    "Physics": 85,
    "Programming": 95
  }
}
```
This structure enables flexible and scalable analysis.

## Technologies and Concepts Used
- Python 3
- Functions
- List Comprehension
- Dictionaries and Nested Dictionaries
- Generator Expressions
- Modular Programming 
- Basic Data Analysis Logic

## Project Structure
student-performance-analyzer/
│
├── main.py        # Entry point of the application
├── data.py        # Student data
├── analyzer.py    # Analysis and computation functions
└── README.md      # Project documentation

## How to Run
1. Make sure Python 3 is installed on your system.
2. Clone or download this repository.
3. Navigate to the project directory
4. Run the application using the command below:
python main.py

## Sample Output 
=== Student List ===
- Timur
- Nisa
- Miyen
- Yasemin
- Orhan
- Semicenk
- Büyük Ev Ablukada

Course-Based Class Averages
- Math = 63.00
- Physics = 42.71
- Programming = 56.57

Most Successful Student is Nisa (89.00)

Students Who Passes The Course:
- Timur
- Nisa
- Orhan

## Notes
This project was created for educational purposes to strengthen Python programming skills.
It can be extended with features such as file input/output, user interaction, or data visualization.

