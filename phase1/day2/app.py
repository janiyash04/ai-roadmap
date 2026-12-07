from storage import save_favorites, load_favorites

save_favorites(["python", "AI", "video games"])
favorites = load_favorites()

if not favorites:
    print("No favorites saved yet.")
else:
    print("Your favorite items:")
    for item in favorites:
        print(item)
