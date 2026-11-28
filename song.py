"""
CP1404 Assignment 2 - Song Supply 2.0
Song class to store the details of a single song.
"""

CLASSIC_YEAR = 1975

class Song:
    """Represent a song with a title, artist, year and learned status."""

    def __init__(self, title="", artist="", year=0, is_learned=False):
        """Initialise a Song with title, artist, year and learned status."""
        self.title = title
        self.artist = artist
        self.year = year
        self.is_learned = is_learned

    def __str__(self):
        """Return a string showing the song details and learned status."""
        learned_label = " (learned)" if self.is_learned else ""
        return f"{self.title} by {self.artist} ({self.year}){learned_label}"

    def mark_learned(self):
        """Mark the song as learned."""
        self.is_learned = True

    def mark_unlearned(self):
        """Mark the song as unlearned."""
        self.is_learned = False

    def is_classic(self):
        """Determine if the song is a classic (released in or before the classic year)."""
        return self.year <= CLASSIC_YEAR