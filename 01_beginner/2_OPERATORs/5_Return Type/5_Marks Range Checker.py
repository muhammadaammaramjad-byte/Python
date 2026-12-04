marks = int(input("Enter your marks: "))

# Check whether marks are between 0 and 100.
is_valid = 0 <= marks <= 100

# Print the Boolean result.
print(f"\nMarks: {marks}")
print(f"Valid marks: {is_valid}")

if is_valid:
    print("Your marks are within the valid range.")
else:
    print("Invalid marks. Enter a value between 0 and 100.")