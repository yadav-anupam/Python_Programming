# List of string methods with the examples

a = "Anupam"

print(a.upper())  # it converts the whole string in upper case
print(a.lower())  # it converts the whole string in lower case

b = "Anupam!!!!!"

print(b.strip("!"))  # it removes the trailing specific characters and also whitespaces (trailing & leading)

c = "Anupam !@"

print(c.replace("!@", "Yadav")) # it replaces the string with the required one.
print(c.split()) # it splits a present string which have spaces between them into new different string
print(c.capitalize()) # it capitalizes the string
print(c.center(50)) # it moves the string into center
print(c.count("up")) # it counts the string position
print(c.endswith("!@")) # it checks whether the the string end with the character as per input of the user
print(c.find("p")) # it find whether the string contains the chatracter input by user
print(c.index("Anupam")) # it finds that how many times the string is used input by user
print(c.isalnum()) # it checks whether the string has only numeric including a-z A-Z 0-9
print(c.islower()) # it checks whether the string is in lower case or not

d = "Anupam \n"
print(d.isprintable()) # it checks that all the value of c are printable or not 
print(d.isspace()) # it evaluates characters like spaces, (/t), (/n)

e = "my life - legendary"

print(e.istitle()) #it checks whether the string is title or not
print(e.startswith("my")) # it checks whether the string starts with the character asked by user
print(e.swapcase()) # it swaps the case of string (lower to upper, upper to lower)
print(e.title()) # it converts the string into title by switching the case in captial of the first letter of each string present the variable
