# Example 2.78: Shared References

first = [1, 2]
second = first

second.append(3)

print(first)
