
# ==========================================
# TASK: MULTIPLE SET OPERATIONS
# Topic: Set Operations + Comparisons
# ==========================================

# Create three sets
A = {10, 20, 30}
B = {20, 30, 40}
C = {10, 20, 30, 40, 50}

# 1. Find A union B
union_result = A.union(B)

# 2. Find A intersection B
intersection_result = A.intersection(B)

# 3. Find A difference B
difference_result = A.difference(B)

# 4. Find A symmetric difference B
symmetric_difference_result = A.symmetric_difference(B)

# 5. Check whether A is a subset of C
subset_result = A.issubset(C)

# 6. Check whether C is a superset of A
superset_result = C.issuperset(A)

# 7. Check whether A and B are disjoint
disjoint_result = A.isdisjoint(B)

# 8. Print all results
print("A Union B:", union_result)
print("A Intersection B:", intersection_result)
print("A Difference B:", difference_result)
print("A Symmetric Difference B:", symmetric_difference_result)
print("Is A a subset of C?", subset_result)
print("Is C a superset of A?", superset_result)
print("Are A and B disjoint?", disjoint_result)
