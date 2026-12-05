# Example 1
my_list = [10,20,30,40,50] # list of integers
print(my_list) # prints the entire list

fruits = ["apple", "banana", "cherry", "date"] # list of strings
print(fruits) # prints the entire list

print(fruits[0]) # prints the first element of the list
print(fruits[1]) # prints the second element of the list
print(fruits[2]) # prints the third element of the list
print(fruits[3]) # prints the fourth element of the list


# slicing
print(fruits[0:2]) # prints the first two elements of the list
print(fruits[1:3]) # prints the second and third elements of the list
print(fruits[2:4]) # prints the third and fourth elements of the list
print(fruits[:2]) # prints the first two elements of the list
print(fruits[1:]) # prints the second, third, and fourth elements of the list
print(fruits[0:]) # prints the entire list
print(fruits[0:4]) # prints the first four elements of the list
print(len(fruits)) # prints the length of the list
fruits.append("elderberry") # adds an element to the end of the list
print(fruits) # prints the updated list
fruits.insert(1, "blueberry") # adds an element to the list at a specific index
print(fruits) # prints the updated list

fruits[1] = "watermelon" # updates an element in the list at a specific index
print(fruits) # prints the updated list

#remove by index
del fruits[1] # removes an element from the list at a specific index
print(fruits) # prints the updated list

fruits.remove("banana") # removes an element from the list by value
print(fruits) # prints the updated list
fruits.pop() # removes the last element from the list
print(fruits) # prints the updated list

