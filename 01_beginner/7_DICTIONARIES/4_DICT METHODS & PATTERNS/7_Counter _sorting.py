# ============================================================
# TASK: TEAM SKILL FREQUENCY ANALYZER
# Topic: Dictionary Counting + Sorting + Lambda
# ============================================================

# STEP 1: Store the team skills.
team_skills = [
    "Python", "SQL", "Python", "Pandas",
    "SQL", "Python", "NumPy", "Pandas",
    "Python", "NumPy", "SQL"
]

# STEP 2: Create an empty dictionary.
skill_frequency = {}

# STEP 3: Count every skill.
for skill in team_skills:
    skill_frequency[skill] = skill_frequency.get(skill, 0) + 1

# STEP 4: Print the frequency dictionary.
print("Skill Frequency:")
print(skill_frequency)

# STEP 5: Sort skill-frequency pairs by count.
# item[0] = skill name
# item[1] = frequency
#
# reverse=True means highest frequency comes first.

sorted_skills = sorted(
    skill_frequency.items(),
    key=lambda item: item[1],
    reverse=True
)

# STEP 6: Display sorted skills.
print("\nSkills Sorted by Frequency:")

for skill, count in sorted_skills:
    print(f"{skill}: {count}")

# STEP 7: Find the highest-frequency skill.
most_frequent_skill = max(
    skill_frequency,
    key=skill_frequency.get
)

highest_count = skill_frequency[most_frequent_skill]

print("\nMost Frequent Skill:", most_frequent_skill)
print("Highest Frequency:", highest_count)

# STEP 8: Find the lowest-frequency skill.
least_frequent_skill = min(
    skill_frequency,
    key=skill_frequency.get
)

lowest_count = skill_frequency[least_frequent_skill]

print("Least Frequent Skill:", least_frequent_skill)
print("Lowest Frequency:", lowest_count)

# STEP 9: Calculate total skill entries.
total_entries = sum(skill_frequency.values())

print("Total Skill Entries:", total_entries)


# ============================================================
# EXPECTED OUTPUT
# ============================================================

# Skill Frequency:
# {'Python': 4, 'SQL': 3, 'Pandas': 2, 'NumPy': 2}
#
# Skills Sorted by Frequency:
# Python: 4
# SQL: 3
# Pandas: 2
# NumPy: 2
#
# Most Frequent Skill: Python
# Highest Frequency: 4
# Least Frequent Skill: Pandas
# Lowest Frequency: 2
# Total Skill Entries: 11
#
# NOTE:
# Pandas and NumPy both have frequency 2.
# Python's sorting is stable, so their original dictionary
# insertion order is preserved when their counts are equal.


# ============================================================
# HOW PYTHON WORKS INTERNALLY: STEP BY STEP
# ============================================================

# PART 1: FREQUENCY COUNTING
#
# The counter pattern:
#
# skill_frequency[skill] = skill_frequency.get(skill, 0) + 1
#
# First iteration:
#
# skill = "Python"
# skill_frequency.get("Python", 0) -> 0
# 0 + 1 -> 1
#
# Dictionary:
# {'Python': 1}
#
# Second iteration:
#
# skill = "SQL"
# skill_frequency.get("SQL", 0) -> 0
# 0 + 1 -> 1
#
# Dictionary:
# {'Python': 1, 'SQL': 1}
#
# Third iteration:
#
# skill = "Python"
# skill_frequency.get("Python", 0) -> 1
# 1 + 1 -> 2
#
# Dictionary:
# {'Python': 2, 'SQL': 1}
#
# Fourth iteration:
#
# skill = "Pandas"
# skill_frequency.get("Pandas", 0) -> 0
# 0 + 1 -> 1
#
# The loop continues until all 11 items are processed.
#
# FINAL DICTIONARY:
#
# {
#     'Python': 4,
#     'SQL': 3,
#     'Pandas': 2,
#     'NumPy': 2
# }


# ------------------------------------------------------------
# PART 2: UNDERSTAND items()
# ------------------------------------------------------------

# skill_frequency.items()
#
# Produces key-value pairs:
#
# ('Python', 4)
# ('SQL', 3)
# ('Pandas', 2)
# ('NumPy', 2)
#
# Each pair is a tuple.
#
# For example:
#
# item = ('Python', 4)
#
# item[0] -> 'Python'
# item[1] -> 4
#
# This is why item[1] is used to sort by frequency.


# ------------------------------------------------------------
# PART 3: UNDERSTAND lambda
# ------------------------------------------------------------

