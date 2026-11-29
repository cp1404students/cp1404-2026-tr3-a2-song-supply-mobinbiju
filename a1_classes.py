"""
CP1404 Assignment 2 - Song Supply 2.0 (console version)
Name: Mobin Biju
Console program that uses the Song and SongCollection classes to manage a list of songs to learn.
"""

import random

from song import Song
from songcollection import SongCollection

FILENAME = "songs.json"
CLASSIC_YEAR = 1975
SORT_KEY = "year"

MENU = """D - Display songs
R - Recommend a random song
A - Add a new song
C - Complete a song
Q - Quit"""


def main():
    """Manage the song supply program."""
    print("Song Supply 2.0 - by Mobin Biju")
    song_collection = SongCollection()
    song_collection.load_songs(FILENAME)
    print(f"{len(song_collection.songs)} songs loaded")

    print(MENU)
    choice = input(">>> ").upper()

    while choice != "Q":
        if choice == "D":
            display_songs(song_collection)
        elif choice == "R":
            recommend_song(song_collection)
        elif choice == "A":
            add_new_song(song_collection)
        elif choice == "C":
            complete_song(song_collection)
        else:
            print("Invalid menu choice")

        print(MENU)
        choice = input(">>> ").upper()

    song_collection.sort(SORT_KEY)
    song_collection.save_songs(FILENAME)
    print(f"{len(song_collection.songs)} songs saved to {FILENAME}")
    print("Enjoy the music!")


def get_unlearned_songs(song_collection):
    """Return songs that are yet to be learned."""
    return [song for song in song_collection.songs if not song.is_learned]


def display_songs(song_collection):
    """Show the song collection and learning progress."""
    if not song_collection.songs:
        print("No songs")
    else:
        song_collection.sort(SORT_KEY)

        for number, song in enumerate(song_collection.songs, 1):
            display_song(number, song)

        remaining_count = len(get_unlearned_songs(song_collection))
        learned_count = len(song_collection.songs) - remaining_count

        print(f"{learned_count} songs learned, "
              f"{remaining_count} songs still to learn")


def display_song(number, song):
    """Display an individual song with its status."""
    if song.is_learned:
        marker = " "
    else:
        marker = "*"

    if song.year <= CLASSIC_YEAR:
        classic_label = " (classic)"
    else:
        classic_label = ""

    print(f"{number:2}. {marker} {song.title:25} - "
          f"{song.artist:20} {song.year}{classic_label}")


def recommend_song(song_collection):
    """Suggest a randomly selected unlearned song."""
    remaining_songs = get_unlearned_songs(song_collection)

    if remaining_songs:
        song = random.choice(remaining_songs)
        print(f"Let's learn... {song.title} by {song.artist}")
    else:
        print("No songs to learn")


def add_new_song(song_collection):
    """Collect details and add a new song to the collection."""
    print("Enter details for a new song")

    title = get_required_text("Title: ")
    artist = get_required_text("Artist: ")
    year = get_positive_integer("Year: ")

    song_collection.add_song(Song(title, artist, year, False))

    print(f"{title} by {artist} ({year}) added to supply of songs")


def complete_song(song_collection):
    """Update the learning status of a selected song."""
    remaining_songs = get_unlearned_songs(song_collection)

    if remaining_songs:
        song_collection.sort(SORT_KEY)
        print("Enter the number of a song to mark as learned")

        index = get_song_index(len(song_collection.songs))
        song = song_collection.songs[index]

        if song.is_learned:
            print("You have already learned that song")
        else:
            song.is_learned = True
            print(f"{song.title} by {song.artist} learned")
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