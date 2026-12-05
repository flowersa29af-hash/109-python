print("----- if/elif/else statements -----\n")

# example 1: if statement
"""money = 7

if money >= 10:
    print("you have enough money to buy a coffee")
else:
    print("you do not have enough money to buy a coffee")

# example 2: if/else statement

age = int(input("Enter your age: ")) # input function, takes user input and returns it as an integer

if age >= 18:
    print("you can vote")
else:
    print("you cannot vote")
"""

# example 3: if/elif/else statement
"""
score = int(input("Enter your score: ")) # input function, takes user input and returns it as an integer

if score >= 90:
    print("you got an A")
elif score >= 80:
    print("you got a B")
elif score >= 70:
    print("you got a C")
else:
    print("you got a D or failed")
"""

# example 4: strings
"""
secret_word = "python" # string variable
user_guess = input("Guess the secret word: ") # input function, takes user input and returns it as a string

if user_guess == secret_word: # if statement, checks if the user input is equal to the secret word
    print("You guessed the secret word!") # prints if the user input is equal to the secret word
else: # else statement, executes if the if statement is false
    print("You did not guess the secret word!") # prints if the user input is not equal to the secret word
"""

# functions
"""
print("\n----- functions -----\n") # prints a new line and a title
def say_hello():
    print("hello there, welcome to the function world!") # prints a message when the function is called

say_hello() # calls the function say_hello
print("\n") # prints a new line
print("----- function with parameters -----\n") # prints a new line and a title
def say_hello(name): # function with a parameter
    print(f"hello {name}, welcome to the function world!") # prints a message when the function is called

say_hello("Alice") # calls the function say_hello with an argument

def say_hi(name): # function with a parameter
    print(f"hi {name}, welcome to the function world!") # prints a message when the function is called

say_hi("Bob") # calls the function say_hi with an argument
"""

def say_welcome(user_name="James Bond"):
    print(f"Welcome {user_name}, to the function world!") # prints a message when the function is called

say_welcome("John") # calls the function say_welcome with an argument, replacing the default
say_welcome() # calls the function say_welcome with no argument, so it uses the default "James Bond"


def print_full_name(first_name, last_name):
    print(f"Your full name is {first_name} {last_name}") # prints a message when the function is called
    print(f"hello {first_name} {last_name}, welcome to the function world!") # prints a message when the function is called

print_full_name("Alice", "Smith") # calls the function print_full_name with two arguments

# define a function that takes three parameters and prints them out in a formatted string
def print_course_info(course_name, course_number, course_instructor):
    print("----- Course Information -----\n") # prints a title followed by a new line
    print(f"Course Name: {course_name}") # prints the course name
    print(f"Course Number: {course_number}") # prints the course number
    print(f"Course Instructor: {course_instructor}") # prints the course instructor

# getting the values from the user
course = input("Enter the course name: ") # input function, takes user input and returns it as a string
number = input("Enter the course number: ") # input function, takes user input and returns it as a string
instructor = input("Enter the course instructor: ") # input function, takes user input and returns it as a string

# calling the function with the user input values
print_course_info(course, number, instructor) # calls the function print_course_info with three arguments

print("\n----- redefining a function -----\n") # prints a new line and a title

def say_hello():
    print("hello there, welcome to the function world!") # prints a message when the function is called

say_hello() # calls the function say_hello

def say_hello(user_name):
    print("Hello " + user_name)

say_hello("Alice") # calls the function say_hello with an argument

def say_hello(user_name, user_age):
    print("hello " + user_name + ", you are " + str(user_age) + " years old!")

say_hello("Bob", 25) # calls the function say_hello with two arguments

h = "happy"
b = "birthday"
a = (h + " " + b + " ") * 10 # joins the two strings with spaces, then repeats the result 10 times
print(a)

print("\n----- function with return statement -----\n") # prints a new line and a title

def make_birthday_message(times): # function with a parameter that returns a value
    h = "happy"
    b = "birthday"
    return (h + " " + b + " ") * times # sends the result back to whoever called the function

message = make_birthday_message(3) # the returned text gets stored in the variable message
print(message) # prints the value of the variable message

