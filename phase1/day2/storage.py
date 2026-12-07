
def save_favorites(items):
    with open("favorites.txt", "w") as f:
        for item in items:
            f.write(item + "\n")

def load_favorites():
    try:
        with open("favorites.txt", "r") as f:
            return [line.strip() for line in f.readlines()]
    except FileNotFoundError:
        return []
