'''
while loop repeatedly executes a block of code as long as a specified condition remains True.
'''

marketPrice = int(input("Enter the Market Price: "))

while (marketPrice <= 100):
    marketPrice = int(input("Enter the Market Price: "))
    print(marketPrice)
    
print("The market price is exceeding from the actual price.")