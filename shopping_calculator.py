# A shopping calculator

Item_name = input("Enter the item name: ")
Quantity = int(input("Enter the quantity of the item: "))
Unit_price = float(input("Enter the unit price of the item: "))

Total_cost = Quantity * Unit_price

print("PURCHASE SUMMARY")
print("=======================")
print()
print(f"Item name: {Item_name}")
print(f"Quantity: {Quantity:.2f}")
print(f"Unit price: {Unit_price:.3f}")
print(f"Total cost: {Total_cost:.3f}")
