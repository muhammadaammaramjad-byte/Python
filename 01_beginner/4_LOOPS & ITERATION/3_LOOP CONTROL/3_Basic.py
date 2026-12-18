
# ============================================================
# TASK 9: SKIP ZERO AND STOP AT 50
# Topic: for loop + continue + break
# ============================================================

# Set:
# numbers = [10, 0, 20, 0, 30, 40, 50, 60]
#
# Requirements:
# 1. Use a for loop.
# 2. Skip zero using continue.
# 3. Stop when the number reaches 50 using break.
# 4. Do not print 50 or any number after it.
#
# Expected output:
#
# 10
# 20
# 30
# 40


numbers = [10, 0, 20, 0, 30, 40, 50, 60]

for num in numbers:
    if num == 0:
        continue
    elif num == 50:
        break
    else:
        print(num)
# ======================================

# ============================================================
# TASK 10: FIND PASSING MARKS
# Topic: for loop + continue + break + if
# ============================================================

# Set:
# marks = [35, 45, 80, 90, 25, 95, 60]
#
# Requirements:
# 1. Use a for loop.
# 2. Skip marks below 50 using continue.
# 3. Print passing marks.
# 4. Stop when you reach 95 using break.
# 5. Do not print 95 or any mark after it.
#
# Expected output:
#
# 80
# 90


marks = [35, 45, 80, 90, 25, 95, 60]

for mark in marks:
    if mark < 50:
        continue
    elif mark == 95:
        break
    else:
        print(mark)
