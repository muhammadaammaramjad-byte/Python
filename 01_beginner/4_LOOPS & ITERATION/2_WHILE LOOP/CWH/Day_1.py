
# ============================================================
# PYTHON LOOPS: FOR LOOP VS WHILE LOOP
# ============================================================
#
# TOPIC:
# 1. for loop
# 2. while loop
# 3. range()
# 4. Loop conditions
# 5. Counter initialization
# 6. Counter increment
# 7. Loop termination
# 8. Same problem, different solutions
#
# ============================================================


# ============================================================
# 1. FOR LOOP — POLISHED VERSION
# ============================================================

# Print numbers from 0 to 9.

for i in range(10):
    print(i)

# OUTPUT:
#
# 0
# 1
# 2
# 3
# 4
# 5
# 6
# 7
# 8
# 9


# EXPLANATION:
#
# range(10) generates numbers from 0 to 9.
#
# The FOR loop automatically:
# 1. Gets the next number.
# 2. Assigns it to i.
# 3. Executes the loop body.
# 4. Moves to the next number.
# 5. Stops when the iterable is exhausted.
#
# You do not need to manually increase i.


# ============================================================
# 2. WHILE LOOP — YOUR FIRST EXPERIMENT
# ============================================================

i = 10

while i < 10:
    print(i)
    i += 1

# OUTPUT:
#
# Nothing!

# WHY?
#
# Initial value:
# i = 10
#
# Condition:
# i < 10
#
# Evaluation:
# 10 < 10 = False
#
# The condition is False before the loop starts.
# Therefore, the loop body never executes.


# ============================================================
# 3. WHILE LOOP — CORRECTED VERSION
# ============================================================

i = 0

while i < 10:

    print(i)

    i += 1

# OUTPUT:
#
# 0
# 1
# 2
# 3
# 4
# 5
# 6
# 7
# 8
# 9


# EXPLANATION:
#
# STEP 1:
# i = 0
#
# STEP 2:
# Check i < 10.
#
# STEP 3:
# If True, print i.
#
# STEP 4:
# Increase i by 1.
#
# STEP 5:
# Check the condition again.
#
# STEP 6:
# When i = 10:
#
# 10 < 10 = False
#
# The loop stops.


# ============================================================
# 4. SAME PROBLEM — TWO DIFFERENT SOLUTIONS
# ============================================================

# PROBLEM:
# Print numbers from 1 to 5.


# SOLUTION A: FOR LOOP

for number in range(1, 6):
    print(number)

# OUTPUT:
#
# 1
# 2
# 3
# 4
# 5


# SOLUTION B: WHILE LOOP

number = 1

while number <= 5:

    print(number)

    number += 1

# OUTPUT:
#
# 1
# 2
# 3
# 4
# 5


# BOTH SOLUTIONS PRODUCE THE SAME OUTPUT.
#
# DIFFERENCE:
#
# FOR:
# Python gets values from range().
#
# WHILE:
# Python checks a condition and repeats
# until that condition becomes False.


# ============================================================
# 5. IMPORTANT DIFFERENCES
# ============================================================

# FOR LOOP:
#
# for item in iterable:
#     statements
#
# Best when:
# - Iterating through a list.
# - Iterating through a tuple.
# - Iterating through a string.
# - Iterating through a dictionary.
# - Processing a known range of values.
#
#
# WHILE LOOP:
#
# while condition:
#     statements
#
# Best when:
# - Repeating until a condition changes.
# - Waiting for user input.
# - Validating user input.
# - Implementing retry logic.
# - Running until a particular event occurs.


# ============================================================
# 6. YOUR MISTAKES — EXPLAINED AND CORRECTED
# ============================================================

# MISTAKE 1: INITIAL VALUE
# ------------------------------------------------------------

# YOUR CODE:

i = 10

while i < 10:
    print(i)
    i += 1

# PROBLEM:
# The initial condition is already False.
#
# CORRECT:

i = 0

while i < 10:
    print(i)
    i += 1


# MISTAKE 2: FOR LOOP AND MANUAL COUNTER
# ------------------------------------------------------------

# FOR LOOP:

for i in range(10):
    print(i)

# You do not need:
# i += 1
#
# The FOR loop automatically advances
# through the iterable.


# WHILE LOOP:

i = 0

while i < 10:
    print(i)
    i += 1

# You must update i yourself.
#
# Otherwise, the condition may remain True forever.


# MISTAKE 3: THINKING WHILE CANNOT DO WHAT FOR CAN
# ------------------------------------------------------------

# Your assumption:
#
# FOR can solve an issue.
# WHILE cannot solve the same issue.

# CORRECTION:
#
# Both can solve many of the same problems.
#
# Example:

# FOR:
for i in range(10):
    print(i)

# WHILE:
i = 0

while i < 10:
    print(i)
    i += 1

# Both print 0 through 9.


# ============================================================
# 7. ADVANCED EXAMPLE — USER INPUT
# ============================================================

# A WHILE LOOP is useful when the number of attempts
# is not known in advance.

while True:

    password = input("Enter password: ")

    if password == "python123":

        print("Access granted!")
        break

    else:

        print("Incorrect password. Try again.")

# WHY WHILE?
#
# We do not know how many attempts the user needs.
#
# The loop continues until the correct password
# is entered and break executes.
#
# NOTE:
# This is a learning example, not secure authentication.


# ============================================================
# 8. ADVANCED EXAMPLE — ITERATING THROUGH A LIST
# ============================================================

items = ["apple", "banana", "mango"]

# FOR LOOP:

for item in items:
    print(item)


# WHILE LOOP:

index = 0

while index < len(items):

    print(items[index])

    index += 1

# BOTH PRODUCE:
#
# apple
# banana
# mango


# ============================================================
# 9. BEST WAY ADVICE
# ============================================================

# 1. Use FOR when processing an iterable.
#
# 2. Use WHILE when repetition depends on a condition.
#
# 3. FOR automatically retrieves the next item.
#
# 4. WHILE requires you to manage the condition.
#
# 5. Always check the initial condition of a WHILE loop.
#
# 6. Remember to update your counter when necessary.
#
# 7. Avoid infinite loops unless they are intentional.
#
# 8. Do not use WHILE just because you can.
#    Prefer the simplest loop for the problem.


# ============================================================
# 10. YOUR NEXT PRACTICE TASK
# ============================================================

# TASK 1: PRINT EVEN NUMBERS
#
# Print even numbers from 2 to 20.
#
# Requirements:
# - First use FOR.
# - Then use WHILE.
# - Compare both solutions.


# TASK 2: COUNTDOWN
#
# Print:
#
# 10
# 9
# 8
# 7
# 6
# 5
# 4
# 3
# 2
# 1
# 0
# GO!
#
# Requirements:
# - Use WHILE.
# - Start from 10.
# - Decrease by 1.
# - Stop at 0.
# - Print GO! after the loop.


# TASK 3: UNKNOWN NUMBER OF INPUTS
#
# Ask the user to enter numbers repeatedly.
#
# Stop when the user enters 0.
#
# Requirements:
# - Use while True.
# - Use input().
# - Convert input to int.
# - Use break when the user enters 0.


# ============================================================
# END OF LESSON
# ============================================================
while True:
    number = int(input("Enter a number: "))

    if number == 0:
        print("Loop stopped!")
        break

    print(f"You entered: {number}")

# =================
for i in range(100):
    user = int(input("enter your number"))

    if user == 0:
        break

    i += 1

print(i)