# ============================================================
# TASK 02: Weekend Checker
# Topic: or (Multiple Conditions)
# ============================================================

# Ask the user to enter a day.
# If day is "Saturday" OR "Sunday":
#     Print "Weekend!"
# Otherwise:
#     Print "Weekday!"


# Step 1: Get user input.
day = input("Enter a day of the week: ").strip().lower()


# Step 2: Check whether the day is Saturday or Sunday.
if day == "saturday" or day == "sunday":
    print("Weekend!")
else:
    print("Weekday!")


# ============================================================
# EXPECTED OUTPUT 1: Saturday
# ============================================================

# Enter a day of the week: saturday
# Weekend!


# ============================================================
# EXPECTED OUTPUT 2: Sunday
# ============================================================

# Enter a day of the week: sunday
# Weekend!


# ============================================================
# EXPECTED OUTPUT 3: Monday
# ============================================================

# Enter a day of the week: monday
# Weekday!


# ============================================================
# ALTERNATIVE: USING in
# ============================================================

if day in ["saturday", "sunday"]:
    print("Weekend!")
else:
    print("Weekday!")


# ============================================================
# IMPORTANT CONCEPTS
# ============================================================

# or = At least ONE condition must be True.

if day == "saturday" or day == "sunday":
    print("Weekend!")


# Incorrect:
if day == "saturday" or "sunday":
    print("Weekend!")

# Why?
# "sunday" is a non-empty string, so it is always truthy.

# Correct:
if day == "saturday" or day == "sunday":
    print("Weekend!")