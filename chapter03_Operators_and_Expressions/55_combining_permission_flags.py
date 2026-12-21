# Example 3.55: Combining Permission Flags

READ = 1 << 0
WRITE = 1 << 1
EXECUTE = 1 << 2

permissions = READ | WRITE

print(permissions)
print(bin(permissions))
