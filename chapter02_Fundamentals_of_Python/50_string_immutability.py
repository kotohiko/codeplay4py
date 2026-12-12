# Example 2.50: String Immutability

word = "Python"

# The following statement raises TypeError:
# word[0] = "J"

word = "J" + word[1:]

print(word)
