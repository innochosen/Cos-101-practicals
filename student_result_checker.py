# Student Result Checker

student_name = input("Student's Name: ")
course_work = float(input("Input your coursework score out of 30: "))
examination_work = float(input("Input your examination score out of 70: "))

if course_work < 0 or course_work > 30:
    print("Invalid course work score. Enter a value between 0 and 30.")
else:
    print("Invalid score.")

if examination_work < 0 or examination_work > 70:
    print("Invalid examination work score. Enter a value between 0 and 70.")
else:
    print("Invalid score.")

total_score = course_work + examination_work

if total_score < 0 or total_score > 100:
    print("Invalid score. The score must be between 0 and 100.")
else:
    if total_score >= 70:
        grade = "A"
    elif total_score >= 60:
        grade = "B"
    elif total_score >= 50:
        grade = "C"
    elif total_score >= 45:
        grade = "D"
    elif total_score >= 40:
        grade = "E"
    else:
        grade = "F"

if total_score >= 50:
    decision = "Pass"

if total_score < 50:
    decision = "Resit required"

print("STUDENT RESULT CHECKER")
print(f"Name: {student_name}")
print(f"Coursework: {course_work:.2f} / 30")
print(f"Examination: {examination_work:.2f} / 70")
print(f"Total score: {total_score:.2f} / 100")
print(f"Grade: {grade}")
print(f"Decision: {decision}")
    
