# ============================================================
# TASK 05: Positive Number and Even/Odd
# Topic: Nested Conditions
# ============================================================

# Ask the user to enter an integer.
num = int(input("Enter an integer: "))

# First check whether the number is positive.
# If positive, check whether it is even or odd.
# Otherwise, check whether it is zero or negative.

if num > 0:
    if num % 2 == 0:
        print("Positive even number.")
    else:
        print("Positive odd number.")
else:
    if num == 0:
        print("Zero.")
    else:
        print("Negative number.")

# Expected Output 1:
# Enter an integer: 12
# Positive even number.

# Expected Output 2:
# Enter an integer: 7
# Positive odd number.

# Expected Output 3:
# Enter an integer: 0
# Zero.

# Expected Output 4:
# Enter an integer: -5
# Negative number.


# ============================================================
# IMPORTANT: UNDERSTAND THE MODULO (%) OPERATOR
# ============================================================

print(30 % 2)  # Output: 0 (Even)
print(15 % 2)  # Output: 1 (Odd)

# Rule:
# Remainder 0 = Even
# Remainder 1 = Odd


# ============================================================
# YOUR ORIGINAL LOGIC — CORRECTED
# ============================================================

num = int(input("Enter an integer: "))

if num > 0:
    if num % 2 == 0:
        print("Even")
    else:
        print("Odd")
else:
    print("Number is not positive.")

# Expected Output:
# Enter an integer: 12
# Even