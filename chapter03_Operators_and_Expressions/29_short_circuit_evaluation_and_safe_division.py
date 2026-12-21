# Example 3.29: Short-Circuit Evaluation and Safe Division

number = 10
divisor = 0

if divisor != 0 and number / divisor > 2:
    print("The condition is satisfied.")
else:
    print("The divisor is zero or the condition is false.")
