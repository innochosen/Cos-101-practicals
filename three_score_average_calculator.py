# A Three-score average calculator

first_score = int(input("Enter the first score: "))
second_score = int(input("Enter the second score: "))
third_score = int(input("Enter the third score: "))

Total_score = first_score + second_score + third_score
Average_score = Total_score / 3

print(f"Total score: {Total_score:.2f}")
print(f"Average score: {Average_score:.3f}")
