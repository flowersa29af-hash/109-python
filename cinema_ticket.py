name = input("What is your name? ") # input function, takes user input and returns it as a string
age = int(input("What is your age? ")) # input function, takes user input and returns it as an integer

def print_receipt(name, age): # function with parameters

    if age < 12: # if statement, checks if the age is less than 12
        price = 5.00 # sets the price to 5.00 if the age is less than 12
    elif age >= 65: # elif statement, checks if the age is greater than or equal to 65
        price = 8.00 # sets the price to 8.00 if the age is greater than or equal to 65
    else: # else statement, executes if the if and elif statements are false
        price = 12.00 # sets the price to 12.00 if the age is between 12 and 65
    print(f"Hello {name}, you are {age} years old and your ticket will cost ${price:.2f}.") # prints a receipt for every cuustomer with their name, age, and ticket price formatted to 2 decimal places

print_receipt(name, age) # calls the function with the user input values
