# Tip Calculator Program

bill_amount = float(input("Please enter the bill amount: "))
tip_percent = float(input("What tip percentage would you like to leave? "))

# Calculate tip and total
tip_amount = bill_amount * (tip_percent / 100)
total_amount = bill_amount + tip_amount

# Display results rounded to 2 decimals
print(f"Tip Amount: ${round(tip_amount, 2)}")
print(f"Total Amount (with tip): ${round(total_amount, 2)}")
