# ============================================================
# TASK 5: MULTIPLICATION TABLE
# Topic: while loop + multiplication + f-string
# ============================================================


# 1. INITIAL VALUES
number = 5
count = 1


# 2. WHILE LOOP
while count <= 10:

    # 3. MULTIPLICATION
    result = number * count

    # 4. DISPLAY RESULT
    print(f"{number} x {count} = {result}")

    # 5. INCREMENT COUNTER
    count += 1


# ============================================================
# OUTPUT
# ============================================================

# 5 x 1 = 5
# 5 x 2 = 10
# 5 x 3 = 15
# 5 x 4 = 20
# 5 x 5 = 25
# 5 x 6 = 30
# 5 x 7 = 35
# 5 x 8 = 40
# 5 x 9 = 45
# 5 x 10 = 50


# ============================================================
# UNDERSTANDING: HOW DOES THIS CODE WORK?
# ============================================================

# INITIAL VALUES:
number = 5
count = 1

# number = 5
# This is the number whose multiplication table we want.

# count = 1
# This is our counter. It starts at 1.


# WHILE CONDITION:
while count <= 10:

# Python checks:
# Is count less than or equal to 10?
#
# YES -> Execute the loop.
# NO  -> Stop the loop.


# MULTIPLICATION:
result = number * count

# First iteration:
# 5 * 1 = 5
#
# Second iteration:
# 5 * 2 = 10
#
# Third iteration:
# 5 * 3 = 15


# DISPLAY:
print(f"{number} x {count} = {result}")

# f-string inserts variable values into the string.
#
# Example:
# number = 5
# count = 1
# result = 5
#
# Output:
# 5 x 1 = 5


# INCREMENT:
count += 1

# This is shorthand for:
count = count + 1

# Every iteration increases count by 1.
#
# 1 -> 2 -> 3 -> 4 -> 5
# ...
# 9 -> 10 -> 11
#
# When count becomes 11:
# 11 <= 10 is FALSE.
# The loop stops.


# ============================================================
# LOOP EXECUTION: ITERATION BY ITERATION
# ============================================================

# Iteration | count | Multiplication | Result
# ------------------------------------------------
#     1     |   1   |     5 * 1      |    5
#     2     |   2   |     5 * 2      |   10
#     3     |   3   |     5 * 3      |   15
#     4     |   4   |     5 * 4      |   20
#     5     |   5   |     5 * 5      |   25
#     6     |   6   |     5 * 6      |   30
#     7     |   7   |     5 * 7      |   35
#     8     |   8   |     5 * 8      |   40
#     9     |   9   |     5 * 9      |   45
#    10     |  10   |     5 * 10     |   50
#
# Final count = 11
# Condition = 11 <= 10
# Result = FALSE
# Loop terminates.


# ============================================================
# MISTAKES SECTION: COMMON BEGINNER MISTAKES
# ============================================================


# MISTAKE 1: FORGETTING TO INCREMENT THE COUNTER
#
# Incorrect:
#
# while count <= 10:
#     print(number * count)
#
# Problem:
# count never changes.
# The condition always remains TRUE.
# This creates an infinite loop.
#
# Correct:
#
# while count <= 10:
#     print(number * count)
#     count += 1


# MISTAKE 2: WRONG CONDITION
#
# Incorrect:
#
# while count < 10:
#
# Problem:
# The loop stops when count reaches 10.
# You only get the table from 1 to 9.
#
# Correct:
#
# while count <= 10:
#
# This includes 10.


# MISTAKE 3: INCREMENT BEFORE PRINTING
#
# Incorrect:
#
# while count <= 10:
#     count += 1
#     print(number * count)
#
# Problem:
# The first multiplication becomes 5 * 2.
# You skip the multiplication by 1.
#
# Correct:
#
# while count <= 10:
#     print(number * count)
#     count += 1


# MISTAKE 4: USING ADDITION INSTEAD OF MULTIPLICATION
#
# Incorrect:
#
# result = number + count
#
# Problem:
# 5 + 1 = 6
# This is addition, not multiplication.
#
# Correct:
#
# result = number * count


# MISTAKE 5: WRONG VARIABLE NAME
#
# Incorrect:
#
# result = number * counter
#
# Problem:
# You initialized count, not counter.
# Python raises NameError if counter is undefined.
#
# Correct:
#
# result = number * count


# ============================================================
# BEST WAY ADVICE
# ============================================================

# 1. Initialize your variables before the loop.
# 2. Use a clear condition: count <= 10.
# 3. Perform multiplication inside the loop.
# 4. Print the result inside the loop.
# 5. Increment the counter after printing.
# 6. Always check where your loop starts and stops.
#
# REMEMBER:
#
# while = repeat while a condition is TRUE.
# count = controls the number of repetitions.
# *= multiplication is performed using the * operator.
# += 1 = moves the counter forward.
#
# YOUR LOGIC:
#
# Start -> Check -> Calculate -> Print -> Increment
#                              ↑             |
#                              └─────────────┘
#
# Repeat until the condition becomes FALSE.


# ============================================================
# TASK 6: MULTIPLICATION TABLE WITH USER INPUT
# Topic: input() + int() + while loop + multiplication
# ============================================================

# Requirements:
#
# 1. Ask the user to enter a number.
# 2. Convert the input into an integer.
# 3. Start count = 1.
# 4. Use a while loop.
# 5. Print the multiplication table from 1 to 10.
# 6. Use an f-string for the output.
#
# Expected example:
#
# Enter a number: 7
#
# 7 x 1 = 7
# 7 x 2 = 14
# 7 x 3 = 21
# 7 x 4 = 28
# 7 x 5 = 35
# 7 x 6 = 42
# 7 x 7 = 49
# 7 x 8 = 56
# 7 x 9 = 63
# 7 x 10 = 70
#
# IMPORTANT:
# Write the complete code yourself.
# Do not copy the previous solution.
# ============================================================

# MULTIPLICATION TABLE
# Topic: input + int + while + f-string

user = int(input("Enter a number: "))
count = 1

while count <= 10:
    result = user * count
    print(f"{user} x {count} = {result}")
    count += 1

# ================
while True:
    user = int(input("enter your number"))

    for count in range(10):
        print(f"{user} x {count} = {user * count}")