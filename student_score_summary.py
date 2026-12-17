number_of_students = int(input("Enter the number of students: "))

while number_of_students <= 0:
    print("Invalid number of students. Enter a number greater than zero.")
    number_of_students = int(input("Enter the number of students: "))

total = 0
passed = 0
failed = 0

for i in range(1, number_of_students + 1):
    score = float(input("Enter score for student" + str(i) + ":"))

while score < 0 or score > 100:
    print("Invalid score. Score must be between 0 and 100")

    score = float(input("Enter score for student" + str(i) + ":"))

total += score
if score >= 50:
    passed += 1
else:
    failed += 1

average = total / number_of_students

print("STUDENT SCORE SUMMARY")
print("=====================")
print(f"Number of students: {number_of_students}")
print(f"Total score: {total}")
print(f"Average score: {average}")
print(f"Number of passes: {passed}")
print(f"Number of failures: {failed}")
