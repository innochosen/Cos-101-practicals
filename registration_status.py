# Registration and attendance

registration_status = input("Registration complete? Enter yes or no: ")
attendance = float(input("Enter attendance percentage: "))

if registration_status != "yes" and registration_status != "no":
    print("Invalid registration response. Enter yes or no.")

elif attendance < 0 or attendance > 100:
    print("Invalid attendance percentage. Enter a value between 0 and 100.")
elif registration_status == "yes" and attendance >= 75:
    print("Eligible for practical assessment.")
else:
    print("Not eligible for practical assessment")

