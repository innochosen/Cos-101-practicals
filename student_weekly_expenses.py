# Student Weekly Expense Calculator

student_name = input("Enter your name: ")
daily_transport_cost = int(input("Enter your daily transport cost: "))
daily_feeding_cost = int(input("Enter your daily feeding cost: "))
number_of_days_on_campus = int(input("Enter your number of days on campus: "))
other_expenses_for_the_week = int(input("Enter other expenses for the week: "))

Transport_total = daily_transport_cost * number_of_days_on_campus
Feeding_total = daily_feeding_cost * number_of_days_on_campus
Weekly_total = Transport_total + Feeding_total + other_expenses_for_the_week

print("WEEKLY EXPENSE SUMMARY")
print("=======================")
print(f"Student name: {student_name}")
print(f"Transport total: {Transport_total:.2f}")
print(f"Feeding total: {Feeding_total:.2f}")
print(f"Other expenses: {other_expenses_for_the_week:.2f}")
print(f"Weekly total: {Weekly_total:.2f}")
