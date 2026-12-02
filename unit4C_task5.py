
file_name = "exam.txt"

old_word = "Python"
new_word = "Java"
with open(file_name, "r") as file:
    content = file.read()
content = content.replace(old_word, new_word)
with open(file_name, "w") as file:
    file.write(content)

print("Word replaced successfully!")