# A lambda creates a small anonymous function.
#
# Example:
#
# lambda item: item[1]
#
# Means:
# Receive one item.
# Return its second element.
#
# If item = ('Python', 4):
#
# item[0] -> 'Python'
# item[1] -> 4
#
# Therefore:
#
# lambda item: item[1]
#
# Returns 4 for that pair.
#
# In sorted():
#
# key=lambda item: item[1]
#
# Python uses the returned number as the sorting key.


# ------------------------------------------------------------
# PART 4: UNDERSTAND sorted()
# ------------------------------------------------------------

# Example:
#
# pairs = [
#     ('Python', 4),
#     ('SQL', 3),
#     ('Pandas', 2),
#     ('NumPy', 2)
# ]
#
# sorted(pairs, key=lambda item: item[1])
#
# Result:
#
# [
#     ('Pandas', 2),
#     ('NumPy', 2),
#     ('SQL', 3),
#     ('Python', 4)
# ]
#
# Default order is ascending: smallest to largest.
#
# To reverse the order:
#
# sorted(
#     pairs,
#     key=lambda item: item[1],
#     reverse=True
# )
#
# Result:
#
# [
#     ('Python', 4),
#     ('SQL', 3),
#     ('Pandas', 2),
#     ('NumPy', 2)
# ]


# ------------------------------------------------------------
# PART 5: UNDERSTAND max() AND min()
# ------------------------------------------------------------

# max(skill_frequency)
#
# Returns the largest dictionary key alphabetically.
# It does NOT find the skill with the largest frequency.
#
# CORRECT:
#
# max(skill_frequency, key=skill_frequency.get)
#
# Python checks:
#
# Python -> 4
# SQL    -> 3
# Pandas -> 2
# NumPy  -> 2
#
# The largest value is 4.
# Result: 'Python'
#
# Similarly:
#
# min(skill_frequency, key=skill_frequency.get)
#
# Finds a key with the smallest frequency.
#
# When multiple keys tie, max() and min() return
# the first matching key in dictionary iteration order.


# ============================================================
# YOUR MISTAKES: REASONS AND CORRECTED VERSIONS
# ============================================================

# MISTAKE 1: ACCESSING A MISSING KEY BEFORE USING get()
#
# Your code:
#
# skill[team] = skill[team].get(team, 0) + 1
#
# ERROR:
# KeyError: 'Python'
#
# REASON:
#
# skill[team]
#
# First attempts to access the key "Python".
# But the dictionary is empty.
#
# Python raises KeyError before it can call .get().
#
# CORRECT:
#
# skill[team] = skill.get(team, 0) + 1
#
# WHY?
#
# skill.get(team, 0)
#
# Safely returns 0 when the key is missing.
# No KeyError occurs.


# MISTAKE 2: USING sorted() ON A STRING KEY
#
# Your code:
#
# for key, value in skill.items():
#     print(sorted(key))
#
# REASON:
#
# key is a string, such as "Python".
# sorted("Python") sorts its individual characters.
#
# OUTPUT:
# ['P', 'h', 'n', 'o', 't', 'y']
#
# If you want alphabetical skill names:
#
# sorted(skill_frequency)
#
# OUTPUT:
# ['NumPy', 'Pandas', 'Python', 'SQL']


# MISTAKE 3: USING sorted() ON AN INTEGER
#
# Your code:
#
# print(sorted(value))
#
# REASON:
#
# value is an integer, such as 4.
# sorted() expects an iterable.
# An integer is not iterable.
#
# CORRECT:
#
# sorted(skill_frequency.values())
#
# OUTPUT:
# [2, 2, 3, 4]
#
# This sorts all frequency values.


# MISTAKE 4: INVALID LAMBDA SYNTAX
#
# Your code:
#
# print(key = lambda)
#
# ERROR:
# SyntaxError
#
# REASON:
#
# lambda requires:
# 1. An optional parameter list.
# 2. A colon.
# 3. An expression to return.
#
# CORRECT EXAMPLE:
#
# lambda item: item[1]
#
# Example in sorted():
#
# sorted(
#     skill_frequency.items(),
#     key=lambda item: item[1],
#     reverse=True
# )
#
# NOTE:
# lambda is not something you print here.
# It is a function supplied to sorted().


# MISTAKE 5: WRONG MAXIMUM-FREQUENCY LOGIC
#
# Your attempted logic:
#
# ma = 0
#
# if value > ma:
#     value = ma
#     ma = key
#
# REASON:
#
# You assigned value = ma, which overwrites your
# current frequency variable.
#
# Also, ma changes from a number into a string key.
# This mixes two different data types and purposes.
#
# CORRECT MANUAL APPROACH:
#
# highest_count = 0
# most_frequent_skill = None
#
# for skill, count in skill_frequency.items():
#     if count > highest_count:
#         highest_count = count
#         most_frequent_skill = skill
#
# print(most_frequent_skill, highest_count)
#
# OUTPUT:
# Python 4
#
# SHORTER APPROACH:
#
# most_frequent_skill = max(
#     skill_frequency,
#     key=skill_frequency.get
# )


