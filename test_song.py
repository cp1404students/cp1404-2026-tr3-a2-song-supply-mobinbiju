"""Tests for Song class."""
from song import Song


def run_tests():
    """Test Song class."""

    # Test empty song (defaults)
    print("Test empty song:")
    default_song = Song()
    print(default_song)
    assert default_song.artist == ""
    assert default_song.title == ""
    assert default_song.year == 0
    assert default_song.is_learned is False

    # Test initial-value song
    initial_song = Song("My Happiness", "Powderfinger", 1996, True)
    print("Test initial-value song:")
    print(initial_song)
    assert initial_song.title == "My Happiness"
    assert initial_song.artist == "Powderfinger"
    assert initial_song.year == 1996
    assert initial_song.is_learned

    # Test string representation of learned and unlearned songs
    print("Test __str__:")
    assert str(initial_song) == "My Happiness by Powderfinger (1996) (learned)"
    unlearned_song = Song("Heartbreak Hotel", "Elvis Presley", 1956, False)
    print(unlearned_song)
    assert str(unlearned_song) == "Heartbreak Hotel by Elvis Presley (1956)"

    # Test marking a song as unlearned then learned again
    print("Test mark_unlearned and mark_learned:")
    initial_song.mark_unlearned()
    print(initial_song)
    assert not initial_song.is_learned
    assert str(initial_song) == "My Happiness by Powderfinger (1996)"
    initial_song.mark_learned()
    print(initial_song)
    assert initial_song.is_learned

    # Test classic songs, including the boundary year
    print("Test is_classic:")
    assert not initial_song.is_classic()
    assert unlearned_song.is_classic()
    assert Song("Bohemian Rhapsody", "Queen", 1975).is_classic()
    assert not Song("Hotel California", "Eagles", 1976).is_classic()


run_tests()