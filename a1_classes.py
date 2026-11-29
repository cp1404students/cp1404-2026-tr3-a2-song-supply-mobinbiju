"""
CP1404 Assignment 1 - Song Supply
Name: Mobin Biju
"""

import random
from operator import itemgetter

FILENAME = "songs.csv"
CLASSIC_YEAR = 1975
LEARNED = "l"
UNLEARNED = "u"

MENU = """D - Display songs
R - Recommend a random song
A - Add a new song
C - Complete a song
Q - Quit"""


def main():
    """Manage the song supply program."""
    print("Song Supply 1.0 - by Mobin Biju")
    songs = load_songs(FILENAME)
    print(f"{len(songs)} songs loaded")

    print(MENU)
    choice = input(">>> ").upper()

    while choice != "Q":
        if choice == "D":
            display_songs(songs)
        elif choice == "R":
            recommend_song(songs)
        elif choice == "A":
            add_song(songs)
        elif choice == "C":
            complete_song(songs)
        else:
            print("Invalid menu choice")

        print(MENU)
        choice = input(">>> ").upper()

    save_songs(FILENAME, songs)
    print(f"{len(songs)} songs saved to {FILENAME}")
    print("Enjoy the music!")


def load_songs(filename):
    """Read song details from a CSV file."""
    songs = []

    try:
        with open(filename, "r") as in_file:
            for line in in_file:
                song = line.strip().split(",")
                song[2] = int(song[2])
                songs.append(song)

    except FileNotFoundError:
        print(f"ERROR: '{filename}' not found")

    return songs


def sort_songs(songs):
    """Sort songs by release year followed by title."""
    songs.sort(key=itemgetter(2, 0))


def save_songs(filename, songs):
    """Write the sorted song collection to a CSV file."""
    sort_songs(songs)

    with open(filename, "w") as out_file:
        for title, artist, year, status in songs:
            print(f"{title},{artist},{year},{status}", file=out_file)


def get_unlearned_songs(songs):
    """Return songs that are yet to be learned."""
    remaining_songs = []

    for song in songs:
        if song[3] == UNLEARNED:
            remaining_songs.append(song)

    return remaining_songs


def display_songs(songs):
    """Show the song collection and learning progress."""
    if not songs:
        print("No songs")
    else:
        sort_songs(songs)

        for index, song in enumerate(songs, 1):
            display_song(index, song)

        remaining_count = len(get_unlearned_songs(songs))
        learned_count = len(songs) - remaining_count

        print(f"{learned_count} songs learned, "
              f"{remaining_count} songs still to learn")


def display_song(number, song):
    """Display an individual song with its status."""
    title, artist, year, status = song

    if status == UNLEARNED:
        marker = "*"
    else:
        marker = " "

    if year <= CLASSIC_YEAR:
        classic_label = " (classic)"
    else:
        classic_label = ""

    print(f"{number:2}. {marker} {title:25} - "
          f"{artist:20} {year}{classic_label}")


def recommend_song(songs):
    """Suggest a randomly selected unlearned song."""
    remaining_songs = get_unlearned_songs(songs)

    if remaining_songs:
        song = random.choice(remaining_songs)
        print(f"Let's learn... {song[0]} by {song[1]}")
    else:
        print("No songs to learn")


def add_song(songs):
    """Collect details and append a song to the collection."""
    print("Enter details for a new song")

    title = get_required_text("Title: ")
    artist = get_required_text("Artist: ")
    year = get_positive_integer("Year: ")

    songs.append([title, artist, year, UNLEARNED])

    print(f"{title} by {artist} ({year}) added to supply of songs")


def complete_song(songs):
    """Update the learning status of a selected song."""
    remaining_songs = get_unlearned_songs(songs)

    if remaining_songs:
        sort_songs(songs)
        print("Enter the number of a song to mark as learned")

        index = get_song_index(len(songs))
        song = songs[index]

        if song[3] == UNLEARNED:
            song[3] = LEARNED
            print(f"{song[0]} by {song[1]} learned")
        else:
            print("You have already learned that song")
    else:
        print("No songs to learn")


def get_song_index(song_count):
    """Return a valid zero-based song index."""
    number = get_positive_integer(">>> ")

    while number > song_count:
        print("Invalid song number")
        number = get_positive_integer(">>> ")

    return number - 1


def get_required_text(prompt):
    """Request text containing at least one non-space character."""
    text = input(prompt).strip()

    while not text:
        print("Input can not be blank")
        text = input(prompt).strip()

    return text


def get_positive_integer(prompt):
    """Request a valid integer greater than zero."""
    valid_number = False

    while not valid_number:
        try:
            number = int(input(prompt))

            if number > 0:
                valid_number = True
            else:
                print("Number must be > 0")

        except ValueError:
            print("Enter a valid integer")

    return number


if __name__ == "__main__":
    main()