"""
CP1404 Assignment 2 - Song Supply 2.0
Song class to store the details of a single song.
"""


class Song:
    """Represent a song with a title, artist, year and learned status."""

    def __init__(self, title="", artist="", year=0, is_learned=False):
        """Initialise a Song with title, artist, year and learned status."""
        self.title = title
        self.artist = artist
        self.year = year
        self.is_learned = is_learned