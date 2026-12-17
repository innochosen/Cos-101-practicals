# Distance calculator

Speed = float(input("Enter the speed in kilometers per hour(km/h): "))
Time = float(input("Enter the time in seconds(s): "))

Distance = Speed * Time

print(f"Speed: {Speed}")
print(f"Time: {Time}")
print("Distance = Speed x Time")
print(f"Distance = {Distance:.2f} km")
