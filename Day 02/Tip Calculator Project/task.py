print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))

tip_total = (tip/100) + 1
bill_with_tip = bill * tip_total
individual_bill = bill_with_tip / people
final_amount = "%.2f" % individual_bill

print(f"Each person should pay: ${individual_bill:.2f}")
print(f"Each person should pay: ${final_amount}")
