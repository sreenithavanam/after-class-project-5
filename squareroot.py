# Python program to calculate square roots

import math

# Get input from the user
number = float(input("Enter a number: "))

# Check if the number is negative
if number < 0:
    print("Square root of a negative number is not real.")
else:
    result = math.sqrt(number)
    print(f"The square root of {number} is {result}")