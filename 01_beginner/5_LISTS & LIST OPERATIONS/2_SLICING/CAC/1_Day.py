# ============================================================
# 1. CREATE A LIST
# ============================================================

games = [
    "Super Mario",
    "The Legend of Zelda",
    "Pokemon",
    "Sonic the Hedgehog",
    "Final Fantasy",
    "Street Fighter"
]

# Remove a specific item
games.remove("Sonic the Hedgehog")

print(games)

# OUTPUT:
# ['Super Mario', 'The Legend of Zelda', 'Pokemon',
#  'Final Fantasy', 'Street Fighter']


# ============================================================
# 2. LIST SLICING
# Syntax: list[start:stop]
# The stop index is excluded.
# ============================================================

print(games[1:1])  # []
print(games[1:2])  # ['The Legend of Zelda']
print(games[1:3])  # ['The Legend of Zelda', 'Pokemon']


# ============================================================
# 3. SLICE ASSIGNMENT — INSERT ITEMS
# ============================================================

games[1:1] = ["test1", "test2"]

print(games)

# OUTPUT:
# ['Super Mario', 'test1', 'test2',
#  'The Legend of Zelda', 'Pokemon',
#  'Final Fantasy', 'Street Fighter']


# ============================================================
# 4. SLICE ASSIGNMENT — REMOVE ITEMS
# ============================================================

games[1:3] = []

print(games)

# OUTPUT:
# ['Super Mario', 'The Legend of Zelda',
#  'Pokemon', 'Final Fantasy', 'Street Fighter']


# ============================================================
# 5. LOOP THROUGH A LIST
# ============================================================

for game in games:
    print(game)

# OUTPUT:
# Super Mario
# The Legend of Zelda
# Pokemon
# Final Fantasy
# Street Fighter


# ============================================================
# 6. PRINT ITEMS ON THE SAME LINE
# ============================================================

for game in games:
    print(game, end=" ")

# OUTPUT:
# Super Mario The Legend of Zelda Pokemon Final Fantasy Street Fighter


# ============================================================
# 7. PRINT ITEMS USING A TAB
# ============================================================

for game in games:
    print(game, end="\t")

# OUTPUT:
# Super Mario    The Legend of Zelda    Pokemon    Final Fantasy    Street Fighter


# ============================================================
# 8. MEMBERSHIP CHECKING
# Use 'in' to check whether an item exists.
# ============================================================

if "Clash of Clan" in games:
    print("Yes")
else:
    print("No")

# OUTPUT:
# No


# Add an item
games.append("Clash of Clan")

if "Clash of Clan" in games:
    print("Yes")
else:
    print("No")

# OUTPUT:
# Yes


# ============================================================
# 9. REMOVE THE LAST ITEM USING pop()
# ============================================================

removed_game = games.pop()

print("Removed:", removed_game)

# OUTPUT:
# Removed: Clash of Clan


# Check again
if "Clash of Clan" in games:
    print("Yes")
else:
    print("No")

# OUTPUT:
# No


# ============================================================
# 10. REMOVE A SPECIFIC ITEM
# ============================================================

games.remove("Pokemon")

print(games)

# OUTPUT:
# ['Super Mario', 'The Legend of Zelda',
#  'Final Fantasy', 'Street Fighter']


# ============================================================
# 11. INSERT AN ITEM AT A SPECIFIC INDEX
# Syntax: list.insert(index, item)
# ============================================================

games.insert(1, "Free Fire")

print(games)

# OUTPUT:
# ['Super Mario', 'Free Fire',
#  'The Legend of Zelda', 'Final Fantasy',
#  'Street Fighter']


# ============================================================
# 12. COPY A LIST
# ============================================================

games_copy = games.copy()

print(games_copy)

# OUTPUT:
# ['Super Mario', 'Free Fire',
#  'The Legend of Zelda', 'Final Fantasy',
#  'Street Fighter']


# Modify the copied list
games_copy.append("Clash of Clan")

print(games_copy)

# OUTPUT:
# ['Super Mario', 'Free Fire',
#  'The Legend of Zelda', 'Final Fantasy',
#  'Street Fighter', 'Clash of Clan']


# Original list remains unchanged
print(games)

# OUTPUT:
# ['Super Mario', 'Free Fire',
#  'The Legend of Zelda', 'Final Fantasy',
#  'Street Fighter']


# ============================================================
# 13. LIST COMPREHENSION — SQUARES
# ============================================================

squared_list = [x**2 for x in range(10)]

print(squared_list)

# OUTPUT:
# [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]


# ============================================================
# 14. LIST COMPREHENSION — CUBES
# ============================================================

cube_list = [x**3 for x in range(10)]

print(cube_list)

# OUTPUT:
# [0, 1, 8, 27, 64, 125, 216, 343, 512, 729]


# ============================================================
# 15. UNDERSTANDING range()
# ============================================================

print(list(range(10)))

# OUTPUT:
# [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# range(10) generates numbers from 0 to 9.
# The stop value 10 is excluded.