# ============================================================
# TASK 07: TEMPERATURE CLASSIFIER
# Topic: Multiple conditions (if / elif / else)
# ============================================================


# 1. POLISHED VERSION
# ------------------------------------------------------------
# Ask the user to enter the temperature in Celsius.
#
# Classification rules:
#
# - Below 10°C:
#       Print "Cold"
#
# - From 10°C to 25°C (inclusive):
#       Print "Moderate"
#
# - Above 25°C:
#       Print "Hot"
#
# Requirements:
# - Use if-elif-else.
# - Check conditions in the correct order.
# - Only one classification should be printed.


# 2. YOUR ORIGINAL CODE (FIRST ATTEMPT)
# ------------------------------------------------------------

temperature = float(input("Enter the temperature in Celsius: "))

if temperature <= 10:
    if temperature >= 10 and temperature <= 25:
        print("Moderate")
    else:
        print("Hot")
else:
    print("Cold")


# 3. OUTPUT OF YOUR FIRST ATTEMPT
# ------------------------------------------------------------

# Enter the temperature in Celsius: 25
# Cold


# 4. MISTAKES SECTION
# ------------------------------------------------------------

# MISTAKE 1: Incorrect condition
#
# Original:
#     if temperature <= 10:
#
# Problem:
#     This condition includes 10 and every value below 10.
#     Therefore, temperature = 25 does not enter this block.
#
# Correction:
#     if temperature < 10:
#
# Explanation:
#     The task says BELOW 10, not 10 or below.


# MISTAKE 2: Incorrect use of nested if
#
# Original:
#     if temperature <= 10:
#         if temperature >= 10 and temperature <= 25:
#
# Problem:
#     You are checking the Moderate condition inside
#     the Cold condition.
#
#     These conditions cannot both be True:
#         temperature <= 10
#         temperature >= 10 and temperature <= 25
#
# Correction:
#     Use elif to check the next temperature range.


# MISTAKE 3: Incorrect classification
#
# Original:
#     else:
#         print("Hot")
#
# Problem:
#     The nested else does not correctly represent
#     the Hot temperature range.
#
# Correction:
#     Use a final else for temperatures above 25.


# MISTAKE 4: Second attempt — IndentationError
#
# Original:
#     if temperature <= 10:
#     elif temperature >= 10 and temperature <= 25:
#
# Problem:
#     You cannot place elif immediately after if
#     without giving the if statement an indented body.
#
# Correction:
#     if temperature < 10:
#         print("Cold")
#     elif temperature >= 10 and temperature <= 25:
#         print("Moderate")
#     else:
#         print("Hot")
#
# Explanation:
#     Every if and elif must have an indented body.
#     Use 4 spaces for indentation.


# 5. CORRECTED VERSION — BEST APPROACH
# ------------------------------------------------------------

temperature = float(input("Enter the temperature in Celsius: "))

if temperature < 10:
    print("Cold")
elif temperature <= 25:
    print("Moderate")
else:
    print("Hot")


# 6. OUTPUT EXAMPLES
# ------------------------------------------------------------

# Example 1:
# Enter the temperature in Celsius: 5
# Cold
#
# Example 2:
# Enter the temperature in Celsius: 10
# Moderate
#
# Example 3:
# Enter the temperature in Celsius: 25
# Moderate
#
# Example 4:
# Enter the temperature in Celsius: 30
# Hot


# 7. UNDERSTAND THE LOGIC
# ------------------------------------------------------------

# Python checks conditions from TOP to BOTTOM.
#
# Example: temperature = 25
#
# Step 1:
#     25 < 10
#     False
#
# Step 2:
#     25 <= 25
#     True
#
# Step 3:
#     Python executes the elif block.
#
# Result:
#     Moderate
#
# IMPORTANT:
# Once Python finds a True condition in an
# if-elif-else structure, it skips the remaining blocks.


# 8. BEST WAY ADVICE
# ------------------------------------------------------------

# 1. Always check conditions in logical order.
#
# 2. Use < when the boundary value is excluded.
#    Example: temperature < 10
#
# 3. Use <= when the boundary value is included.
#    Example: temperature <= 25
#
# 4. Use elif for additional conditions.
#
# 5. Use else for the remaining possibilities.
#
# 6. Avoid unnecessary nested if statements.
#
# 7. Test boundary values:
#       9.9  -> Cold
#       10   -> Moderate
#       25   -> Moderate
#       25.1 -> Hot
#
# BEST PRACTICE:
# You do not need to write:
#
# elif temperature >= 10 and temperature <= 25:
#
# Because the previous if already checked:
#     temperature < 10
#
# Python knows that the remaining temperature
# must be 10 or higher.
#
# Therefore, this is enough:
#     elif temperature <= 25:


# ============================================================
# FINAL RESULT
# ============================================================
# First attempt: Logical mistakes.
# Second attempt: IndentationError.
# Corrected version: Works as required.
#
# KEY LESSON:
# if -> First condition
# elif -> Another condition
# else -> Everything remaining
# ============================================================