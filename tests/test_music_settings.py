import pytest

from core.config import ConfigError, MusicSettings


@pytest.mark.parametrize("path", ["", "   "])
def test_enabled_music_needs_a_path(path):
    with pytest.raises(ConfigError, match="music.path"):
        MusicSettings(enabled=True, path=path)


def test_disabled_music_may_have_no_path():
    assert MusicSettings(enabled=False, path="").path == ""


def test_enabled_music_with_path_is_accepted():
    assert MusicSettings(enabled=True, path="music/").enabled
