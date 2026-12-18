
# ============================================================
# TASK 11: NUMBER SEARCH REPORT
# Topic: for loop + break + else
# ============================================================

# Set:
# numbers = [12, 25, 38, 45, 60, 72]
# search_number = 45
#
# Requirements:
# 1. Search for the target using a for loop.
# 2. Print "Searching: [number]" for each checked number.
# 3. If the number is found, print "Number found!".
# 4. Stop searching using break.
# 5. If the number is not found, print
#    "Number not found!" using for-else.
#
# Expected output:
#
# Searching: 12
# Searching: 25
# Searching: 38
# Searching: 45
# Number found!


numbers = [12, 25, 38, 45, 60, 72]
search_number = 45

for num in numbers:
    print(f"Searching: {num}")

    if num == search_number:
        print("Number found!")
        break
else:
    print("Number not found!")
