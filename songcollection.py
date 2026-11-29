"""
CP1404 Assignment 2 - Song Supply 2.0
SongCollection class to store and manage a list of Song objects.
"""

import json
from operator import attrgetter

from song import Song

class SongCollection:
    """Represent a collection of Song objects."""

    def __init__(self):
        """Initialise a SongCollection with an empty list of songs."""
        self.songs = []

    def __str__(self):
        """Return a string of all songs in the collection, one per line."""
        return "\n".join(str(song) for song in self.songs)

    def add_song(self, song):
        """Add a single Song object to the collection."""
        self.songs.append(song)

    def count_unlearned_songs(self):
        """Return the number of songs that have not been learned."""
        return len([song for song in self.songs if not song.is_learned])

    def count_learned_songs(self):
        """Return the number of songs that have been learned."""
        return len(self.songs) - self.count_unlearned_songs()

    def load_songs(self, filename):
        """Load songs from a JSON file into the collection as Song objects."""
        with open(filename, "r", encoding="utf-8") as in_file:
            song_records = json.load(in_file)
        for song_record in song_records:
            song = Song(song_record["title"], song_record["artist"], song_record["year"], song_record["is_learned"])
            self.add_song(song)

    def sort(self, key):
        """Sort songs by the given attribute key, then by title."""
        self.songs.sort(key=attrgetter(key, "title"))

    def save_songs(self, filename):
        """Save all songs in the collection to a JSON file."""
        song_records = [{"title": song.title, "artist": song.artist, "year": song.year, "is_learned": song.is_learned}
                        for song in self.songs]
        with open(filename, "w", encoding="utf-8") as out_file:
            json.dump(song_records, out_file)