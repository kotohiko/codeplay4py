# Example 3.56: Checking Permission Flags

READ = 1 << 0
WRITE = 1 << 1
EXECUTE = 1 << 2

permissions = READ | WRITE

print(bool(permissions & READ))
print(bool(permissions & WRITE))
print(bool(permissions & EXECUTE))
