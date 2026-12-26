
# ============================================================
# TASK 10: VALIDATE UNIQUE USERNAMES
# Topic: set() + Membership + Comparison
# ============================================================

# Original data
existing_usernames = {"ali_01", "sara_02", "ahmed_03"}

new_usernames = [
    "usman_04", "ali_01", "ayesha_05", "sara_02"
]

# 1. Create an empty set
accepted_usernames = set()

# 2. Loop through new usernames
for username in new_usernames:

    # 3. Accept only usernames that do not already exist
    if username not in existing_usernames:

        # 4. Add accepted username to both sets
        accepted_usernames.add(username)
        existing_usernames.add(username)

# 5. Print results
print("Accepted usernames:", accepted_usernames)
print("Updated existing usernames:", existing_usernames)
