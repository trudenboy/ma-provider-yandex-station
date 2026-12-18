---
id: "0005"
title: "Keep the Station audible during intercept"
size: S
status: done
priority: P2
effort_minutes: 10
feature_id:
---

## Problem Statement

When a Yandex Station starts native playback and the intercept feature hands
the same track to another Music Assistant player, the Station is always muted
(`setVolume 0`) and its volume is restored only when the intercept session
ends. That avoids an echo when both devices are in the same room, but when the
Station and the target player are in different rooms the user wants the same
music in both places and the mute silences one of them. Raising the Station
volume by hand does not help because the next track handoff mutes it again.

## Solution Summary

Add a per-player boolean setting, "Mute the Station during intercept",
enabled by default so current behavior is unchanged. When disabled, the
intercept handoff still hands the track to the target player and follows track
changes, pauses the target during Alice requests, mirrors seek and volume, and
ends the session when the Station stops, but it never sends `setVolume` to mute
or restore the Station. Alice going idle does not re-mute it either, and
Station volume changes — including 0 — mirror normally to the target when
volume mirroring is enabled.

## Acceptance Criteria

1. Each Station exposes a boolean "Mute the Station during intercept" setting that defaults to on.
2. With the setting on, the Station is muted at handoff, unmuted for Alice speech, re-muted afterwards and restored at session end exactly as before.
3. With the setting off, a handoff starts the target player without sending any volume command to the Station.
4. With the setting off, subsequent track handoffs, failed handoffs and session end send no volume commands to the Station.
5. With the setting off, Alice requests still pause the target once, but the Station stays audible and is not re-muted when Alice goes idle or speaks a standalone phrase.
6. With the setting off, Station volume changes (including zero) mirror to the target when volume mirroring is on, and mirroring off still leaves the target volume untouched.

## Test Plan

- `test_intercept_mute_setting_defaults_on_and_is_exposed` pins the config entry type and default.
- `test_intercept_without_mute_skips_mute_and_keeps_station_audible` pins a handoff with no volume command.
- `test_intercept_without_mute_never_sends_volume_on_handoff_or_session_end` pins track changes and session end.
- `test_intercept_without_mute_alice_does_not_remute_station` pins the Alice request/idle path.
- `test_intercept_without_mute_mirrors_station_volume_including_zero` pins volume mirroring including zero.
- `test_intercept_without_mute_respects_disabled_volume_mirror` pins that mirroring off leaves the target volume untouched.
- `test_intercept_without_mute_failed_handoff_sends_no_volume` pins failure cleanup.
- Existing intercept tests continue to cover the default-on mute, restore and Alice unmute/re-mute behavior.
- Manual verification: enable intercept with mute off on a real Station and a target in another room, confirm both play across track changes and Alice requests.
