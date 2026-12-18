
# ============================================================
# TOPIC: WHILE LOOP — COUNTING UP AND COUNTING DOWN
# LEVEL: BEGINNER → PROFESSIONAL CODING HABITS
# ============================================================


# ============================================================
# 1. POLISHED VERSION
# ============================================================

# EXAMPLE 1: COUNTING UP (0 TO 9)

i = 0

while i < 10:
    print(i)
    i += 1


# EXAMPLE 2: COUNTING DOWN (10 TO 1)

i = 10

while i > 0:
    print(i)
    i -= 1


# ============================================================
# 2. EXPECTED OUTPUT
# ============================================================

# EXAMPLE 1:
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
#
#
# EXAMPLE 2:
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


# ============================================================
# 3. HOW EXAMPLE 1 WORKS — COUNTING UP
# ============================================================

i = 0

while i < 10:
    print(i)
    i += 1

# STEP-BY-STEP:
#
# 1. i = 0
#    The counter starts at 0.
#
# 2. while i < 10:
#    Python checks whether i is less than 10.
#
# 3. print(i)
#    Prints the current value.
#
# 4. i += 1
#    Increases i by 1.
#
# 5. Python checks the condition again.
#
# 6. When i becomes 10:
#    10 < 10 is False.
#
# 7. The loop stops.
#
# IMPORTANT:
# The number 10 is NOT printed because the condition
# requires i to be less than 10.


# ============================================================
# 4. HOW EXAMPLE 2 WORKS — COUNTING DOWN
# ============================================================

i = 10

while i > 0:
    print(i)
    i -= 1

# STEP-BY-STEP:
#
# 1. i = 10
#    The counter starts at 10.
#
# 2. while i > 0:
#    Python checks whether i is greater than 0.
#
# 3. print(i)
#    Prints the current value.
#
# 4. i -= 1
#    Decreases i by 1.
#
# 5. Python checks the condition again.
#
# 6. When i becomes 0:
#    0 > 0 is False.
#
# 7. The loop stops.
#
# IMPORTANT:
# The number 0 is NOT printed because the condition
# requires i to be greater than 0.


# ============================================================
# 5. UNDERSTANDING THE OPERATORS
# ============================================================

# INCREMENT: Increase a value.

i = 5
i += 1

print(i)  # 6


# DECREMENT: Decrease a value.

i = 5
i -= 1

print(i)  # 4


# These are shorthand forms:

# i += 1  means  i = i + 1
# i -= 1  means  i = i - 1


# ============================================================
# 6. MISTAKES — EXPLAINED AND CORRECTED
# ============================================================

# MISTAKE 1: WRONG STARTING VALUE FOR COUNTING UP

# WRONG:
#
# i = 10
#
# while i < 10:
#     print(i)
#     i += 1
#
# WHY?
# The condition 10 < 10 is False.
# The loop body never runs.


# CORRECT:
i = 0

while i < 10:
    print(i)
    i += 1


# ------------------------------------------------------------
# MISTAKE 2: FORGETTING TO INCREASE THE COUNTER
# ------------------------------------------------------------

# WRONG:
#
# i = 0
#
# while i < 5:
#     print(i)
#
# WHY?
# i never changes.
# The condition remains True forever.
# This creates an infinite loop.


# CORRECT:
i = 0

while i < 5:
    print(i)
    i += 1


# ------------------------------------------------------------
# MISTAKE 3: WRONG DIRECTION FOR COUNTING DOWN
# ------------------------------------------------------------

# WRONG:
#
# i = 10
#
# while i > 0:
#     print(i)
#     i += 1
#
# WHY?
# i keeps increasing: 10, 11, 12, 13...
# It will never reach 0.


# CORRECT:
i = 10

while i > 0:
    print(i)
    i -= 1


# ------------------------------------------------------------
# MISTAKE 4: USING THE WRONG CONDITION
# ------------------------------------------------------------

# WRONG:
#
# i = 10
#
# while i >= 0:
#     print(i)
#     i -= 1
#
# This prints 10 down to 0.
# It is not wrong Python, but it does NOT match
# the requirement to stop at 1.


# CORRECT:
i = 10

while i > 0:
    print(i)
    i -= 1


# ============================================================
# 7. BEST-WAY ADVICE
# ============================================================

# 1. Always choose the correct starting value.
#
#    Counting up:   i = 0
#    Counting down: i = 10
#
# 2. Choose a condition that matches your goal.
#
#    Counting up:   while i < 10
#    Counting down: while i > 0
#
# 3. Update the counter inside the loop.
#
#    Counting up:   i += 1
#    Counting down: i -= 1
#
# 4. Check whether your loop can eventually stop.
#
# 5. Use meaningful variable names in larger programs.
#
#    Example:
#    counter = 0
#
# 6. Avoid unnecessary parentheses.
#
#    Preferred: while i < 10:
#    Also valid: while (i < 10):
#
# PROFESSIONAL HABIT:
# Before running a while loop, ask yourself:
#
# - Where does the counter start?
# - What condition keeps the loop running?
# - How does the counter change?
# - When will the condition become False?


# ============================================================
# 8. PRACTICE TASKS
# ============================================================

# TASK 1: COUNTING UP
#
# Requirements:
# 1. Start from 1.
# 2. Use a while loop.
# 3. Print numbers from 1 to 20.
# 4. Increase the counter by 1.
#
# Expected output:
# 1
# 2
# 3
# ...
# 20


# TASK 2: COUNTING DOWN
#
# Requirements:
# 1. Start from 20.
# 2. Use a while loop.
# 3. Print numbers from 20 down to 1.
# 4. Decrease the counter by 1.
#
# Expected output:
# 20
# 19
# 18
# ...
# 1

# ============================================================
# FINAL CONCEPT
# ============================================================

# COUNTING UP:
# Start → 0
# Condition → i < 10
# Update → i += 1
#
# COUNTING DOWN:
# Start → 10
# Condition → i > 0
# Update → i -= 1
#
# REMEMBER:
# A while loop repeats as long as its condition is True.
# It stops when its condition becomes False.
# ============================================================
# TASK 1: COUNT UP (1 TO 20)


i = 1

while i <= 20:
    print(i)
    i += 1

# TASK 2: COUNT DOWN (20 TO 1)

i = 20

while i >= 1:
    print(i)
    i -= 1
