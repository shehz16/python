def factorial(number):
    if number == 0 or number == 1:
        return 1
    else:
        return number * factorial(number - 1)
factorial_number = int(input("Enter a number to find its factorial: "))
result = factorial(factorial_number)
print(f"The factorial of {factorial_number} is: {result}")