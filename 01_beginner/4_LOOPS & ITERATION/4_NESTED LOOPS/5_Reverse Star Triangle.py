
# ============================================================
# TASK 7: REVERSE STAR TRIANGLE
# Topic: Nested loops + decreasing range
# ============================================================

# REQUIREMENTS:
# 1. Use nested loops.
# 2. Print 5 rows.
# 3. First row contains 5 stars.
# 4. Each next row contains one fewer star.

# OUTER LOOP: Controls the number of rows.
for i in range(5, 0, -1):

    # INNER LOOP: Controls the number of stars per row.
    for j in range(i):
        print("*", end=" ")

    # Move to the next line after each row.
    print()
