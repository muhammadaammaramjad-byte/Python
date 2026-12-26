# ============================================================
# TASK 10: BUILD A LIST OF WORD LENGTHS
# Topic: len() + String List Comprehension
# ============================================================


# STEP 1: ORIGINAL DATA

words = ["Python", "SQL", "Pandas", "NumPy", "Statistics"]


# STEP 2: CHECK THE LENGTH OF THE ENTIRE LIST

print("Number of words:", len(words))

# Output:
# Number of words: 5

# IMPORTANT:
# len(words) counts the number of items in the list.
# It does NOT calculate the length of each individual word.


# STEP 3: POLISHED SOLUTION

word_lengths = [len(word) for word in words]

print("Word lengths:", word_lengths)

# Output:
# Word lengths: [6, 3, 6, 5, 10]


# ============================================================
# STEP 4: UNDERSTAND HOW IT WORKS
# ============================================================

# List:
words = ["Python", "SQL", "Pandas", "NumPy", "Statistics"]

# List comprehension:
word_lengths = [len(word) for word in words]

# Execution:
#
# len("Python")     -> 6
# len("SQL")        -> 3
# len("Pandas")     -> 6
# len("NumPy")      -> 5
# len("Statistics") -> 10
#
# Final result:
# [6, 3, 6, 5, 10]


# STEP 5: NORMAL FOR LOOP EQUIVALENT

word_lengths = []

for word in words:
    length = len(word)
    word_lengths.append(length)

print("Using normal loop:", word_lengths)

# Output:
# Using normal loop: [6, 3, 6, 5, 10]


# ============================================================
# STEP 6: UNDERSTAND THE SYNTAX
# ============================================================

# General structure:
#
# [expression for item in iterable]
#
# In this task:
#
# expression = len(word)
# item       = word
# iterable   = words
#
# Python performs these steps:
#
# 1. Get one word from words.
# 2. Calculate its length using len().
# 3. Store that length in the new list.
# 4. Repeat for every word.


# ============================================================
# STEP 7: YOUR MISTAKE — EXPLAINED AND CORRECTED
# ============================================================

# MISTAKE 1: Counting the list instead of each word.

# Your code:
# len(words)

# Output:
# 5

# Explanation:
# words contains five items.
# len(words) counts those five items.

# Correct:
# Calculate each word's length:
word_lengths = [len(word) for word in words]

# Output:
# [6, 3, 6, 5, 10]


# MISTAKE 2: Filtering words instead of calculating lengths.

# Your code:
# num = [wor for wor in words if len(wor) > 0]

# Output:
# ['Python', 'SQL', 'Pandas', 'NumPy', 'Statistics']

# Explanation:
# wor       -> returns the original word.
# len(wor)  -> calculates its length.
# > 0       -> checks whether the word is non-empty.

# Your code keeps words whose length is greater than zero.
# It does not put their lengths into the result.

# Correct:
word_lengths = [len(wor) for wor in words]

# Output:
# [6, 3, 6, 5, 10]


# ============================================================
# STEP 8: MINI PYTHON HINTS
# ============================================================

# 1. len() counts the items in a list.

numbers = [10, 20, 30]
print(len(numbers))

# Output: 3


# 2. len() counts characters in a string.

name = "Ahmed"
print(len(name))

# Output: 5


# 3. List comprehension can transform every item.

numbers = [1, 2, 3]
squares = [x ** 2 for x in numbers]

print(squares)

# Output: [1, 4, 9]


# 4. Use len() inside list comprehension.

words = ["Cat", "Python", "Data"]
lengths = [len(word) for word in words]

print(lengths)

# Output: [3, 6, 4]


# 5. Filtering and transforming are different.

# Filtering: keep only words longer than 4 characters.
long_words = [word for word in words if len(word) > 4]

# Output: ['Python']

# Transforming: calculate the length of every word.
word_lengths = [len(word) for word in words]

# Output: [3, 6, 4]


# ============================================================
# STEP 9: BEST WAY ADVICE
# ============================================================

# Ask yourself:
#
# Do I want the original words?
#     [word for word in words]
#
# Do I want the length of every word?
#     [len(word) for word in words]
#
# Do I want only long words?
#     [word for word in words if len(word) > 4]
#
# Do I want the lengths of only long words?
#     [len(word) for word in words if len(word) > 4]
#
# PROFESSIONAL TIP:
# The expression before "for" determines what gets stored.
#
# word       -> stores the original word.
# len(word)  -> stores the word's length.
#
# The optional "if" filters which items are included.


# ============================================================
# STEP 10: ONE PROFESSIONAL TESTING TASK
# ============================================================

# TASK 11: PRODUCT NAME LENGTH ANALYZER
#
# Topic: len() + List Comprehension + Filtering
#
# Set:

products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer"]

# Requirements:
#
# 1. Use list comprehension to calculate the length
#    of every product name.
# 2. Store the results in product_lengths.
# 3. Use another list comprehension to select product
#    names with more than 6 characters.
# 4. Store those names in long_products.
# 5. Print both lists.
#
# Expected output:
#
# Product lengths: [6, 5, 8, 7, 7]
# Long products: ['Keyboard', 'Monitor', 'Printer']
#
# RULE:
# Use list comprehension.
# Do not use a normal for loop.
#
# YOUR TURN:
# Write the two list comprehensions yourself.

# ============================================================

# 1. Original product data
products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer"]

# 2. Calculate the length of every product name
product_lengths = [len(product) for product in products]

# 3. Select product names with more than 6 characters
long_products = [product for product in products if len(product) > 6]

# 4. Display results
print("Product lengths:", product_lengths)
print("Long products:", long_products)
