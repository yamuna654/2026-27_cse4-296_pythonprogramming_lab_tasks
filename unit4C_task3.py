with open("exam.txt", "r") as file:
    content = file.read()
lines = content.splitlines()
words = content.split()
characters = len(content)

print("Number of Lines:", len(lines))
print("Number of Words:", len(words))
print("Number of Characters:", characters)
