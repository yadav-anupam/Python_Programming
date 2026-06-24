unitPrice = int(input("Enter the price of the product: "))

if unitPrice >= 1 and unitPrice <= 99:
 print(f"Boss, the market price of the prduct is {unitPrice} and it is best deal to purchase the product.")
elif unitPrice == 100:
    print(f"Boss, the market of the product is {unitPrice} and it is a profitable deal, we should go for it.")
else:
    print(f"Boss, the market price of the product is {unitPrice} and it can cause loss to us, we should not go for it.")