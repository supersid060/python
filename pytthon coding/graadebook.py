student_grades = {
    "Alice": [85, 92, 78],
    "Bob": [100, 75, 80],
    "Charlie": [90, 88, 95]
}
def calculate_average(scores):
    return sum(scores) / len(scores)
def find_top_scorer(grades_dict):
    top_student = None
    top_score = -1
    for student, scores in grades_dict.items():
        score = calculate_average(scores)
        if score > top_score:
            top_score = score
            top_student = student
    return top_student, top_score
print("Student Grades:")
for student, scores in student_grades.items():
    avg = calculate_average(scores)
    print(f"{student}: {scores} -> Average: {avg:.2f}")
top_student, top_score = find_top_scorer(student_grades)
print(f"Top Scorer: {top_student} with average {top_score:.2f}")