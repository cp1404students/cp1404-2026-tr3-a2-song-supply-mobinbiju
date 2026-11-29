"""Tests for SongCollection class."""
import os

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
    years = [song.year for song in song_collection.songs]
    assert years == sorted(years)

    print("Test sorting - title:")
    song_collection.sort("title")
    print(song_collection)
    titles = [song.title for song in song_collection.songs]
    assert titles == sorted(titles)

    print("Test sorting - artist:")
    song_collection.sort("artist")
    print(song_collection)
    artists = [song.artist for song in song_collection.songs]
    assert artists == sorted(artists)

    print("Test sorting - is_learned (unlearned songs first):")
    song_collection.sort("is_learned")
    print(song_collection)
    learned_statuses = [song.is_learned for song in song_collection.songs]
    assert learned_statuses == sorted(learned_statuses)

    # Test songs with the same key are then sorted by title
    print("Test sorting by key then title:")
    tied_collection = SongCollection()
    tied_collection.add_song(Song("Yesterday", "The Beatles", 1965, False))
    tied_collection.add_song(Song("Help!", "The Beatles", 1965, False))
    tied_collection.sort("year")
    print(tied_collection)
    assert [song.title for song in tied_collection.songs] == ["Help!", "Yesterday"]

    # Test saving songs then loading them back into a new collection
    print("Test saving and loading songs:")
    test_filename = "test_songs.json"
    song_collection.save_songs(test_filename)
    loaded_collection = SongCollection()
    loaded_collection.load_songs(test_filename)
    os.remove(test_filename)
    print(loaded_collection)
    assert str(loaded_collection) == str(song_collection)
    assert loaded_collection.count_learned_songs() == song_collection.count_learned_songs()

run_tests()
