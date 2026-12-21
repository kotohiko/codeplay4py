# Example 3.57: Enabling a Permission

READ = 1 << 0
WRITE = 1 << 1
EXECUTE = 1 << 2

permissions = READ

permissions |= WRITE

print(bool(permissions & READ))
print(bool(permissions & WRITE))
