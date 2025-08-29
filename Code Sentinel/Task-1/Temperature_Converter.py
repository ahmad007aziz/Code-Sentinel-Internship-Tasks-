# Task-1: Temperature Converter

# Ask the user to input a temperature with its unit (e.g., 37.5C or 99.5F)
temp_input = input("Enter the Temperature(e.g: 37.5C or 99.5F): ")

# Extract the numeric value part (everything except the last character)
temp_value = float(temp_input[:-1])

# Extract the unit (last character: 'C' for Celsius or 'F' for Fahrenheit)
# and convert it to uppercase for consistency
temp_unit = temp_input[-1].upper()

# Check if the unit is Celsius
if temp_unit == "C":
    # Convert Celsius to Fahrenheit using formula: (C × 9/5) + 32
    converted_temp = (temp_value * 9/5) + 32
    # Print the result in a user-friendly format
    print(f"{temp_value}°C is equal to {converted_temp:.2f}°F")

# Check if the unit is Fahrenheit
elif temp_unit == "F":
    # Convert Fahrenheit to Celsius using formula: (F - 32) × 5/9
    converted_temp = (temp_value - 32) * 5/9
    # Print the result in a user-friendly format
    print(f"{temp_value}°F is equal to {converted_temp:.2f}°C")

# Handle invalid inputs (anything other than 'C' or 'F')
else:
    print("Invalid Input! Please enter the temperature in the format: 37.5C or 99.5F")
