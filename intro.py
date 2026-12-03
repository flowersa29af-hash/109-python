print("Hello Aaron") # string

print(5+2) # integer addition
# comment goes here
print(72) # integer
print(True) # boolean or bool

# variables
name = "Aaron" # string variable
last_name = "Smith" # string variable snake_case
age = 25 # integer variable
attended_classes = True # boolean variable
PI = 3.14 # float variable (PI is a constant variable, usually written in all caps)
ZIP_NUMBER = 12345 # integer variable (ZIP_NUMBER is a constant variable, usually written in all caps)
print(name) # prints the value of the variable name
print(PI) # prints the value of the variable PI
print("My name is " + name + " and my last name is " + last_name + " and I am " + str(age) + " years old.")   # concatenation of strings
print(f"My name is {name} and my last name is {last_name} and I am {age} years old.") # f-string formatting
# Data types
print(type("Hello")) # prints the type of the value, in this case it is a string
print(type(5)) # prints the type of the value, in this case it is an integer
print(type(True)) # prints the type of the value, in this case it is a boolean
print(type(name)) # prints the type of the variable name, in this case it is a string
print(type(72)) # prints the type of the value, in this case it is an integer
print(type(12.3)) # prints the type of the value, in this case it is a float
print(type(False)) # prints the type of the value, in this case it is a boolean
print("\n") # prints a new line
# inputs
input("Please enter your name: ") # input function, takes user input and returns it as a string
name = input("Please enter your name: ") # input function, takes user input and returns it as a string
# best practice is to store the input in a variable so you can use it later
value1 = int(input("Enter the first value: ")) # input function, takes user input and returns it as an integer
value2 = int(input("Enter the second value: ")) # input function, takes user input and returns it as an integer

print(int(value1) + int(value2)) # addition of integers

print(f"Addition of {value1} and {value2} is: {value1 + value2}") # f-string formatting
print(f"Subtraction of {value1} and {value2} is: {value1 - value2}") # f-string formatting
print(f"Multiplication of value1 and value2 is: {value1 * value2}") # f-string formatting

