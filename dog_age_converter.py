
# Converts a dog's age in human years to "dog years"

# Display a title banner
print("\n --------- Dog Age Converter ---------\n")

# Input: ask the user for their dog's age and convert it to an integer
human_years = int(input("Enter your dog's age in human years: "))

# Calculation: multiply by 7 to get the age in dog years
dog_years = human_years * 7

# Output: show the result using an f-string
print(f"Your dog is {dog_years} years old in dog years!")
