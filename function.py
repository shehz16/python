def greeting():
    print("Hello, welcome to my lemonade stand!")
    print("We have a variety of refreshing lemonade flavors to choose from.")

greeting()

price_per_cup = int(input("Please enter the price per cup of lemonade: "))
cups_sold = int(input("Please enter the number of cups sold: "))

def calculate_total_sales(price, cups):
    total_sales = price * cups
    return total_sales

total_sales = calculate_total_sales(price_per_cup, cups_sold)
print(f"Total sales: ${total_sales}")

rounded_sales = round(total_sales, 2)
print(f"Rounded total sales: ${rounded_sales}")

amount = float(input("Please enter the amount: "))
def calculate_change(amount, total_sales):
    change = amount - total_sales
    return change

change = calculate_change(amount, total_sales)

def thank_you_message():
    print("Thank you for your purchase! We appreciate your business.")

closing_message = thank_you_message()


print("")
print("=====Thank you for visiting our lemonade stand!=====")
print("We hope to see you again soon!")