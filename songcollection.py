"""
CP1404 Assignment 2 - Song Supply 2.0
SongCollection class to store and manage a list of Song objects.
"""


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