sellingPrice = 120

inputPrice = int(input("Enter the price of the product: "))

if inputPrice >= 1 and inputPrice <= 110:
    print(f"Boss, the market price {inputPrice} and I am purchasing the product to sell it at 120")
else:
    print(f"Boss, the market price {inputPrice} is not between 1-110 and I am not purchasing the product to sell it at 120")