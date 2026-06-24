# Type casting is the process of converting a variable or value from one data type to another.

# There are two types of casting in python: 


# 1. Implicit Type Casting

a = 5
b = 2.5
print(a+b) 


# 2. Explicit Type Casting

a = 5
b = "7"

# print( a + b)  # This will give an error because we cannot add an integer and a string directly.

print(a + int(b))