# ==========================================================
# PYTHON SETS: TASKS 1–5
# ==========================================================


# ----------------------------------------------------------
# TASK 1: REMOVE DUPLICATE VALUES
# Topic: set() + list conversion
# ----------------------------------------------------------

numbers = [10, 20, 10, 30, 20, 40, 30, 50]

# Convert the list into a set to remove duplicates.
unique_set = set(numbers)

# Convert the set back into a list.
unique_numbers = list(unique_set)

print("TASK 1: REMOVE DUPLICATES")
print("Unique numbers:", unique_numbers)
print("Total unique values:", len(unique_numbers))

# Note: Set order is not guaranteed.
# If you want sorted output, use:
print("Sorted unique numbers:", sorted(unique_numbers))


# ----------------------------------------------------------
# TASK 2: ADD MULTIPLE VALUES
# Topic: add() + update()
# ----------------------------------------------------------

skills = {"Python", "SQL"}

# Add one individual element.
skills.add("Statistics")

# Add multiple individual elements.
skills.update(["Pandas", "NumPy", "Matplotlib"])

print("\nTASK 2: ADD MULTIPLE VALUES")
print("Final skills:", skills)

# Check whether Python exists.
print("Python registered:", "Python" in skills)


# ----------------------------------------------------------
# TASK 3: SAFE ELEMENT REMOVAL
# Topic: remove() vs discard()
# ----------------------------------------------------------

products = {"Laptop", "Mouse", "Keyboard", "Monitor"}

# Remove an existing element.
products.remove("Mouse")

# Safely attempt to remove a possibly missing element.
products.discard("Printer")

print("\nTASK 3: SAFE ELEMENT REMOVAL")
print("Final products:", products)

# Explanation:
# remove() raises KeyError if the element does not exist.
# discard() does nothing if the element does not exist.


# ----------------------------------------------------------
# TASK 4: MEMBERSHIP-BASED FILTERING
# Topic: in + set lookup + loops
# ----------------------------------------------------------

registered_users = {"Ali", "Sara", "Ahmed"}

new_users = ["Sara", "Usman", "Ali", "Ayesha", "Ahmed"]

# Create two empty lists.
verified_users = []
unverified_users = []

# Check every user.
for user in new_users:

    if user in registered_users:
        verified_users.append(user)

    else:
        unverified_users.append(user)

print("\nTASK 4: USER VERIFICATION")
print("Verified users:", verified_users)
print("Unverified users:", unverified_users)


# ----------------------------------------------------------
# TASK 5: COUNT UNIQUE WORDS
# Topic: lower() + split() + set() + len()
# ----------------------------------------------------------

sentence = "python makes data analysis easier and python supports automation"

# Convert the sentence to lowercase.
lowercase_sentence = sentence.lower()

# Split the sentence into individual words.
words = lowercase_sentence.split()

# Convert words into a set.
unique_words = set(words)

# Count unique words.
total_unique_words = len(unique_words)

print("\nTASK 5: UNIQUE WORD COUNTER")
print("Words:", words)
print("Unique words:", unique_words)
print("Total unique words:", total_unique_words)


# ==========================================================
# EXPECTED OUTPUT
# ==========================================================

# TASK 1:
# Unique numbers: [10, 20, 30, 40, 50]
# Total unique values: 5
# Sorted unique numbers: [10, 20, 30, 40, 50]
#
# TASK 2:
# Final skills: {'Python', 'SQL', 'Statistics', 'Pandas',
#                'NumPy', 'Matplotlib'}
# Python registered: True
#
# TASK 3:
# Final products: {'Laptop', 'Keyboard', 'Monitor'}
#
# TASK 4:
# Verified users: ['Sara', 'Ali', 'Ahmed']
# Unverified users: ['Usman', 'Ayesha']
#
# TASK 5:
# Words: ['python', 'makes', 'data', 'analysis', 'easier',
#         'and', 'python', 'supports', 'automation']
#
# Unique words: {
#     'python', 'makes', 'data', 'analysis', 'easier',
#     'and', 'supports', 'automation'
# }
# Total unique words: 8
#
# IMPORTANT:
# Set display order can differ between Python runs.
# The values and counts are what matter.


