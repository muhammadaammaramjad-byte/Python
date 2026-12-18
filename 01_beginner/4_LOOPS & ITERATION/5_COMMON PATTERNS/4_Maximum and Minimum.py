
# ============================================================
# TASK 4: FIND MAXIMUM AND MINIMUM
# Topic: Accumulator-style updating + comparison + for loop
# ============================================================

# 1. DATA
temperatures = [32, 25, 38, 19, 29, 41, 22]

# 2. INITIALIZE MAXIMUM AND MINIMUM
# Use the first list item as the starting value.
maximum = temperatures[0]
minimum = temperatures[0]

# 3. CHECK EVERY TEMPERATURE
for temperature in temperatures:

    # Update maximum if a larger value is found.
    if temperature > maximum:
        maximum = temperature

    # Update minimum if a smaller value is found.
    if temperature < minimum:
        minimum = temperature

# 4. DISPLAY RESULTS
print("Maximum temperature:", maximum)
print("Minimum temperature:", minimum)


# ============================================================
# EXPECTED OUTPUT
# ============================================================
#
# Maximum temperature: 41
# Minimum temperature: 19
#
#
# ============================================================
# HOW THE CODE WORKS
# ============================================================
#
# STEP 1: INITIALIZATION
#
# maximum = temperatures[0]
# minimum = temperatures[0]
#
# temperatures[0] is 32.
#
# Initially:
# maximum = 32
# minimum = 32
#
#
# STEP 2: COMPARISON
#
# Each temperature is compared with the current maximum
# and minimum.
#
# STEP 3: UPDATE MAXIMUM
#
# If temperature > maximum:
#     maximum = temperature
#
# STEP 4: UPDATE MINIMUM
#
# If temperature < minimum:
#     minimum = temperature
#
#
# ============================================================
# STEP-BY-STEP EXECUTION
# ============================================================
#
# Starting values:
# maximum = 32
# minimum = 32
#
# Temperature   Maximum   Minimum
# --------------------------------
# 32              32        32
# 25              32        25
# 38              38        25
# 19              38        19
# 29              38        19
# 41              41        19
# 22              41        19
#
# Final maximum = 41
# Final minimum = 19
#
#
# ============================================================
# MISTAKES IN THE ORIGINAL CODE
# ============================================================
#
# MISTAKE 1: USING FIXED NUMBERS
#
# Incorrect:
# if i >= 38:
#
# This checks whether a value is at least 38.
# It does not determine the maximum.
#
# Correct:
# if temperature > maximum:
#
# This compares the current value with the highest
# value found so far.
#
#
# MISTAKE 2: PRINTING INSTEAD OF UPDATING
#
# Incorrect:
# print("Maximum temperature:", i)
#
# This only displays a matching value.
# It does not remember the maximum.
#
# Correct:
# maximum = temperature
#
# This updates the stored maximum value.
#
#
# MISTAKE 3: NOT INITIALIZING VARIABLES
#
# Always initialize maximum and minimum before
# comparing values.
#
# Correct:
# maximum = temperatures[0]
# minimum = temperatures[0]
#
#
# MISTAKE 4: SPELLING
#
# temmperature  -> temperature
# tenperature   -> temperature
#
#
# ============================================================
# IMPORTANT PYTHON CONCEPTS
# ============================================================
#
# maximum:
# Stores the largest value found so far.
#
# minimum:
# Stores the smallest value found so far.
#
# > :
# Checks whether a value is greater.
#
# < :
# Checks whether a value is smaller.
#
# temperatures[0]:
# Accesses the first item in the list.
#
#
# ============================================================
# BEST PRACTICE ADVICE
# ============================================================
#
# MAXIMUM PATTERN:
#
# maximum = numbers[0]
#
# for number in numbers:
#     if number > maximum:
#         maximum = number
#
#
# MINIMUM PATTERN:
#
# minimum = numbers[0]
#
# for number in numbers:
#     if number < minimum:
#         minimum = number
#
# REMEMBER:
#
# Initialize -> Compare -> Update -> Display
#
# Do not use max() or min() for this exercise.
#
# ============================================================
# EXTRA CHALLENGE
# ============================================================
#
# Change the list:
#
# temperatures = [15, 42, 8, 55, 31, 12, 60]
#
# Find:
# Maximum temperature: 60
# Minimum temperature: 8
#
# Try solving it without looking at the solution.
#
# ============================================================
