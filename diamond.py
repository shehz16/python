rowSize = int(input("Enter the number of rows: "))
if rowSize%2 == 0:
    halfDiamondRows = int(rowSize/2)
else:
    halfDiamondRows = int((rowSize+1)/2)
space = halfDiamondRows - 1

for i in range(1, halfDiamondRows + 1):
    for j in range(1, space + 1):
        print(" ", end="")
    space -= 1
    num = 1
    for j in range(1, 2 * i):
        print(num, end=" ")
        num += 1
    print()

space = 1

for i in range(1, halfDiamondRows + 1):
    for j in range(1, space + 1):
        print(" ", end="")
    space += 1
    num = 1
    for j in range(1, 2 * (halfDiamondRows - i) + 1):
        print(num, end=" ")
        num += 1
    print()
