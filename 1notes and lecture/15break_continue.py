print("\n")
a = " BREAK "
print(a.center(50, "="))
print("\n")
for i in range(12):
    if (i == 10):
        break
    print("5 *", i+1, "=",5 * (i+1))
    
print("Get out from the loop")

print("\n")
a= " CONTINUE "
print(a.center(50, "="))
print("\n")
for i in range(12):
    if (i==9):
        print("Skip the iteration")
        continue
    print("5 *", i, "=", 5 * (i))