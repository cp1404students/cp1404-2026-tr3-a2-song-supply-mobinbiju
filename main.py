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
from kivy.uix.button import Button

from songcollection import SongCollection

FILENAME = "songs.json"
LEARNED_COLOUR = (0.35, 0.18, 0.35, 1)
UNLEARNED_COLOUR = (0, 0.35, 0.18, 1)


class SongSupplyApp(App):
    """Kivy app to display, sort, add and learn songs from a SongCollection."""
    songs_count_text = StringProperty()
    status_text = StringProperty()

    def __init__(self, **kwargs):
        """Construct the main app with a single SongCollection."""
        super().__init__(**kwargs)
        self.song_collection = SongCollection()

    def build(self):
        """Build the Kivy app from the kv file and load the songs."""
        self.title = "Song Supply 2.0 by Mobin Biju"
        self.root = Builder.load_file("app.kv")
        self.song_collection.load_songs(FILENAME)
        self.create_song_buttons()
        self.status_text = f"Loaded {len(self.song_collection.songs)} songs from {FILENAME}"
        return self.root

    def create_song_buttons(self):
        """Create a button for each song in the collection."""
        songs_box = self.root.ids.songs_box
        songs_box.clear_widgets()
        for song in self.song_collection.songs:
            songs_box.add_widget(self.create_song_button(song))
        self.update_songs_count()

    def create_song_button(self, song):
        """Return a new button linked to the given song."""
        song_button = Button(background_normal="")
        song_button.song = song
        self.update_song_button(song_button)
        return song_button

    @staticmethod
    def update_song_button(song_button):
        """Update the text and colour of a song button to match its song."""
        song = song_button.song
        song_button.text = str(song)
        song_button.background_color = LEARNED_COLOUR if song.is_learned else UNLEARNED_COLOUR

    def update_songs_count(self):
        """Update the top status label with the number of songs to learn and learned."""
        self.songs_count_text = (f"{self.song_collection.count_unlearned_songs()} songs to learn, "
                                 f"{self.song_collection.count_learned_songs()} songs learned")


if __name__ == '__main__':
    SongSupplyApp().run()
