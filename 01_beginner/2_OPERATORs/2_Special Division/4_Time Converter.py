
# Ask the user to enter total seconds.
total_seconds = int(input("Enter total seconds: "))

# Convert seconds into complete minutes and remaining seconds.
minutes = total_seconds // 60
remaining_seconds = total_seconds % 60

# Display the result.
print(f"Minutes: {minutes}")
print(f"Seconds: {remaining_seconds}")

# Minutes: 0
# Seconds: 30