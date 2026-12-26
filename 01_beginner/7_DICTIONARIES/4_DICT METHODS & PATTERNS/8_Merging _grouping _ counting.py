# ============================================================
# TASK: REGIONAL SALES ANALYZER
# Topic: Dictionary Merging + Grouping + Aggregation
# ============================================================

# ------------------------------------------------------------
# 1. SOURCE DATA
# ------------------------------------------------------------

online_sales = {
    "Ali": {"region": "South", "sales": 12000},
    "Sara": {"region": "North", "sales": 18000}
}

store_sales = {
    "Ahmed": {"region": "South", "sales": 15000},
    "Usman": {"region": "North", "sales": 20000},
    "Ayesha": {"region": "South", "sales": 10000}
}


# ------------------------------------------------------------
# 2. MERGE BOTH DICTIONARIES
# ------------------------------------------------------------

# The | operator creates a NEW dictionary.
# If both dictionaries have the same key, the right side wins.

all_sales = online_sales | store_sales

print("COMPLETE SALES DATA")
print(all_sales)


# ------------------------------------------------------------
# 3. CREATE EMPTY DICTIONARIES
# ------------------------------------------------------------

# Store employee names grouped by region.
regional_employees = {}

# Store total sales for each region.
regional_totals = {}


# ------------------------------------------------------------
# 4. GROUP EMPLOYEES AND CALCULATE SALES
# ------------------------------------------------------------

# .items() gives us two values:
# employee_name = dictionary key
# employee_data = dictionary value

for employee_name, employee_data in all_sales.items():

    # Extract the region from the nested dictionary.
    region = employee_data["region"]

    # Extract the employee's sales amount.
    sales_amount = employee_data["sales"]

    # Group employee names by region.
    # If the region does not exist, create an empty list.
    regional_employees.setdefault(region, []).append(employee_name)

    # Add sales to the region's running total.
    # If the region does not exist, start from 0.
    regional_totals[region] = regional_totals.get(region, 0) + sales_amount


# ------------------------------------------------------------
# 5. DISPLAY REGIONAL EMPLOYEE GROUPS
# ------------------------------------------------------------

print("\nREGIONAL EMPLOYEE GROUPS")

for region, employees in regional_employees.items():
    print(f"{region}: {employees}")


# ------------------------------------------------------------
# 6. DISPLAY REGIONAL SALES TOTALS
# ------------------------------------------------------------

print("\nREGIONAL SALES TOTALS")

for region, total in regional_totals.items():
    print(f"{region}: {total:,}")


# ------------------------------------------------------------
# 7. ADDITIONAL ANALYSIS
# ------------------------------------------------------------

# Calculate total sales across all regions.
grand_total = sum(regional_totals.values())

print("\nOVERALL SALES")
print(f"Total Sales: {grand_total:,}")


# ============================================================
# EXPECTED OUTPUT
# ============================================================

"""
COMPLETE SALES DATA
{
    'Ali': {'region': 'South', 'sales': 12000},
    'Sara': {'region': 'North', 'sales': 18000},
    'Ahmed': {'region': 'South', 'sales': 15000},
    'Usman': {'region': 'North', 'sales': 20000},
    'Ayesha': {'region': 'South', 'sales': 10000}
}

REGIONAL EMPLOYEE GROUPS
South: ['Ali', 'Ahmed', 'Ayesha']
North: ['Sara', 'Usman']

REGIONAL SALES TOTALS
South: 37,000
North: 38,000

OVERALL SALES
Total Sales: 75,000
"""


# ============================================================
# HOW PYTHON WORKS INTERNALLY
# ============================================================

# POINT 1: MERGING DICTIONARIES
#
# all_sales = online_sales | store_sales
#
# | combines two dictionaries into a new dictionary.
# It does not modify the original dictionaries.
#
# ------------------------------------------------------------
# POINT 2: ITERATING THROUGH .items()
#
# for employee_name, employee_data in all_sales.items():
#
# Each iteration gives a key-value pair.
#
# Example:
# employee_name = "Ali"
# employee_data = {"region": "South", "sales": 12000}
#
# You can unpack the pair directly into two variables.
#
# IMPORTANT:
# for employee_name, employee_data in all_sales:
# is incorrect because iterating directly over a dictionary
# gives keys, not key-value pairs.
#
# ------------------------------------------------------------
# POINT 3: ACCESSING NESTED DICTIONARIES
#
# employee_data["region"]
# employee_data["sales"]
#
# First, access the employee's dictionary.
# Then, access the required value using its key.
#
# Example:
#
# employee_data = {"region": "South", "sales": 12000}
#
# region = employee_data["region"]
# sales_amount = employee_data["sales"]
#
# ------------------------------------------------------------
# POINT 4: GROUPING WITH SETDEFAULT()
#
# regional_employees.setdefault(region, []).append(employee_name)
#
# Suppose region = "South".
#
# Step 1:
# Check whether "South" exists in regional_employees.
#
# Step 2:
# If missing, insert:
# "South": []
#
# Step 3:
# Return the list associated with "South".
#
# Step 4:
# .append(employee_name) adds the employee to that list.
#
# Repeated employees in the same region share the same list.
#
# ------------------------------------------------------------
# POINT 5: COUNTING / ACCUMULATING WITH GET()
#
# regional_totals[region] = regional_totals.get(region, 0) + sales_amount
#
# Example:
#
# First South employee:
# regional_totals.get("South", 0) + 12000
# 0 + 12000 = 12000
#
# Second South employee:
# regional_totals.get("South", 0) + 15000
# 12000 + 15000 = 27000
#
# Third South employee:
# regional_totals.get("South", 0) + 10000
# 27000 + 10000 = 37000
#
# This is called an accumulator pattern.
#
# ------------------------------------------------------------
# POINT 6: SUMMING DICTIONARY VALUES
#
# sum(regional_totals.values())
#
# .values() gives the sales totals.
# sum() adds those numbers together.
#
# 37000 + 38000 = 75000