# MISTAKE 6: MIXING SORTING AND COUNTING
#
# Counting:
#
# skill_frequency[skill] = skill_frequency.get(skill, 0) + 1
#
# Sorting:
#
# sorted(
#     skill_frequency.items(),
#     key=lambda item: item[1],
#     reverse=True
# )
#
# These are separate operations.
#
# First count the items.
# Then sort the completed frequency dictionary.


# ============================================================
# MINI HINTS: HOW TO WORK WITH PYTHON
# ============================================================

# HINT 1: DICTIONARY INSPECTION
#
# skill_frequency.keys()    # Skill names
# skill_frequency.values()  # Frequencies
# skill_frequency.items()   # Skill-frequency pairs
#
# HINT 2: CONVERT TO LIST
#
# list(skill_frequency.items())
#
# Creates a list of key-value tuples.
#
# HINT 3: SORT KEYS
#
# sorted(skill_frequency)
#
# Sorts skill names alphabetically.
#
# HINT 4: SORT VALUES
#
# sorted(skill_frequency.values())
#
# Sorts frequencies numerically.
#
# HINT 5: SORT PAIRS BY FREQUENCY
#
# sorted(
#     skill_frequency.items(),
#     key=lambda item: item[1]
# )
#
# HINT 6: HIGHEST FIRST
#
# Add:
# reverse=True
#
# HINT 7: FIND THE HIGHEST-FREQUENCY KEY
#
# max(skill_frequency, key=skill_frequency.get)
#
# HINT 8: TOTAL FREQUENCY
#
# sum(skill_frequency.values())
#
# Returns 11.
#
# HINT 9: COUNT UNIQUE SKILLS
#
# len(skill_frequency)
#
# Returns 4.
#
# HINT 10: GET A SPECIFIC FREQUENCY
#
# skill_frequency.get("Python", 0)
#
# Returns 4.


# ============================================================
# BEST WAY ADVICE
# ============================================================

# Use this order when analyzing frequency data:
#
# 1. COLLECT:
#    Store the original list.
#
# 2. COUNT:
#    Use get() to build the frequency dictionary.
#
# 3. INSPECT:
#    Use .items() to examine key-value pairs.
#
# 4. SORT:
#    Use sorted() with lambda to sort by frequency.
#
# 5. ANALYZE:
#    Use max() and min() to identify highest and lowest.
#
# 6. VERIFY:
#    Use sum() to confirm that all frequencies add up
#    to the original number of entries.
#
# PROFESSIONAL PATTERN:
#
# frequencies = {}
#
# for item in data:
#     frequencies[item] = frequencies.get(item, 0) + 1
#
# ranked = sorted(
#     frequencies.items(),
#     key=lambda pair: pair[1],
#     reverse=True
# )
#
# This pattern is useful in:
# - Skill analysis
# - Survey responses
# - Sales reports
# - Product popularity
# - Website traffic analysis
# - Data science exploratory analysis


# ============================================================
# ONE PROFESSIONAL TESTING TASK
# TASK: COURSE ENROLLMENT RANKING ANALYZER
# Topic: Frequency Counting + Sorting + Lambda
# ============================================================

course_enrollments = [
    "Python", "SQL", "Statistics",
    "Python", "Machine Learning",
    "SQL", "Python", "Statistics",
    "Data Visualization", "SQL",
    "Python", "Machine Learning",
    "SQL", "Pandas", "Python"
]

# REQUIREMENTS:
#
# 1. Create an empty dictionary called course_frequency.
#
# 2. Count every course using get().
#
# 3. Print the complete frequency dictionary.
#
# 4. Sort course-frequency pairs from highest to lowest.
#
# 5. Use sorted(), .items(), lambda, and reverse=True.
#
# 6. Print each course and its frequency in ranked order.
#
# 7. Find the most popular course using max().
#
# 8. Find the least popular course using min().
#
# 9. Print the total number of course enrollments using sum().
#
# 10. Print the number of unique courses using len().
#
# RULES:
# - Use a for loop for counting.
# - Use dictionary.get().
# - Use sorted() and lambda for ranking.
# - Do not use collections.Counter.
# - Do not use list.count().
#
# GOAL:
# Build a complete frequency-ranking workflow
# similar to a basic data analysis report.
#
# ============================================================