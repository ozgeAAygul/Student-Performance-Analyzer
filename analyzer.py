def get_student_names(students):
  """Return a list of student names. Returns empty list when no students."""
  if not students:
    return []
  return [item["name"] for item in students]


def average_grade_of_student(students, student_id):
  """Return the average grade for a single student or None if not found."""
  if not students:
    return None
  student = next((item for item in students if item["id"] == student_id), None) #student içinden istenilen ilk datayı döndürür eğer yoksa none döndürür
  if student is None:
    return None
  student_grades = list(student["grades"].values())
  return sum(student_grades) / len(student_grades)


def class_average_by_subject(students):
  """Return a list of (subject, average) tuples for the class."""
  if not students:
    return []
  total_grades_dict = {}
  count = len(students)
  for item in students:
    for lesson, grade in item["grades"].items(): #items koymayı unutma
      total_grades_dict[lesson] = total_grades_dict.get(lesson, 0) + grade #total_grade_list içinde lesson keyi varsa onu değerini yoksa sıfır döndürür
  # Return as list of tuples so callers can iterate `for subject, avg in ...`
  return [(lesson, total / count) for lesson, total in total_grades_dict.items()]


def passed_students(students, min_average=60):
  passed_students_list = []
  for item in students:
    avg = sum(item["grades"].values()) / len(item["grades"])
    if avg >= min_average:
      passed_students_list.append(item["name"])
  return passed_students_list


def top_student(students):
  """Return a string with the top student's name and average, or None if no students."""
  if not students:
    return None
  top_stu = None
  top_aver = -1
  for item in students:
    avg = sum(item["grades"].values()) / len(item["grades"])
    if avg > top_aver:
      top_aver = avg
      top_stu = item["name"]
  return f"{top_stu} ({top_aver})"