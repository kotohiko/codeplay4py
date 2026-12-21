# Example 3.58: Clearing a Permission

READ = 1 << 0
WRITE = 1 << 1
EXECUTE = 1 << 2

permissions = READ | WRITE | EXECUTE

permissions &= ~WRITE

print(bool(permissions & READ))
print(bool(permissions & WRITE))
print(bool(permissions & EXECUTE))
