## Write a file

with open("notes.txt", "w") as f:
    f.write("I am Learning AI\n")
    f.write("Day 2\n")

# READ it back
with open("notes.txt", "r") as f:
    text = f.read()

print(text)


with open("favorites.txt", "w") as f:
    f.write("I like python\n")
    f.write("I like AI\n")
    f.write("I like video games\n")

with open("favorites.txt", "r") as f:
    text1 = f.read()
print(text1)