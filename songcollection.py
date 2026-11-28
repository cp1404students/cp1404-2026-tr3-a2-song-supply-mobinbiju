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

    def count_unlearned_songs(self):
        """Return the number of songs that have not been learned."""
        return len([song for song in self.songs if not song.is_learned])

    def count_learned_songs(self):
        """Return the number of songs that have been learned."""
        return len(self.songs) - self.count_unlearned_songs()