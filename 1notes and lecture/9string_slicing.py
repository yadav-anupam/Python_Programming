# String slicing is a technique used to extract a specific portion (a substring) from a parent string by using a range of indices.

# String Slicing

name1 = "Anupam,Arpit"
name = "Anupam"
print(name[7:12])

# Length of a string

print(len(name1[7:12]))

print(f"In the name \"{name1[7:12]}\" has the length of its name is \"{len(name1[7:12])}\"")


# Another concept of length of a string (negative wala)

print(name[0:-4])
print(name[-4:-1])
print(name[-3:-2])