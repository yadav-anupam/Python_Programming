'''
while loop repeatedly executes a block of code as long as a specified condition remains True.
 '''

marketPrice = int(input("Enter the Market Price: "))

while (marketPrice <= 100):
    marketPrice = int(input("Enter the Market Price: "))
    print(marketPrice)
    
print("The market price is exceeding from the actual price.")


# ELse Program

count = 25

while (count > 4):
    print(count, end=", ")
    count = count - 1

else:
    print("\n")
    print("Bas Kr Bhaii Jaan Lega Kyaa")