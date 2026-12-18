
# ============================================================
# TASK 11: BUILD A 5 x 5 NUMBER GRID
# Topic: Nested loops + formatting
# ============================================================

# REQUIREMENTS:
# 1. Use nested loops.
# 2. Print numbers from 1 to 5 in each row.
# 3. Repeat the pattern for 5 rows.
# 4. Keep the output in a grid format.

# OUTER LOOP: Controls the 5 rows.
for i in range(1, 6):

    # INNER LOOP: Controls the 5 numbers in each row.
    for j in range(1, 6):

        # Print numbers on the same line with spaces.
        print(j, end=" ")

    # Move to the next row.
    print()
