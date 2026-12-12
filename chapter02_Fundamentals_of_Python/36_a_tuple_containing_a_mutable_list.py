# Example 2.36: A Tuple Containing a Mutable List

items = ([1, 2], "Python")

items[0].append(3)

print(items)
