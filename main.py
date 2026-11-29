"""
Name: Mobin Biju
Date Started: 28/11/2026
Brief Project Description: Song Supply 2.0 is a Kivy GUI program that uses the Song and SongCollection classes
to manage a list of songs to learn. Songs can be sorted, added and marked as learned or unlearned.
GitHub URL: https://github.com/cp1404students/cp1404-2026-tr3-a2-song-supply-mobinbiju
"""

from kivy.app import App
from kivy.lang import Builder
from kivy.properties import StringProperty


class SongSupplyApp(App):
    """Kivy app to display, sort, add and learn songs from a SongCollection."""
    songs_count_text = StringProperty()
    status_text = StringProperty()

    def build(self):
        """Build the Kivy app from the kv file."""
        self.title = "Song Supply 2.0 by Mobin Biju"
        self.root = Builder.load_file("app.kv")
        return self.root


if __name__ == '__main__':
    SongSupplyApp().run()