# ============================================================
# YOUR MISTAKES: REASONS + CORRECTED CODE
# ============================================================

# MISTAKE 1: ITERATING OVER A DICTIONARY DIRECTLY
#
# Incorrect:
#
# for key, value in shop:
#     ...
#
# WHY IT FAILED:
# Iterating directly over a dictionary gives only its keys.
# Python tried to unpack "Ali" into two variables.
# A string contains multiple characters, so unpacking failed.
#
# Correct:
#
# for key, value in shop.items():
#     print(key, value)


# ------------------------------------------------------------
# MISTAKE 2: USING A DICTIONARY AS A DICTIONARY KEY
#
# Incorrect:
#
# box.setdefault(value, []).append(key)
#
# WHY IT FAILED:
# value was the complete nested dictionary:
#
# {"region": "South", "sales": 12000}
#
# Dictionaries are mutable and unhashable.
# They cannot be used as dictionary keys.
#
# CORRECT:
#
# region = value["region"]
# box.setdefault(region, []).append(key)
#
# Use the string "South", not the complete dictionary.


# ------------------------------------------------------------
# MISTAKE 3: SPELLING ERROR
#
# Incorrect:
#
# box.setdeafult(...)
#
# WHY IT FAILED:
# The actual method name is setdefault().
#
# Correct:
#
# box.setdefault(...)


# ------------------------------------------------------------
# MISTAKE 4: USING SQUARE BRACKETS ON A METHOD
#
# Incorrect:
#
# box.setdefault[value].append(key)
#
# WHY IT FAILED:
# setdefault is a method, not a list or dictionary.
# Square brackets attempt to index the method itself.
#
# Correct:
#
# box.setdefault(value, []).append(key)
#
# But remember: value must be a hashable key.
# In this exercise, extract value["region"] first.


# ------------------------------------------------------------
# MISTAKE 5: YOUR FINAL LOOP
#
# Your code:
#
# for go in shop:
#     box2[go] = box2.get(go, 0) + 1
#
# WHY IT DID NOT COUNT REGIONS:
# shop gives employee names:
# Ali, Sara, Ahmed, Usman, Ayesha.
#
# Therefore, you counted employees by name.
# Each employee appeared only once, so each count became 1.
#
# Correct regional counting:
#
# for employee_name, employee_data in shop.items():
#     region = employee_data["region"]
#     box2[region] = box2.get(region, 0) + 1
#
# Expected:
# {"South": 3, "North": 2}


# ============================================================
# MINI PYTHON HINTS
# ============================================================

# 1. Dictionary key-value pairs:
#    for key, value in my_dict.items():
#
# 2. Access a nested dictionary:
#    value["region"]
#
# 3. Group multiple values:
#    groups.setdefault(key, []).append(value)
#
# 4. Add numerical values:
#    totals[key] = totals.get(key, 0) + amount
#
# 5. Get all dictionary values:
#    my_dict.values()
#
# 6. Calculate their sum:
#    sum(my_dict.values())
#
# 7. Format numbers with commas:
#    print(f"{total:,}")
#
# 8. Keep your variable names meaningful:
#    regional_employees is clearer than box.
#
# 9. Separate grouping from aggregation mentally:
#    Grouping = collect names into lists.
#    Aggregation = calculate numerical totals.
#
# 10. Always inspect one loop iteration:
#     print(employee_name, employee_data)
#     This helps you understand what each variable contains.


# ============================================================
# BEST WAY ADVICE
# ============================================================

# Use this repeatable approach for nested dictionary problems:
#
# STEP 1: Merge or prepare your source data.
# STEP 2: Inspect the dictionary structure.
# STEP 3: Identify the grouping key.
# STEP 4: Extract the required nested values.
# STEP 5: Use setdefault() to group records.
# STEP 6: Use get() to accumulate numerical values.
# STEP 7: Print and verify the results.
#
# Most important distinction:
#
# setdefault() + append() = GROUPING
# get() + addition        = AGGREGATION
#
# Both patterns are extremely useful in data analysis.


# ============================================================
# ONE PROFESSIONAL TESTING TASK
# ============================================================

# TASK: EMPLOYEE PERFORMANCE ANALYZER
#
# Given:
#
# online_employees = {
#     "Hassan": {"department": "IT", "salary": 50000},
#     "Mina": {"department": "HR", "salary": 45000}
# }
#
# office_employees = {
#     "Zain": {"department": "IT", "salary": 60000},
#     "Noor": {"department": "Finance", "salary": 55000},
#     "Areeba": {"department": "HR", "salary": 48000}
# }
#
# REQUIREMENTS:
#
# 1. Merge both dictionaries using |.
# 2. Store the merged result in all_employees.
# 3. Group employee names by department using setdefault().
# 4. Calculate total salary for each department using get().
# 5. Count employees in each department.
# 6. Calculate the total salary across all departments.
# 7. Print all three department summaries.
#
# RULE:
# Use loops and dictionaries.
# Do not manually write the final department totals.
#
# Think about:
# Which nested value is your grouping key?
# Which pattern collects names?
# Which pattern adds salaries?
# Which pattern counts employees?