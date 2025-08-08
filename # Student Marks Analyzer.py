# Student Marks Analyzer

students = {
    "Alice": [85, 90, 78],
    "Bob": [88, 76, 92],
    "Charlie": [90, 88, 85],
    "David": [70, 65, 80]
}

def calculate_total(marks):
    return sum(marks)

def calculate_average(marks):
    return sum(marks) / len(marks)

def assign_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    else:
        return "D"

print("Student Performance Report")
print("--------------------------")

highest_avg = 0
topper = ""

for student, marks in students.items():
    total = calculate_total(marks)
    avg = calculate_average(marks)
    grade = assign_grade(avg)
    
    print(f"{student}: Total = {total}, Average = {avg:.2f}, Grade = {grade}")
    
    if avg > highest_avg:
        highest_avg = avg
        topper = student

print("\nTop Performer:", topper, "with Average:", highest_avg)
