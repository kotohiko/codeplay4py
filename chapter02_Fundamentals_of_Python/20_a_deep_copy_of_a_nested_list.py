# Example 2.20: A Deep Copy of a Nested List

import copy

original = [[1, 2], [3, 4]]
copied = copy.deepcopy(original)

copied[0].append(99)

print(original)
print(copied)
print(original[0] is copied[0])
