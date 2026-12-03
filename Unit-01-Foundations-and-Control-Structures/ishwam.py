# Take a multi-digit number as input
num_str = input("Enter a number: ")


# Convert each character into an integer digit
digits = [int(d) for d in num_str]
# Calculate the required values
largest_digit = max(digits)
smallest_digit = min(digits)
digit_sum = sum(digits)

# Display the results
print("Largest digit:", largest_digit)
print("Smallest digit:", smallest_digit)
print("Sum of digits:", digit_sum)
