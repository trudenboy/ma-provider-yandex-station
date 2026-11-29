"""Player configuration for low-latency Station streaming."""

from __future__ import annotations

from types import SimpleNamespace
from typing import TYPE_CHECKING, cast

import pytest
<<<<<<< provider
from music_assistant_models.config_entries import PlayerConfig
||||||| upstream-base
from music_assistant_models.config_entries import ConfigEntry, PlayerConfig
from music_assistant_models.enums import ConfigEntryType, ContentType
=======
from music_assistant_models.config_entries import ConfigEntry, PlayerConfig
from music_assistant_models.enums import ConfigEntryType, ContentType, MediaType
>>>>>>> upstream-head

<<<<<<< provider
from music_assistant.constants import CONF_ENTRY_OUTPUT_CODEC
from music_assistant.providers.yandex_station.player import YandexStationPlayer
||||||| upstream-base
from music_assistant.constants import CONF_PLAYBACK_QUALITY
from provider.player import YandexStationPlayer
=======
from music_assistant.constants import CONF_LIVE_SOURCE_PLAYBACK_QUALITY, CONF_PLAYBACK_QUALITY
from provider.player import YandexStationPlayer
>>>>>>> upstream-head

if TYPE_CHECKING:
    from music_assistant import MusicAssistant

<<<<<<< provider
||||||| upstream-base
# the playback quality entry the config controller adds for the Station
PLAYBACK_QUALITY_ENTRY = ConfigEntry(key=CONF_PLAYBACK_QUALITY, type=ConfigEntryType.STRING)

=======
# the playback quality entries the config controller adds for the Station
PLAYBACK_QUALITY_ENTRIES = [
    ConfigEntry(key=CONF_PLAYBACK_QUALITY, type=ConfigEntryType.STRING),
    ConfigEntry(key=CONF_LIVE_SOURCE_PLAYBACK_QUALITY, type=ConfigEntryType.STRING),
]

>>>>>>> upstream-head

def _make_player() -> YandexStationPlayer:
    """Build a player with no available intercept targets."""
    player = YandexStationPlayer.__new__(YandexStationPlayer)
    player._player_id = "test_station"
    player.mass = cast(
        "MusicAssistant",
        SimpleNamespace(players=SimpleNamespace(all_players=lambda **_kwargs: [])),
    )
    return player


async def test_new_station_uses_wav_for_queue_and_live_sources() -> None:
    """An unconfigured Station uses the measured low-latency streaming profile."""
<<<<<<< provider
    entries = await _make_player().get_config_entries()
    config = PlayerConfig.parse(
        entries,
        {"provider": "yandex_station", "player_id": "test_station", "values": {}},
||||||| upstream-base
    player = _make_player()
    entries = [*await player.get_config_entries(), PLAYBACK_QUALITY_ENTRY]
    player._config = cast(
        "PlayerConfig",
        PlayerConfig.parse(
            entries,
            {"provider": "yandex_station", "player_id": "test_station", "values": {}},
        ),
=======
    player = _make_player()
    entries = [*await player.get_config_entries(), *PLAYBACK_QUALITY_ENTRIES]
    player._config = cast(
        "PlayerConfig",
        PlayerConfig.parse(
            entries,
            {"provider": "yandex_station", "player_id": "test_station", "values": {}},
        ),
>>>>>>> upstream-head
    )

<<<<<<< provider
    assert config.get_value("output_codec") == "wav"
    assert config.get_value("prefer_wav_for_live_sources") is True
    assert config.get_value("http_profile") == "forced_content_length"
    assert CONF_ENTRY_OUTPUT_CODEC.default_value == "flac"
||||||| upstream-base
    assert player.output_codec == ContentType.WAV
    assert player.config.get_value("prefer_wav_for_live_sources") is True


def test_a_station_requires_a_content_length() -> None:
    """The Station gets a content length on every stream."""
    assert _make_player().requires_content_length is True
=======
    assert player.output_codec == ContentType.WAV
    assert player.output_codec_for(MediaType.AUDIO_SOURCE) == ContentType.WAV


def test_a_station_requires_a_content_length() -> None:
    """The Station gets a content length on every stream."""
    assert _make_player().requires_content_length is True
>>>>>>> upstream-head


@pytest.mark.parametrize("codec", ["flac", "mp3", "aac", "wav"])
async def test_saved_stream_preferences_override_station_defaults(codec: str) -> None:
    """Existing explicit choices remain effective after updating the provider."""
<<<<<<< provider
    entries = await _make_player().get_config_entries()
    config = PlayerConfig.parse(
        entries,
        {
            "provider": "yandex_station",
            "player_id": "test_station",
            "values": {"output_codec": codec, "prefer_wav_for_live_sources": False},
        },
||||||| upstream-base
    player = _make_player()
    entries = [*await player.get_config_entries(), PLAYBACK_QUALITY_ENTRY]
    player._config = cast(
        "PlayerConfig",
        PlayerConfig.parse(
            entries,
            {
                "provider": "yandex_station",
                "player_id": "test_station",
                "values": {
                    CONF_PLAYBACK_QUALITY: playback_quality,
                    "prefer_wav_for_live_sources": False,
                },
            },
        ),
=======
    player = _make_player()
    entries = [*await player.get_config_entries(), *PLAYBACK_QUALITY_ENTRIES]
    player._config = cast(
        "PlayerConfig",
        PlayerConfig.parse(
            entries,
            {
                "provider": "yandex_station",
                "player_id": "test_station",
                "values": {
                    CONF_PLAYBACK_QUALITY: playback_quality,
                    CONF_LIVE_SOURCE_PLAYBACK_QUALITY: "same_as_playback_quality",
                },
            },
        ),
>>>>>>> upstream-head
    )

<<<<<<< provider
    assert config.get_value("output_codec") == codec
    assert config.get_value("prefer_wav_for_live_sources") is False
||||||| upstream-base
    assert player.output_codec == codec
    assert player.config.get_value("prefer_wav_for_live_sources") is False
=======
    assert player.output_codec == codec
    assert player.output_codec_for(MediaType.AUDIO_SOURCE) == codec
>>>>>>> upstream-head
