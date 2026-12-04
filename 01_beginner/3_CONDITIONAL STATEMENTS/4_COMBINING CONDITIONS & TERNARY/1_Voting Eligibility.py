# ============================================================
# TASK 01: Voting Eligibility
# Topic: and (Multiple Conditions)
# ============================================================

# Ask the user for:
# - Age
# - Citizenship status (True/False)
#
# Requirements:
# - Age must be 18 or above.
# - Citizenship must be True.
#
# If BOTH conditions are True:
#     Print "Eligible to vote."
# Otherwise:
#     Print "Not eligible to vote."


# Step 1: Get user input.
age = int(input("Enter your age: "))

citizenship = (
    input("Are you a citizen? (True/False): ").strip().lower() == "true"
)


# Step 2: Check both conditions using and.
if age >= 18 and citizenship:
    print("Eligible to vote.")
else:
    print("Not eligible to vote.")


# ============================================================
# EXPECTED OUTPUT 1: Eligible
# ============================================================

# Enter your age: 19
# Are you a citizen? (True/False): true
# Eligible to vote.


# ============================================================
# EXPECTED OUTPUT 2: Underage
# ============================================================

# Enter your age: 16
# Are you a citizen? (True/False): true
# Not eligible to vote.


# ============================================================
# EXPECTED OUTPUT 3: Not a Citizen
# ============================================================

# Enter your age: 25
# Are you a citizen? (True/False): false
# Not eligible to vote.


# ============================================================
# EXPECTED OUTPUT 4: Both Conditions False
# ============================================================

# Enter your age: 16
# Are you a citizen? (True/False): false
# Not eligible to vote.


# ============================================================
# ALTERNATIVE: NESTED CONDITIONS
# ============================================================

if age >= 18:
    if citizenship:
        print("Eligible to vote.")
    else:
        print("Not eligible to vote.")
else:
    print("Not eligible to vote.")


# ============================================================
# IMPORTANT CONCEPTS
# ============================================================

# 1. Convert input into a Boolean value.
citizenship = input("Are you a citizen? ").strip().lower() == "true"

# 2. Both conditions must be True.
if age >= 18 and citizenship:
    print("Eligible to vote.")

# 3. Do not compare a Boolean with a string.
# Incorrect:
# citizenship == "true"

# Correct:
# citizenship

# 4. Remember the colon.
if age >= 18 and citizenship:
    print("Eligible")