number = int(input("Enter a number to find its cube: "))

#funtion to calculate the cube of a number
def calculate_cube(num):
    cube = num ** 3
    return cube
#funtion to check if the number is positive or negative
result = calculate_cube(number)
print(f"The cube of {number} is: {result}")

def is_cube_Divisible_by_3(cube):
    if cube % 3 == 0:
        return True
    else:
        return False

print(f"Is the cube of {number} divisible by 3? {is_cube_Divisible_by_3(result)}")