bill_aumont = int(input("Enter the bill amount: "))
tip_percentage = int(input("Enter the tip percentage: "))

def calculate_tip(bill_amount, tip_percentage):
    tip_amount = (bill_amount * tip_percentage) / 100
    return tip_amount

tip_amount = calculate_tip(bill_aumont, tip_percentage)
print(f"The tip amount is: {tip_amount}")