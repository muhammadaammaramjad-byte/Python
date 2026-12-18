# ============================================================
# 1. CREATE A SHOPPING LIST
# ============================================================

shop = ["milk", "bread", "eggs"]

print(shop)

# OUTPUT:
# ['milk', 'bread', 'eggs']


# ============================================================
# 2. APPEND() — ADD ONE ITEM AT THE END
# ============================================================

shop.append("butter")

print(shop)

# OUTPUT:
# ['milk', 'bread', 'eggs', 'butter']

# INTERNAL IDEA:
# append() adds one element to the end of the existing list.
# It modifies the original list.


# ============================================================
# 3. INSERT() — ADD AN ITEM AT A SPECIFIC INDEX
# ============================================================

shop.insert(1, "burger")

print(shop)

# OUTPUT:
# ['milk', 'burger', 'bread', 'eggs', 'butter']

# INTERNAL IDEA:
# insert() places an item at the specified index.
# Existing elements at that index and after it shift right.


# ============================================================
# 4. INSERT ANOTHER ITEM
# ============================================================

shop.insert(3, "juice")

print(shop)

# OUTPUT:
# ['milk', 'burger', 'bread', 'juice', 'eggs', 'butter']


# ============================================================
# 5. EXTEND() — ADD MULTIPLE ITEMS
# ============================================================

uncle = ["jorge", "taxan", "riro"]

shop.extend(uncle)

print(shop)

# OUTPUT:
# ['milk', 'burger', 'bread', 'juice',
#  'eggs', 'butter', 'jorge', 'taxan', 'riro']

# INTERNAL IDEA:
# extend() takes an iterable and adds its elements
# individually to the end of the existing list.


# ============================================================
# 6. REMOVE() — REMOVE BY VALUE
# ============================================================

shop.remove("bread")

print(shop)

# OUTPUT:
# ['milk', 'burger', 'juice', 'eggs',
#  'butter', 'jorge', 'taxan', 'riro']

# INTERNAL IDEA:
# remove() searches for the first matching value.
# It removes that value from the list.


# ============================================================
# 7. POP() — REMOVE AND RETURN AN ITEM
# ============================================================

removed_item = shop.pop()

print("Removed item:", removed_item)
print(shop)

# OUTPUT:
# Removed item: riro
# ['milk', 'burger', 'juice', 'eggs',
#  'butter', 'jorge', 'taxan']


# Remove an item using its index.
removed_item = shop.pop(1)

print("Removed item:", removed_item)
print(shop)

# OUTPUT:
# Removed item: burger
# ['milk', 'juice', 'eggs', 'butter', 'jorge', 'taxan']


# ============================================================
# 8. DEL — DELETE AN ITEM BY INDEX
# ============================================================

del shop[1]

print(shop)

# OUTPUT:
# ['milk', 'eggs', 'butter', 'jorge', 'taxan']

# INTERNAL IDEA:
# del removes an element from the list.
# Unlike pop(), del does not return the removed item.


# ============================================================
# 9. CLEAR() — REMOVE ALL ELEMENTS
# ============================================================

uncle.clear()

print(uncle)

# OUTPUT:
# []

# INTERNAL IDEA:
# clear() removes all elements from the existing list.
# The list itself still exists.


# ============================================================
# 10. CHECK THE FINAL LISTS
# ============================================================

print("Shopping list:", shop)
print("Uncle's list:", uncle)

# OUTPUT:
# Shopping list: ['milk', 'eggs', 'butter', 'jorge', 'taxan']
# Uncle's list: []