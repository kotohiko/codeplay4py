# Example 2.19: A Shallow Copy of a Nested List

original = [[1, 2], [3, 4]]
copied = original.copy()

copied.append([5, 6])       # Changes only the copied outer list
copied[0].append(99)        # Changes an inner list shared by both

print(original)
print(copied)
print(original is copied)
print(original[0] is copied[0])
