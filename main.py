from data import students
import analyzer

print("\n === Student List === \n")
names = analyzer.get_student_names(students)
for name in names:
  print(f"- {name}")

print("\nCourse-Based Class Averages\n")
class_average = analyzer.class_average_by_subject(students)
for subject, average in class_average:
  print(f"- {subject} = {average:.2f}")

most_student = analyzer.top_student(students)
print(f"\n-Most Successful Student is {most_student}")

passed_students_list = analyzer.passed_students(students)
print("\nStudents Who Passes The Course:")
for student in passed_students_list:
  print(f"- {student}")