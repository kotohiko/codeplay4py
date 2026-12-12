# Example 2.6: Comparing Floating-Point Values

result = 0.1 + 0.2
expected = 0.3
tolerance = 1e-9

print(abs(result - expected) < tolerance)
