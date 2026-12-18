
# ============================================================
# TASK: FIND THE FIRST NON-REPEATED CHARACTER
# Topic: for loop + if + count() + break
# ============================================================

# 1. INPUT STRING
input_str = "programming"

# 2. LOOP THROUGH EACH CHARACTER
for char in input_str:

    # 3. CHECK CHARACTER FREQUENCY
    if input_str.count(char) == 1:

        # 4. DISPLAY FIRST NON-REPEATED CHARACTER
        print(f"First non-repeated character: {char}")

        # 5. STOP THE LOOP
        break


# ============================================================
# EXPECTED OUTPUT
# ============================================================

# First non-repeated character: p


# ============================================================
# 6. YOUR ORIGINAL CODE
# ============================================================

input_str = "programming"

for char in input_str:
    print(char)

    if input_str.count(char) == 1:
        print("this is", char)
        break

# YOUR OUTPUT:
#
# p
# this is p

# RESULT:
# Correct logic!
#
# The first print(char) is unnecessary if you only
# want to display the final answer.


# ============================================================
# 7. MISTAKES EXPLAINED & CORRECTED
# ============================================================

# There are NO logical mistakes.
# Only three improvements:

# IMPROVEMENT 1: EXTRA PRINT

# Your code:
print(char)

# Problem:
# Prints every character checked.
#
# Correction:
# Remove it if you only want the final answer.


# IMPROVEMENT 2: OUTPUT MESSAGE

# Your code:
print("this is", char)

# Better:
print(f"First non-repeated character: {char}")

# Why?
# The output becomes more descriptive.


# IMPROVEMENT 3: VARIABLE NAMING

# Your code:
input_str

# Alternative:
text

# Both are correct.
# Choose meaningful names that make your code readable.


# ============================================================
# 8. STEP-BY-STEP EXECUTION
# ============================================================

# Original string:
# programming
#
# Character    Frequency    Condition
# ------------------------------------
# p            1            TRUE
#
# Since p appears exactly once:
# The if condition becomes True.
#
# print() displays p.
#
# break stops the loop.
#
# Final answer: p


# ============================================================
# 9. UNDERSTAND count()
# ============================================================

text = "programming"

print(text.count("p"))  # 1
print(text.count("r"))  # 2
print(text.count("o"))  # 1
print(text.count("g"))  # 2
print(text.count("a"))  # 1
print(text.count("m"))  # 2

# count() counts how many times a character appears.


# ============================================================
# 10. UNDERSTAND break
# ============================================================

numbers = [10, 20, 30, 40, 50]

for num in numbers:

    if num == 30:
        print("Found:", num)
        break

# OUTPUT:
# Found: 30

# break immediately terminates the loop.


# ============================================================
# 11. BEST WAY ADVICE
# ============================================================

# Remember these four concepts:

# for:
# Visits characters one by one.

# count():
# Counts character occurrences.

# if:
# Checks whether a condition is True.

# break:
# Stops the loop after finding the answer.

# IMPORTANT:
#
# count(char) == 1  -> Non-repeated character
# count(char) > 1   -> Repeated character
# break             -> Stop searching


# ============================================================
# 12. NEW PRACTICE TASK
# TASK: FIND THE FIRST REPEATED CHARACTER
# Topic: for + if + count() + break
# ============================================================

# DATA:
text = "programming"

# REQUIREMENTS:
#
# 1. Use a for loop.
# 2. Check characters one by one.
# 3. Use count() to check frequency.
# 4. Find the FIRST character that appears
#    more than once.
# 5. Print the character.
# 6. Use break to stop the loop.
#
# EXPECTED OUTPUT:
#
# First repeated character: r
#
# YOUR CHALLENGE:
# Write the solution yourself.
# Don't use sets or other shortcuts.
# ============================================================


# TASK: FIND THE FIRST REPEATED CHARACTER
# Topic: for loop + count() + if + break

text = "programming"

for char in text:

    if text.count(char) > 1:
        print("First repeated character:", char)
        break
# ============================================================
# First repeated character: r
# ============================================================


# TASK: FIND THE SECOND REPEATED CHARACTER

text = "programming"
repeated_count = 0

for char in text:

    if text.count(char) > 1:
        repeated_count += 1

        if repeated_count == 2:
            print("Second repeated character:", char)
            break
