# Example 3.67: A Compound Logical Expression

age = 28
salary = 60000
has_experience = True

eligible = (
    age >= 18
    and salary >= 50000
    and has_experience
)

print(eligible)
