# ==========================================
# TASK 9: COMBINE AND REPEAT TUPLES
# Topic: Concatenation (+) and Repetition (*)
# ==========================================

# Step 1: Create two tuples
first = (10, 20, 30)
second = (40, 50, 60)

# Step 2: Combine both tuples using +
combined = first + second

# Step 3: Repeat the first tuple two times using *
repeated = first * 2

# Step 4: Display both results
print("Combined tuple:", combined)
print("Repeated tuple:", repeated)


# ==========================================
# EXPECTED OUTPUT
# ==========================================

# Combined tuple: (10, 20, 30, 40, 50, 60)
# Repeated tuple: (10, 20, 30, 10, 20, 30)


# ==========================================
# HOW PYTHON WORKS INTERNALLY
# ==========================================

# CONCATENATION (+)
#
# first  = (10, 20, 30)
# second = (40, 50, 60)
#
# first + second
#
# Python creates a NEW tuple by placing
# the elements of second after first.
#
# Result:
# (10, 20, 30, 40, 50, 60)


# REPETITION (*)
#
# first * 2
#
# Python creates a NEW tuple by repeating
# the elements of first two times.
#
# Result:
# (10, 20, 30, 10, 20, 30)


# ==========================================
# 2. YOUR MISTAKES
# ==========================================

# No logical or syntax mistakes!
#
# Your original code:
#
# first = (10, 20, 30)
# sec = (40, 50, 60)
# combine = first + sec
# ins = first * 2
#
# Both operations are correct.
#
# Professional naming improvements:
#
# sec     -> second
# combine -> combined
# ins     -> repeated
#
# Why?
# Descriptive variable names make code
# easier to understand and maintain.


# ==========================================
# 3. MINI HINTS
# ==========================================

# Hint 1:
# + combines two tuples.
# Example: (1, 2) + (3, 4)
# Result:  (1, 2, 3, 4)

# Hint 2:
# * repeats tuple elements.
# Example: (1, 2) * 3
# Result:  (1, 2, 1, 2, 1, 2)

# Hint 3:
# Both operations create a NEW tuple.
# They do not modify the original tuples.

# Hint 4:
# You can check the result's type:
print(type(combined))  # <class 'tuple'>
print(type(repeated))  # <class 'tuple'>


# ==========================================
# 4. BEST WAY ADVICE
# ==========================================

# Remember these two operators:
#
# +  = Join tuple elements.
# *  = Repeat tuple elements.
#
# Important:
# Tuple concatenation requires another tuple.
#
# Example:
# (10, 20) + (30,)  # Valid
#
# (10, 20) + 30     # TypeError
#
# The comma creates a single-element tuple.


# ==========================================
# 5. PROFESSIONAL TESTING TASK
# ==========================================

# TASK: DATASET COMBINATION ANALYZER
#
# Set:
#
# dataset_a = ("Ali", "Sara", "Ahmed")
# dataset_b = ("Usman", "Ayesha", "Hassan")
#
# Requirements:
#
# 1. Combine both tuples using +.
# 2. Repeat dataset_a three times using *.
# 3. Store the results in separate variables.
# 4. Print both results.
# 5. Print the length of the combined tuple.
# 6. Check whether "Ayesha" exists in the combined tuple.
#
# Expected output:
#
# Combined:
# ('Ali', 'Sara', 'Ahmed', 'Usman', 'Ayesha', 'Hassan')
#
# Repeated:
# ('Ali', 'Sara', 'Ahmed',
#  'Ali', 'Sara', 'Ahmed',
#  'Ali', 'Sara', 'Ahmed')
#
# Length: 6
# Ayesha exists: True
#
# Try solving this task independently.