a = "Prime Numbers"
print(a.center(50, "="))
print("\n")
for i in range(1, 25):
    if i % 2 != 0 and i % 3 != 0:   # To check the prime numbers
        print(i, end=", ")
print("\n")

b = "Non-Prime Numbers"
print(b.center(50, "="))
print("\n")
    
for i in range(1, 25):
    if i % 2 == 0 or i % 3 == 0:    # To check the non-prime numbers
        print(i, end=", ")

# KEY CONCEPTS:
# 1. The for loop is used to iterate over a sequence (like a list, tuple, dictionary, set, or string).
# 2. The range() function generates a sequence of numbers.

'''

MAIN CONCEPTS: 
The third parameter of the Python range(start, stop, step) function is the step value, which determines the increment
(or decrement) between each number in the generated sequence.

'''

'''

LEt's take an example to understand the step parameter of the range() function in Python: 
# Example 1: Using a positive step value

for i in range (1, 10, 3):  # Here, the step value is 3, so the loop will increment by 3 each time.
    print(i, end=", ")  # Output: 1, 4, 7
    
# Example 2: Using a negative step value

for i in range (10, 1, -2):  # Here, the step value is -2, so the loop will decrement by 2 each time.
    print(i, end=", ")  # Output: 10, 8, 6, 4, 2


'''