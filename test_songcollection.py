"""(Incomplete) Tests for SongCollection class."""
from song import Song
from songcollection import SongCollection


def run_tests():
    """Test SongCollection class."""

    # Test empty SongCollection (defaults)
    print("Test empty SongCollection:")
    song_collection = SongCollection()
    print(song_collection)
    assert not song_collection.songs  # an empty list is considered False

    # Test counting learned and unlearned songs in a known collection
    print("Test counting learned and unlearned songs:")
    known_collection = SongCollection()
    assert known_collection.count_unlearned_songs() == 0
    assert known_collection.count_learned_songs() == 0
    known_collection.add_song(Song("Heartbreak Hotel", "Elvis Presley", 1956, False))
    known_collection.add_song(Song("Amazing Grace", "John Newton", 1779, False))
    known_collection.add_song(Song("Macarena", "Los Del Rio", 1996, True))
    print(known_collection)
    assert len(known_collection.songs) == 3
    assert known_collection.count_unlearned_songs() == 2
    assert known_collection.count_learned_songs() == 1

    # Test loading songs
    print("Test loading songs:")
    song_collection.load_songs('songs.json')
    print(song_collection)
    assert song_collection.songs  # assuming file is non-empty, non-empty list is considered True

    assert all(isinstance(song, Song) for song in song_collection.songs)
    number_of_loaded_songs = len(song_collection.songs)
    assert song_collection.count_learned_songs() + song_collection.count_unlearned_songs() == number_of_loaded_songs

    # Test adding a new Song with values
    print("Test adding new song:")
    song_collection.add_song(Song("My Happiness", "Powderfinger", 1996, True))
    print(song_collection)

    assert len(song_collection.songs) == number_of_loaded_songs + 1
    assert song_collection.songs[-1].title == "My Happiness"

    # Test sorting songs
    print("Test sorting - year:")
    song_collection.sort("year")
    print(song_collection)
    # TODO: Add more sorting tests

    # TODO: Add more tests, as appropriate, for each method


run_tests()
