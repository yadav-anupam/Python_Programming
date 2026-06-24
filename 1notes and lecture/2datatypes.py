# there are basically 3 types of data types in python
#1. Basic datatypes- *int, *float, *complex, *boolean, *string
#2. container datatypes- *list, *tuples, *sets, *dictionary
#3. user defined datatypes- *class (OOPs)


# Basic datatypes- *int

print(50)

# Basic datatypes- *float

print(20.5)

# Basic dataypes- *complex

print(2+4j)

# Basic datatypes- *boolean

print(True)
print(False)

# Basic datatypes- *string

print('My Name is Anupam Yadav')
print("My Name is Anupam Yadav")
print("""My Name is Anupam Yadav""")


#Container datatypes- *list

print([1,2,3,4,5])

#Container datatypes- *tuples

print((1,2,3,4,5))

#Container datatypes- *sets

print({1,2,3,4,5})

#container datatypes- *dictionary

print({"Name": "Anupam", "Age": "19", "Gender": "Male"})


# to check the type of fucntion we use type() function. like, see the below program;

a = complex(2 , 4)
b = True
c = "Anupam Yadav"
d = (1,2,3,4)
e = [1,2,3,4]
f = {1,2,3,4}
g = {"Name": "Anupam", "Age": "19", "Gender": "Male"}
h = 20.5
i = 20
print("The type of a is ", type(a))
print("The type of b is ", type(b))
print("The type of c is ", type(c))
print("The type of d is ", type(d))
print("The type of e is ", type(e))
print("The type of f is ", type(f))
print("The type of g is ", type(g))
print("The type of h is ", type(h))
print("The type of i is ", type(i))