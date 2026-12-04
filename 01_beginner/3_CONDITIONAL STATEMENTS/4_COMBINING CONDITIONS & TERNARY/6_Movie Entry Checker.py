# ============================================================
# TASK 06: MOVIE ENTRY CHECKER
# Topic: Parentheses (and / or)
# ============================================================


# 1. POLISHED VERSION
# ------------------------------------------------------------
# Set the following variables:
# - has_ticket = True
# - has_id = False
# - is_adult = True
#
# Entry requirements:
# - A person must have a valid ticket AND
# - (a valid ID OR adult status).
#
# Use parentheses to group conditions.
#
# If both requirements are satisfied:
#     Print "Entry allowed."
# Otherwise:
#     Print "Entry denied."


# 2. YOUR ORIGINAL CODE
# ------------------------------------------------------------

has_ticket = True
has_id = False
is_adult = True

if (has_id or is_adult) and has_ticket:
    print("entry allowed")
else:
    print("entry not allowed")


# 3. OUTPUT
# ------------------------------------------------------------

# entry allowed


# 4. MISTAKES SECTION
# ------------------------------------------------------------

# Your original code has NO syntax or logical mistakes.
#
# Minor improvements:
#
# Mistake 1: Output capitalization
# Original:
#     print("entry allowed")
#
# Correction:
#     print("Entry allowed.")
#
# Explanation:
# Follow the exact output format given in the task.
#
#
# Mistake 2: Output wording
# Original:
#     print("entry not allowed")
#
# Correction:
#     print("Entry denied.")
#
# Explanation:
# Use the exact requested message.
#
# Important:
# These are formatting improvements, not Python errors.


# 5. BEST VERSION
# ------------------------------------------------------------

has_ticket = True
has_id = False
is_adult = True

if has_ticket and (has_id or is_adult):
    print("Entry allowed.")
else:
    print("Entry denied.")


# 6. UNDERSTAND THE LOGIC
# ------------------------------------------------------------

# Given:
#
# has_ticket = True
# has_id = False
# is_adult = True
#
# Step 1: Evaluate OR
#
# has_id or is_adult
# False or True
# = True
#
# Step 2: Evaluate AND
#
# has_ticket and True
# True and True
# = True
#
# Final result:
# Entry allowed.


# 7. TEST DIFFERENT CONDITIONS
# ------------------------------------------------------------

# has_ticket = True
# has_id = True
# is_adult = False
# Result: Entry allowed.
#
# has_ticket = True
# has_id = False
# is_adult = False
# Result: Entry denied.
#
# has_ticket = False
# has_id = True
# is_adult = True
# Result: Entry denied.
#
# has_ticket = True
# has_id = False
# is_adult = True
# Result: Entry allowed.


# 8. BEST WAY ADVICE
# ------------------------------------------------------------

# 1. Use parentheses to make grouped conditions clear.
#
# 2. Remember:
#       AND = Both conditions must be True.
#       OR  = At least one condition must be True.
#
# 3. Put the main requirement first:
#       has_ticket
#
# 4. Group alternative requirements:
#       (has_id or is_adult)
#
# 5. Test different True/False combinations.
#
# IMPORTANT:
# These two expressions are logically equivalent:
#
# if (has_id or is_adult) and has_ticket:
#
# if has_ticket and (has_id or is_adult):
#
# Python allows both. The second version emphasizes
# the ticket requirement first.


# ============================================================
# FINAL RESULT: TASK 06 COMPLETED SUCCESSFULLY
# ============================================================