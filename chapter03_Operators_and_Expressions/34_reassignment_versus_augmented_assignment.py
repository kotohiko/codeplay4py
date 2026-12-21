# Example 3.34: Reassignment Versus Augmented Assignment

numbers = [1, 2, 3]
alias = numbers

numbers = numbers + [4, 5]

print(numbers)
print(alias)
print(numbers is alias)