# ==========================================================
# END OF TASKS 1–5
# ==========================================================
# CREATE
my_set = {10, 20, 30}
my_set = set([10, 20, 30])


# ADD ONE VALUE
my_set.add(40)


# ADD MULTIPLE VALUES
my_set.update([50, 60, 70])


# REMOVE VALUE
my_set.remove(20)


# SAFE REMOVE
my_set.discard(100)


# CHECK MEMBERSHIP
print(10 in my_set)


# REMOVE DUPLICATES
numbers = [10, 20, 10, 30]
unique_numbers = list(set(numbers))


# SORT SET VALUES
sorted_numbers = sorted(my_set)


# COMBINE SETS
combined = my_set.union({80, 90})


# FIND COMMON VALUES
common = my_set.intersection({10, 30, 80})


# FIND UNIQUE DIFFERENCES
difference = my_set.difference({10, 30})


# COUNT UNIQUE ELEMENTS
print(len(my_set))


# SPLIT SENTENCE INTO WORDS
sentence = "Python makes learning easier"
words = sentence.split()


# COUNT UNIQUE WORDS
unique_words = set(words)
print(len(unique_words))
# ==========================================================
# TASK 6: DATA SCIENCE USER REGISTRATION ANALYZER
#
# Topics:
# Sets + Lists + Loops + Membership + Set Operations
# ==========================================================

# DATA:

registered_users = {
    "Ali", "Sara", "Ahmed", "Usman", "Ali"
}

new_users = [
    "Sara", "Ayesha", "Ali", "Hamza",
    "Ahmed", "Zara", "Usman", "Ayesha"
]


# REQUIREMENTS:
#
# 1. Remove duplicate values from registered_users.
#
# 2. Create two empty lists:
#    verified_users
#    unverified_users
#
# 3. Loop through new_users.
#
# 4. Check whether each user exists in registered_users.
#
# 5. Store registered users in verified_users.
#
# 6. Store unregistered users in unverified_users.
#
# 7. Convert verified_users into a set.
#
# 8. Convert unverified_users into a set.
#
# 9. Find the total number of unique new users.
#
# 10. Print all results.


# EXPECTED RESULTS:
#
# Verified users:
# ['Sara', 'Ali', 'Ahmed', 'Usman']
#
# Unverified users:
# ['Ayesha', 'Hamza', 'Zara', 'Ayesha']
#
# Unique verified users:
# {'Sara', 'Ali', 'Ahmed', 'Usman'}
#
# Unique unverified users:
# {'Ayesha', 'Hamza', 'Zara'}
#
# Total unique new users: 7


# MINI HINTS:
#
# Remove duplicates: set()
# Check membership: in
# Add to list: append()
# Convert to set: set()
# Count unique values: len()
#
# Remember:
# Lists preserve insertion order.
# Sets do not guarantee display order.

# ==========================================================
# Topics: Sets + Lists + Loops + Membership + Set Operations
# ==========================================================

# DATA
registered_users = {
    "Ali", "Sara", "Ahmed", "Usman", "Ali"
}

new_users = [
    "Sara", "Ayesha", "Ali", "Hamza",
    "Ahmed", "Zara", "Usman", "Ayesha"
]

# 1. Remove duplicates from registered_users
registered_users = set(registered_users)

# 2. Create two empty lists
verified_users = []
unverified_users = []

# 3–6. Check each new user
for user in new_users:

    if user in registered_users:
        verified_users.append(user)
    else:
        unverified_users.append(user)

# 7–8. Convert both lists into sets
unique_verified_users = set(verified_users)
unique_unverified_users = set(unverified_users)

# 9. Calculate total unique new users
total_unique_users = len(set(new_users))

# 10. Print all results
print("Registered users:", registered_users)
print("Verified users:", verified_users)
print("Unverified users:", unverified_users)
print("Unique verified users:", unique_verified_users)
print("Unique unverified users:", unique_unverified_users)
print("Total unique new users:", total_unique_users)
