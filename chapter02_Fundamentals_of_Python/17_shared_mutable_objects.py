# Example 2.17: Shared Mutable Objects

first = [1, 2, 3]
second = first

second.append(4)

print(first)
print(second)
print(first is second)
