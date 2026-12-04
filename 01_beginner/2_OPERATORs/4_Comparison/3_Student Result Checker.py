# ==========================================
# Python Journey — Week 01
# Project: Marks Comparison Checker
# ==========================================

# Ask the user for their marks
marks = int(input("Enter your marks: "))

# Compare marks with 50
print("\n========== Marks Comparison ==========")

print(f"Marks equal to 50:       {marks == 50}")
print(f"Marks greater than 50:   {marks > 50}")
print(f"Marks less than 50:      {marks < 50}")

# Check pass or fail
if marks >= 50:
    print(f"\nCongratulations! You passed with {marks} marks.")
else:
    print(f"\nSorry! You failed with {marks} marks.")

print("======================================")