def make_shirt(size: str = "large", message: str = "I love Python") -> None:
    """Print a summary of the shirt being made."""
    print(f"Making a {size} shirt with the message: {message}!")


make_shirt("xLarge")


def greet_user(name: str) -> str:
    return f"Hello, {name.title()}!"


print(greet_user("mayor"))


def build_person(first_name, last_name):
    person = {"first": first_name, "last": last_name}
    return person


person = build_person("albert", "hendrix")


def make_album(artist_name: str, album_name: str, songs_numbers=None) -> dict:
    music = {"artist": artist_name, "album": album_name}

    if songs_numbers:
        music["number_of_songs"] = songs_numbers
    return music


def user_albums() -> list[dict]:
    albums = []

    while True:
        prompt_artist = input("Enter the name of the artist (or 'q' quit): ")
        if prompt_artist.lower() == "q":
            break

        prompt_album = input("Enter the name of the album (or 'q' quit): ")
        if prompt_album.lower() == "q":
            break

        user_album = make_album(prompt_artist, prompt_album)
        albums.append(user_album)

    return albums


songs = user_albums()
print(songs)


def greet_users(names: list):
    for name in names:
        message = f"Hello, {name.title()}"
        print(message)


greet_users(["julius", "dorcas"])


def build_user_profile(first, last, **user_info):
    user_info["first_name"] = first
    user_info["last_name"] = last

    return user_info


user_profile = build_user_profile(
    first="albert", last="einstein", field="physics", location="princeton"
)

print(user_profile)


def make_car(make, model, **car_info):
    """Return a dictionary describing a car

    Args:
        make: The manufacturer.
        model: The model name.
        **car_info: Any extra details, such as color, year, or engine.

    Returns:
        A new dictionary with make and model first, followed by the extras.
    """

    return {"make": make, "model": model, **car_info}


car = make_car("porsche", "gt2rs", color="dark green", year="2032", engine="6 cylinder")
print(car)
