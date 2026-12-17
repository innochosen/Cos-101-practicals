# Discount calculator

original_amount = int(input("Enter the price of the product: "))
if original_amount < 0:
    print("Invalid amount. Negative amounts are not allowed.")

else:
    if original_amount < 10000:
        discount_rate = 0
    elif original_amount < 50000:
        discount_rate = 5
    else:
        discount_rate = 10

discount_amount = original_amount * discount_rate / 100
final_amount = original_amount - discount_amount

print("DISCOUNT DETAILS")
print(f"Original amount: {original_amount:,.2f}")
print(f"Discount rate: {discount_rate:.2f}")
print(f"Discount_amount: {discount_amount:,.2f}")
print(f"Final_amount: {final_amount:,.2f}")
