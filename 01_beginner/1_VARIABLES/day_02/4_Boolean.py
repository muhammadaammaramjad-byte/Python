
# ==================================================
# Task 4 — Boolean (bool)
# ==================================================

# 1. Understand True and False

print(bool(""))
print(bool("Python"))
print(bool("False"))

# Output:
# False
# True
# True

# Explanation:
# An empty string "" is False.
# A non-empty string is True.
# Even the string "False" is True because it is not empty.


# 2. Check empty and non-empty lists

print(bool([]))
print(bool([1, 2, 3]))

# Output:
# False
# True

# Explanation:
# An empty list [] is False.
# A list containing values is True.


# 3. Convert username and password into booleans

username = "Aammar"
password = ""

print("Username:", bool(username))
print("Password:", bool(password))

# Output:
# Username: True
# Password: False

# Explanation:
# username contains text, so it is True.
# password is empty, so it is False.


# 4. Update the password

password = "aa"

print("Updated password:", bool(password))
print("Password data type:", type(password))

# Output:
# Updated password: True
# Password data type: <class 'str'>

# Explanation:
# The password contains characters, so bool(password) is True.
# However, password is still a string.
# bool(password) checks its truth value; it does not change
# the original variable's data type.


# 5. Check whether both values are True

username = "Aammar"
password = "aa"

print("Both values are True:", bool(username) and bool(password))

# Output:
# Both values are True: True

# Explanation:
# and returns True only when both conditions are True.


# ==================================================
# Important Concepts
# ==================================================

# bool() = Converts a value into True or False.

# Falsy values:
# bool("")       -> False
# bool([])       -> False
# bool(0)        -> False
# bool(0.0)      -> False
# bool(None)     -> False

# Truthy values:
# bool("Python") -> True
# bool("False")  -> True
# bool([1, 2])    -> True
# bool(10)       -> True
# bool(-1)       -> True

# Boolean operators:
# and = True when both conditions are True.
# or  = True when at least one condition is True.
# not = Reverses a Boolean value.

print(True and True)    # True
print(True and False)   # False
print(True or False)    # True
print(not True)         # False


# ==================================================
# Extra Practice — Simple Login Check
# ==================================================

username = "Aammar"
password = "Noctyra123"

if bool(username) and bool(password):
    print("Both username and password are provided.")
else:
    print("Username or password is missing.")

# Output:
# Both username and password are provided.

# Important:
# This only checks whether the fields are empty.
# It does NOT verify whether the password is correct.
