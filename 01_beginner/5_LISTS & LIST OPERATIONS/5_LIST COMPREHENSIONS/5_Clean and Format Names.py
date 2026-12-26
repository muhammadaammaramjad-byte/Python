# ============================================================
# TASK: CLEAN NAMES USING strip()
# Topic: String Methods + List Comprehension
# ============================================================

names = ["  ali ", "SARA  ", " ahmed", "AYESHA "]

# ------------------------------------------------------------
# METHOD 1: LIST COMPREHENSION (RECOMMENDED)
# ------------------------------------------------------------

cleaned_names = [
    name.strip()
    for name in names
]

print(cleaned_names)

# OUTPUT:
# ['ali', 'SARA', 'ahmed', 'AYESHA']


# ------------------------------------------------------------
# METHOD 2: NORMAL FOR LOOP
# ------------------------------------------------------------

cleaned_names = []

for name in names:

    cleaned_name = name.strip()

    cleaned_names.append(cleaned_name)

print(cleaned_names)

# OUTPUT:
# ['ali', 'SARA', 'ahmed', 'AYESHA']


# ------------------------------------------------------------
# METHOD 3: REMOVE SPACES + STANDARDIZE CAPITALIZATION
# ------------------------------------------------------------

formatted_names = [
    name.strip().title()
    for name in names
]

print(formatted_names)

# OUTPUT:
# ['Ali', 'Sara', 'Ahmed', 'Ayesha']


# ============================================================
# UNDERSTANDING strip()
# ============================================================

# strip() removes whitespace from BOTH ends.

name = "  ali  "

print(name.strip())

# OUTPUT:
# ali


# lstrip() removes whitespace from the LEFT side.

print(name.lstrip())

# OUTPUT:
# ali


# rstrip() removes whitespace from the RIGHT side.

print(name.rstrip())

# OUTPUT:
#   ali


# IMPORTANT:
# strip() does not remove spaces between words.

name = "Ali Ahmed"

print(name.strip())

# OUTPUT:
# Ali Ahmed


# ============================================================
# YOUR MISTAKES: EXPLANATION AND CORRECTION
# ============================================================

# MISTAKE 1:
# name.stip()
#
# PROBLEM:
# Incorrect spelling.
#
# CORRECT:
# name.strip()


# MISTAKE 2:
# [name for name in names strip(name)]
#
# PROBLEM:
# Incorrect list comprehension structure.
#
# CORRECT:
# [name.strip() for name in names]


# MISTAKE 3:
# name.stip("")
#
# PROBLEM:
# The method name is incorrect.
# Also, an empty argument is unnecessary.
#
# CORRECT:
# name.strip()


# MISTAKE 4:
# nu
#
# PROBLEM:
# Your variable was named num, not nu.
#
# CORRECT:
# print(num)


# ============================================================
# MINI HINTS
# ============================================================

# Remove spaces:
# [name.strip() for name in names]

# Capitalize:
# [name.title() for name in names]

# Remove spaces + capitalize:
# [name.strip().title() for name in names]

# Convert to lowercase:
# [name.lower() for name in names]

# Convert to uppercase:
# [name.upper() for name in names]

# Remove left-side spaces:
# [name.lstrip() for name in names]

# Remove right-side spaces:
# [name.rstrip() for name in names]


# ============================================================
# BEST WAY ADVICE
# ============================================================

# String methods can be chained:
#
# name.strip().title()
#
# Python executes them from left to right:
#
# 1. strip() removes surrounding spaces.
# 2. title() capitalizes the words.
#
# Remember:
# A string method is called on a string object.
# name.strip()
#
# A list comprehension processes every item.
# [name.strip() for name in names]

# =============================================================
products = [
    "  laptop ",
    "MOUSE  ",
    " keyboard",
    "MONITOR ",
    " printer  "
]

# REQUIREMENTS:
#
# 1. Remove unnecessary spaces.
# 2. Convert every product name to title case.
# 3. Use one list comprehension.
# 4. Store results in clean_products.
# 5. Print the final list.

# EXPECTED OUTPUT:
#
# ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Printer']

# =============================================================

# 1. ORIGINAL PRODUCT DATA
products = [
    "  laptop ",
    "MOUSE  ",
    " keyboard",
    "MONITOR ",
    " printer  "
]

# 2. CLEAN AND FORMAT PRODUCT NAMES
clean_products = [
    product.strip().title()
    for product in products
]

# 3. DISPLAY FINAL RESULTS
print("Clean product names:", clean_products)
