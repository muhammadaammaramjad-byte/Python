# Task 1: Exponentiation has higher precedence than addition.
result = 2 + 3 ** 2
print(result)  # Expected: 11


# Task 2: Exponentiation has higher precedence than multiplication.
result = 5 * 2 ** 3
print(result)  # Expected: 40


# Task 3: Parentheses have higher precedence than exponentiation.
result = (2 + 3) ** 2
print(result)  # Expected: 25


# Task 4: Use variables with exponentiation and addition.
base = 3
power = 4

result = (base ** power) + 10
print(result)  # Expected: 91