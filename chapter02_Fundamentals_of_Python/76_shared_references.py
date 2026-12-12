# Example 2.76: Shared References

first = [1, 2]
second = first

second.append(3)

print(first)
