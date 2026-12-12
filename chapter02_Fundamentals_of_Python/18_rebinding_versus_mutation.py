# Example 2.18: Rebinding Versus Mutation

first = [1, 2, 3]
second = first

first = [4, 5, 6]

print(first)
print(second)
print(first is second)
