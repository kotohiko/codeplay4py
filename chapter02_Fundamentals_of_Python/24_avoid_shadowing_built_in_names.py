# Example 2.24: Avoid Shadowing Built-in Names

# Avoid:
# list = [1, 2, 3]
# str = "Python"

numbers = [1, 2, 3]
text = "Python"

print(numbers)
print(text)
