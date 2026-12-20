# Example 2.52: String Immutability

word = "Python"

# The following statement raises TypeError:
# word[0] = "J"

word = "J" + word[1:]

print(word)
