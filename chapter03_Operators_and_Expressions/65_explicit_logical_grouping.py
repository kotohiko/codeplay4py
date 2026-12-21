# Example 3.65: Explicit Logical Grouping

age = 25
is_member = True
has_coupon = False

result = (age >= 18) and (is_member or has_coupon)

print(result)
