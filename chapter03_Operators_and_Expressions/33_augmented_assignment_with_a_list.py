# Example 3.33: Augmented Assignment with a List

numbers = [1, 2, 3]
alias = numbers

numbers += [4, 5]

print(numbers)
print(alias)
print(numbers is alias)
