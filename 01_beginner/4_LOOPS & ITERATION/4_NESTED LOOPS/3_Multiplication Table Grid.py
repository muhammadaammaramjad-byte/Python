for i in range(1, 6):
    for j in range(1, 6):
        print(i * j, end=" ")
    print()

# OUTPUT:
# 1 2 3 4 5
# 2 4 6 8 10
# 3 6 9 12 15
# 4 8 12 16 20
# 5 10 15 20 25

# EXPLANATION:
# i = row number.
# j = column number.
# i * j = multiplication result.
#
# First row:
# 1*1, 1*2, 1*3, 1*4, 1*5
#
# Second row:
# 2*1, 2*2, 2*3, 2*4, 2*5
#
# Total calculations = 5 * 5 = 25.
