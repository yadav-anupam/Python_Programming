x = int(input("Enter your number: "))

match x:
    case _ if 1 <= x <= 100:
        print("Your number", x, "is between 1 and 100")
        
    case _ if 101 <= x <=200:
        print("Your number", x, "is between 101 and 200")
        
    case _ if 201 <= x <= 300:
        print("Your number", x, "is between 201 and 300")
    case _:
        print("Your number", x, "is bigger than 300 or smaller than 1")