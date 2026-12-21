# Example 3.28: Short-Circuit Evaluation

def check_condition():
    print("Function was called.")
    return True


print(False and check_condition())
print(True or check_condition())
