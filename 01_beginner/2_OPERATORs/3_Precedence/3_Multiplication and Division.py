# ==========================================
# Python Practice: Operator Precedence
# Topic: BODMAS Rule
# ==========================================


# 1. Multiplication before addition
result = 10 + 5 * 2
print(result)  # Expected: 20


# 2. Floor division and multiplication (left to right)
result = 20 // 3 * 2
print(result)  # Expected: 12


# 3. Modulus before addition
result = 25 % 4 + 10
print(result)  # Expected: 11


# 4. Division and multiplication before subtraction
result = 100 - 20 / 2 * 3
print(result)  # Expected: 70.0


# 5. Addition and subtraction (left to right)
result = 10 + 20 - 5
print(result)  # Expected: 25


# 6. Addition and subtraction (left to right)
result = 100 - 20 + 10
print(result)  # Expected: 90


# 7. Subtraction (left to right)
result = 50 - 10 - 5
print(result)  # Expected: 35


# 8. Addition and subtraction (left to right)
result = 200 + 50 - 30 + 10
print(result)  # Expected: 230


# 9. Exponentiation before multiplication and addition
result = 10 + 5 * 2 ** 2
print(result)  # Expected: 30


# 10. Parentheses before exponentiation
result = (10 + 5) * 2 ** 2
print(result)  # Expected: 60


# 11. Division before addition
result = 100 / 5 + 2 * 3
print(result)  # Expected: 26.0


# 12. Floor division before subtraction and addition
result = 50 - 10 // 2 + 3
print(result)  # Expected: 48


# 13. Parentheses, division, and multiplication
result = (20 + 10) / 3 * 2
print(result)  # Expected: 20.0


# 14. Exponentiation (right to left)
result = 2 ** 3 ** 2
print(result)  # Expected: 512


# 15. Modulus, multiplication, and addition
result = 100 % 30 + 5 * 2
print(result)  # Expected: 20


# 16. Parentheses and floor division
result = (100 - 20) // (5 + 3)
print(result)  # Expected: 10

# ======================================

# Highest Priority
#        |
#        v
# 1. ()          Parentheses
# 2. **          Exponentiation
# 3. *, /, //, % Multiplication, division, floor division, modulus
# 4. +, -        Addition, subtraction
#        |
#        v
# Lowest Priority