def calculate_tip(bill, tip_percentage):
    tip = bill * tip_percentage / 100
    return tip

def split_bill(total_bill, people):
    share = total_bill / people
    return share

print("===== TIP & SPLIT CALCULATOR =====")

bill = float(input("Enter the total bill amount: ₹"))

tip_percentage = float(input("Enter tip percentage: "))

people = int(input("Enter number of people: "))

if bill < 0 or tip_percentage < 0 or people <= 0:
    print("Invalid input! Please enter valid values.")

else:
    tip = calculate_tip(bill, tip_percentage)

    total_bill = bill + tip

    share = split_bill(total_bill, people)

    print("\n===== BILL SUMMARY =====")
    print(f"Original Bill: ₹{bill:.2f}")
    print(f"Tip ({tip_percentage}%): ₹{tip:.2f}")
    print(f"Total Bill: ₹{total_bill:.2f}")
    print(f"Number of People: {people}")
    print(f"Each Person Pays: ₹{share:.2f}")
    print("\nThank you for using the calculator!")