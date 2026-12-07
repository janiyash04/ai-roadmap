
try:
    with open("homework.txt", "r") as f:
        print(f.read())
except FileNotFoundError:
    print("That file doesn't exist yet.")

print("Program keeps going!")


try:
    with open("favorites.txt", "r") as f:
        print(f.read())
except FileNotFoundError:
    print("No favorites saved yet.")

print("Program keeps going!")