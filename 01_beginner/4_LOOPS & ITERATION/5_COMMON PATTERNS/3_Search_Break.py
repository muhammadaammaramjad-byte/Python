
# ============================================================
# TASK 3: SEARCH FOR A PRODUCT
# Topic: for loop + if condition + break + for-else
# ============================================================

# 1. DATA
products = ["Laptop", "Mouse", "Keyboard", "Monitor"]
target = "Keyboard"

# 2. SEARCH FOR THE TARGET PRODUCT
for product in products:

    # Check whether the current product matches the target.
    if product == target:

        # Product found.
        print("Product found!")

        # Stop searching immediately.
        break

# 3. RUN ELSE IF THE LOOP FINISHES WITHOUT BREAK
else:
    print("Product not found!")


# ============================================================
# EXPECTED OUTPUT
# ============================================================
#
# Product found!
#
#
# ============================================================
# HOW THE CODE WORKS
# ============================================================
#
# 1. for product in products:
#    Selects one product at a time.
#
# 2. if product == target:
#    Checks whether the current product matches "Keyboard".
#
# 3. print("Product found!")
#    Displays a success message when a match is found.
#
# 4. break
#    Immediately stops the loop when a match is found.
#
# 5. for-else:
#    Executes only if the loop finishes normally
#    without encountering break.
#
#
# ============================================================
# STEP-BY-STEP EXECUTION
# ============================================================
#
# Laptop    -> Not a match
# Mouse     -> Not a match
# Keyboard  -> Match found!
#             break stops the loop.
#
# Monitor is never checked because the loop has stopped.
#
#
# ============================================================
# MISTAKES IN THE ORIGINAL CODE
# ============================================================
#
# MISTAKE 1: ELSE INDENTATION
#
# Incorrect:
#
# for product in products:
#     if product == target:
#         print("Product found!")
#         break
#     else:
#         print("Product not found!")
#
# Here, else belongs to if.
# It runs whenever the current product does not match.
#
# Correct:
#
# for product in products:
#     if product == target:
#         print("Product found!")
#         break
# else:
#     print("Product not found!")
#
# Here, else belongs to the for loop.
#
#
# MISTAKE 2: UNDERSTANDING BREAK
#
# break immediately terminates the loop.
# Once the target is found, no more products are checked.
#
#
# ============================================================
# TEST YOUR UNDERSTANDING
# ============================================================
#
# Change:
# target = "Keyboard"
#
# To:
# target = "Tablet"
#
# Expected output:
# Product not found!
#
# WHY?
# Because the loop checks every product and finishes
# without executing break.
#
#
# ============================================================
# BEST PRACTICE
# ============================================================
#
# for-else pattern:
#
# for item in items:
#     if condition:
#         print("Found!")
#         break
# else:
#     print("Not found!")
#
# REMEMBER:
# if-else   -> Makes decisions.
# for-else  -> Detects whether a loop finished without break.
# break     -> Stops the loop immediately.
# continue  -> Skips the current iteration.
#
# ============================================================
