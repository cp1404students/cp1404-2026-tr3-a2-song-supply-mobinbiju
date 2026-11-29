"""
Name: Mobin Biju
Date Started: 28/11/2026
Brief Project Description: Song Supply 2.0 is a Kivy GUI program that uses the Song and SongCollection classes
to manage a list of songs to learn. Songs can be sorted, added and marked as learned or unlearned.
GitHub URL: https://github.com/cp1404students/cp1404-2026-tr3-a2-song-supply-mobinbiju
"""

from kivy.app import App
from kivy.lang import Builder
from kivy.properties import ListProperty, StringProperty
from kivy.uix.button import Button

from song import Song
from songcollection import SongCollection

FILENAME = "songs.json"
LEARNED_COLOUR = (0.35, 0.18, 0.35, 1)
UNLEARNED_COLOUR = (0, 0.35, 0.18, 1)
SORT_LABEL_TO_KEY = {"Artist": "artist", "Title": "title", "Year": "year", "Learned": "is_learned"}
DEFAULT_SORT_LABEL = "Artist"


class SongSupplyApp(App):
    """Kivy app to display, sort, add and learn songs from a SongCollection."""

    songs_count_text = StringProperty()
    status_text = StringProperty()
    sort_labels = ListProperty()

    def __init__(self, **kwargs):
        """Construct the main app with a single SongCollection."""
        super().__init__(**kwargs)
        self.song_collection = SongCollection()

    def build(self):
        """Build the Kivy app from the kv file and load the songs."""
        self.title = "Song Supply 2.0 by Mobin Biju"
        self.root = Builder.load_file("app.kv")
        self.sort_labels = list(SORT_LABEL_TO_KEY)
        self.song_collection.load_songs(FILENAME)
        # Setting the spinner text calls sort_songs, which creates the song buttons
        self.root.ids.sort_spinner.text = DEFAULT_SORT_LABEL
        self.status_text = f"Loaded {len(self.song_collection.songs)} songs from {FILENAME}"
        return self.root

    def sort_songs(self, sort_label):
        """Sort the songs by the attribute matching the chosen sort label and recreate the song buttons."""
        self.song_collection.sort(SORT_LABEL_TO_KEY[sort_label])
        self.create_song_buttons()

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
        song_button.bind(on_release=self.handle_song_press)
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

    def handle_song_press(self, instance):
        """Toggle the learned status of the pressed song and show a message about it."""
        song = instance.song
        if song.is_learned:
            song.mark_unlearned()
            message = f"You need to learn {song.title}"
        else:
            song.mark_learned()
            message = f"You have learned {song.title}"
        if song.is_classic():
            message += " (classic)"
        self.status_text = message
        self.update_song_button(instance)
        self.update_songs_count()

    def handle_add_song(self):
        """Add a new song from the input fields if they are all valid."""
        title = self.root.ids.title_input.text.strip()
        artist = self.root.ids.artist_input.text.strip()
        year_text = self.root.ids.year_input.text.strip()
        if not title or not artist or not year_text:
            self.status_text = "Please complete every field"
            return
        try:
            year = int(year_text)
        except ValueError:
            self.status_text = "Enter a valid number"
            return
        if year <= 0:
            self.status_text = "The year must be > 0"
            return
        new_song = Song(title, artist, year)
        self.song_collection.add_song(new_song)
        self.root.ids.songs_box.add_widget(self.create_song_button(new_song))
        self.update_songs_count()
        self.handle_clear()

    def handle_clear(self):
        """Clear all input fields and the status label."""
        self.root.ids.title_input.text = ""
        self.root.ids.artist_input.text = ""
        self.root.ids.year_input.text = ""
        self.status_text = ""

    def on_stop(self):
        """Save the songs to the JSON file when the app closes."""
        self.song_collection.save_songs(FILENAME)


if __name__ == '__main__':
    SongSupplyApp().run()
