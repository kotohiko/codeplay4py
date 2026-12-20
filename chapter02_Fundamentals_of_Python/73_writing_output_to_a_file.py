# Example 2.73: Writing Output to a File

with open("output.txt", "w", encoding="utf-8") as file:
    print("Hello, Python!", file=file)
    print("This line is stored in a file.", file=file)
