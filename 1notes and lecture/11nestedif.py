profit = int(input("Enter today's profit: "))

if profit == 1000:
    print(f"Boss, Today we have made a profit of {profit}.")
elif profit < 1000:
    print(f"Boss, Today we have made a profit of {profit} and it is less than our target.")
    if profit >= 800 and profit <= 999:
        print(f"{profit} is quite good but not upto our target.")
    elif profit >=400 and profit <=799:
        print(f"{profit} is average profit.")
    else:
        print(f"{profit} is very low profit.")
else:
    print(f"Boss, {profit} is a huge profit.")