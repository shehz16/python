print("===== ATM Printer =====")
total_100 = total_50 = total_20 = total_10 = total_5 = total_1 = 0
customers_served = 0
total_cash_dispensed = 0


serving = True
while serving:
    print("\nCustomer", customers_served + 1)
    customers_name = input("Enter customer name: ")
    amount = int(input("Enter the amount to withdraw (or 0 to exit): "))

    if amount == 0:
        serving = False
        break
    
    if amount < 0:
        print("Invalid amount. Please enter a positive value.")
        continue

    total_cash_dispensed += amount
    customers_served += 1

    # Calculate the number of bills for each denomination
    total_100 += amount // 100
    amount %= 100
    total_50 += amount // 50
    amount %= 50
    total_20 += amount // 20
    amount %= 20
    total_10 += amount // 10
    amount %= 10
    total_5 += amount // 5
    amount %= 5
    total_1 += amount