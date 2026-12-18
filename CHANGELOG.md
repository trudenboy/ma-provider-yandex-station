# Changelog

## [1.9.2] - 2026-12-18

### Fixed

- Yandex sign-in and token refresh now accept regional Yandex domains such as `yandex.uz`, `yandex.kz` and `yandex.by` (updated `ya-passport-auth` to 2.3.0).

## [1.9.1] - 2026-12-18

### Fixed

- Turning "Mute the Station during intercept" on during an active intercept session no longer leaves the Station muted after the session ends.

## [1.9.0] - 2026-12-18

### Added

- Added a per-player "Mute the Station during intercept" option (on by default); turning it off keeps the Station audible alongside the intercept target.
- Added a monochrome icon variant for the provider.

### Changed

- Prepared the player for Music Assistant's separate player and queue identifiers while keeping playback behavior unchanged.
- Updated the documented minimum Music Assistant version to 2.11.0; development-branch changes may require an MA development build.

## [1.8.1] - 2026-12-08

### Changed

- Used Music Assistant's shared zeroconf IP selection helper during mDNS discovery, falling back to the provider's address selector only when only link-local addresses are advertised.

## [1.8.0] - 2026-12-08

### Changed

- Updated the player to the Music Assistant player protocol model, supporting protocol linking, re-attachment, and disabled-player handling.
- Switched default streaming configuration from per-player output codec and HTTP profile entries to Music Assistant's playback quality and live-source quality settings (defaulting to uncompressed lossless / WAV) with automatic content-length negotiation.

### Fixed

- Kept Yandex Stations connected when firmware reports an empty player state (`playerState: null`) instead of dropping the connection with an error.
- Skipped link-local addresses (`169.254.x.x` / `fe80::`) when a Station advertises multiple IP addresses via Quasar or mDNS, preferring a reachable LAN IPv4 address so Stations no longer become unavailable with connection timeouts.

## [1.7.9] - 2026-10-28

### Fixed

- With voice control on, "Alice, stop" while the automatic resume is preparing the music now ends that resume for good; a question asked right after it no longer brings the music back.
- With voice control on, an automatic resume the Station refuses now leaves the player idle, so play resumes the queue instead of getting stuck.

## [1.7.8] - 2026-10-28

### Fixed

- With voice control on, pausing while the automatic resume after Alice is still preparing the music now stops it, so play resumes the queue instead of sending the Station a play that cannot bring the stream back.

## [1.7.7] - 2026-10-28

### Fixed

- With voice control on, an Alice request that starts while Music Assistant prepares the next stream now decides it: "Alice, stop" keeps the music stopped, and a question she answers resumes the queue afterwards.
- With voice control on, the automatic resume after Alice now works for a universal group: the Station no longer reports a source of its own for Music Assistant playback, so the group no longer stops it while it waits.
- Stopping or pausing a stream while Alice is listening no longer resumes the music after her answer.
- With voice control on, a question Alice answers over the Station's own track no longer replaces that track with the music the automatic resume was preparing.

## [1.7.6] - 2026-10-28

### Fixed

- With voice control on, the automatic resume no longer replaces the Station's own playback that started while the resumed track was being prepared.
- With voice control on, a question Alice answers after her request stopped the resumed music while it was being handed to the Station now resumes it again instead of leaving it stopped.
- Intercept no longer hands a track Alice starts over to the target player while she is still answering; the handoff waits until she is done.

## [1.7.5] - 2026-10-28

### Fixed

- With voice control on, a question Alice answers after a new request already stopped the automatic resume now resumes the music once that resume has returned, instead of leaving it stopped.
- Stopping the Station's own playback no longer reports the Station idle when it started the next track while the stop was being confirmed.

## [1.7.4] - 2026-10-28

### Fixed

- With voice control on, a question Alice answers while the automatic resume is already starting no longer leaves the music stopped: the resume that is underway continues.

## [1.7.3] - 2026-10-28

### Fixed

- With voice control on, pausing while the music waits for Alice to finish now stops it properly, so play resumes the Music Assistant queue afterwards instead of staying silent.
- "Alice, stop" spoken while the automatic resume is already starting now keeps the music stopped.
- The Station's own track is shown as a Yandex Music item only while the linked Yandex Music account is available, so favorites never go to a different account.

## [1.7.2] - 2026-10-28

### Fixed

- With voice control on, pressing play while the music waits for Alice to finish now resumes the Music Assistant queue right away instead of trying to resume the Station's own player.
- Music the Station starts on its own while the automatic resume after Alice is already running is no longer replaced by the resumed stream.
- "Alice, louder" followed by "Alice, stop" no longer resumes the music: the second request is judged by the volume it started at.

## [1.7.1] - 2026-10-28

### Fixed

- With voice control on, a second request right after Alice answered, such as "Alice, stop", now decides whether the music resumes instead of being overruled by the first one.
- A stop or pause from Music Assistant while the music waits for Alice to finish now cancels the automatic resume: the player shows the music as paused meanwhile instead of idle.
- A group stream that Alice interrupted on the Station is resumed through the group's queue instead of the Station's own, which could be empty.
- The Station's own content no longer keeps the previous track's type or cover, for example radio after a Yandex Music track.
- The Station's own playback that stays paused stops overriding the Music Assistant queue after a while, so play in Music Assistant resumes the queue again.

## [1.7.0] - 2026-10-27

### Added

- When the Station plays on its own (music Alice was asked for, the Yandex app) and the provider uses a linked Yandex Music account, the current track is shown as that Yandex Music item: the heart in Music Assistant adds it to the account's favorites instead of searching by title. The Station's cover art is shown as well.

## [1.6.3] - 2026-10-27

### Fixed

- After a Music Assistant stream is stopped, the Station's last reports of it no longer make the player show the Station's own playback as paused. The player stays idle on the Music Assistant queue, so play resumes the queue instead of the Station.

## [1.6.2] - 2026-10-27

### Fixed

- Music the Station starts on its own while a Music Assistant stream plays, such as music Alice was asked for, now replaces the stream in Music Assistant: the player shows the Station's track and can pause it, and intercept hands it over to the target player. Previously Music Assistant kept showing the stream as playing.
- Whether the Station plays a Music Assistant stream or its own music is now taken from the track id it reports instead of comparing titles, so a track with the same title no longer confuses the two.

## [1.6.1] - 2026-10-27

### Changed

- Debug logs now include the request id of each command sent to the Station and, for every Station report, the request id, track id and type of what it plays, to tell Music Assistant streams apart from the Station's own playback.

## [1.6.0] - 2026-10-27

### Changed

- Music Assistant leaves pausing a stream it plays on the Station to its own handling: the Station cannot pause such a stream, so pause stops it and play resumes the queue from the same position. The Station's own playback (Yandex Music started through Alice or the app) is shown as the Station's source and can still be paused and resumed.
- With voice control on, the stream Alice's request stopped, or a track Music Assistant started while Alice was listening, is resumed through Music Assistant's queue once Alice has answered.

### Fixed

- Pause, stop and play no longer leave the player in a state the Station did not report when a command fails, is cancelled, or crosses a Station report.
- Voice control and intercept now read Alice's state the same way: her answer to a request and a phrase spoken through `yandex_station/say` are no longer confused.

## [1.5.34] - 2026-10-27

### Fixed

- A pause or stop that does not reach the Station during a voice request no longer cancels the request's auto-resume: the requested track still starts once Alice has answered.
- A stop that does not reach the Station no longer forgets a paused Music Assistant stream when the Station reported in the meantime that it was stopped; play resumes the stream as before.
- With intercept on, a phrase spoken through `yandex_station/say` is now audible on a Station muted by the intercept session: the Station is unmuted for the phrase and muted again afterwards, while the target keeps playing.

## [1.5.33] - 2026-10-27

### Fixed

- With voice control on, a request Alice answers while Music Assistant is starting a track no longer hands the Station over to the Yandex track that was playing before: the requested track starts once Alice has answered. Alice's answer now also counts as speech for the auto-resume, while a phrase spoken through `yandex_station/say` after the interaction no longer resumes a paused stream.
- A pause or stop that is cancelled while waiting for the Station no longer leaves the player believing the stop happened: the previous session is restored, as for a rejected command.

## [1.5.32] - 2026-10-27

### Fixed

- A stop that the Station rejects no longer drops the Music Assistant stream it kept playing: until the stop takes effect, the Station's reports of that stream are no longer mistaken for new playback, as was already the case for pause.
- Decoding Station command responses no longer hides unexpected internal errors: only malformed nested fields fall back to raw bytes, as before, while genuine bugs are now reported instead of being silently turned into raw data.

## [1.5.31] - 2026-10-27

### Fixed

- Pausing the Station's own playback could end up as stopped instead of paused when the Station sent its state while the pause was in progress.
- With voice control enabled, pausing while Alice finished an answer no longer restarts playback three seconds later.
- A pause that times out no longer brings back the earlier Music Assistant stream when the Station has started other playback in the meantime.

## [1.5.30] - 2026-10-27

### Fixed

- `yandex_station/say` and `yandex_station/command` now follow Music Assistant's own player access rules. A user with full access was refused a Station that was missing from their saved player list, although the core ignores that list for such users.
- Pausing a Music Assistant stream could leave the Station ignoring its own playback started right afterwards when the Station reported the stop in its reply to the command. A pause or stop the Station rejects now also leaves the Music Assistant stream as it was.

## [1.5.29] - 2026-10-27

### Fixed

- With voice intercept enabled, asking Alice something while the intercept target plays (for example "Алиса, сколько времени?") no longer resumes the target before Alice answers. The Station also stays audible until the answer ends, instead of being muted again while Alice is still processing the request.

## [1.5.28] - 2026-10-26

### Fixed

- With voice control enabled, asking Alice something during Music Assistant playback (for example "Алиса, сколько времени?") no longer drops the Music Assistant session. The Station only ducks the music while Alice answers, so the stream now keeps playing and later pause and play from Music Assistant keep controlling the queue.

## [1.5.27] - 2026-10-26

### Fixed

- Pausing Music Assistant playback on a Station and then pressing play could leave the Station silent, or start the Station's own Yandex Music playback instead of the Music Assistant queue. A state update the Station sends just before it applies the pause no longer cancels the pending resume.

## [1.5.26] - 2026-10-26

### Fixed

- With experimental voice control on, a phrase spoken through `yandex_station/say` or `yandex_station/command` during Music Assistant playback no longer makes the provider lose track of the stream. Afterwards, pause and play from Music Assistant could start the Station's own Yandex Music playback instead of the Music Assistant queue.

## [1.5.25] - 2026-10-26

### Added

- API command `yandex_station/say` for automations and AI agents: makes a Station say a phrase in Alice's own voice. It takes `player_id` and `text`, needs the players control permission and respects each user's allowed players.
- API command `yandex_station/command`: hands a text request to Alice on a Station as if it had been spoken, for example "включи свет на кухне". Because Alice can then control everything linked to the Yandex account, it is available only after turning on the new provider option "Allow text requests to Alice through the API" (off by default).

## [1.5.24] - 2026-10-26

### Added

- New per-station setting "Mirror Station volume to intercept target". Turn it off to keep the intercept target's volume under Music Assistant's control: the Station's volume is no longer copied to the target, while the track, pause and seek still follow the Station ([#202](https://github.com/trudenboy/ma-provider-yandex-station/issues/202)). It is on by default, so existing setups behave as before.

## [1.5.23] - 2026-10-15

### Fixed

- Cloud features (device list, device configuration and cloud fallback commands) keep working after the Yandex session cookies expire. Yandex retired the page used to check the cookies, so the check failed with "Server disconnected" instead of logging in again.
- While voice control hands playback to another player, volume and seek changes made on the station are no longer reported as errors when that player goes offline. They are skipped quietly, as they already are for players that do not support volume or seek.

## [1.5.22] - 2026-10-07

### Fixed

- When Alice is activated while Music Assistant is starting playback on a station that is playing Yandex's own music, the requested track now resumes after Alice finishes. Previously the Yandex music that kept playing quietly during the conversation was treated as a new choice and the request was dropped. If you ask Alice for different music, that music keeps playing as before.

## [1.5.21] - 2026-10-07

### Changed

- Requires `ya-passport-auth` 2.2.0. Account selection no longer offers disabled Yandex Music instances.

### Fixed

- Talking to Alice while Music Assistant is preparing the first stream for an idle station, or for a station playing Yandex's own music, no longer lets that pending track start over the voice interaction. With voice control enabled, the request resumes once Alice finishes, as it already does during Music Assistant playback.

## [1.5.20] - 2026-10-06

### Fixed

- Pressing pause on the speaker or talking to Alice while Music Assistant is still preparing the next stream no longer lets that pending track start playing over the interruption. Resuming afterwards plays the requested track as before.

## [1.5.19] - 2026-10-06

### Fixed

- A slow playback request can no longer replace a newer track after its stream URL becomes available. Pausing or stopping while a stream URL is being prepared also prevents that request from restarting playback later.

## [1.5.18] - 2026-10-05

### Changed

- Requires Music Assistant 2.10.0 or newer and `ya-passport-auth` 2.1.0.
- While a linked Yandex Music account is still loading, Station waits once for Yandex Music to become ready. If the selected account is still missing after that, Music Assistant retries loading Station later; Station no longer keeps polling for up to 10 seconds.

### Fixed

- Linked Yandex Music accounts now use the tokens the account rotated most recently. Previously, older tokens left in the account's configuration could be used instead, causing repeated authorization failures after a token refresh.
- Startup and re-authentication read the linked account's tokens once, so the music token and session token always come from the same state of the account.

## [1.5.17] - 2026-10-03

### Fixed

- Cancelled playback commands now clear their active media state without disturbing a newer playback request, while cancellation still propagates to Music Assistant.

## [1.5.16] - 2026-10-03

### Fixed

- Reduced default playback startup delay by using lossless WAV for Station queues and live sources such as Ynison. Explicitly saved codec preferences remain unchanged.

## [1.5.15] - 2026-10-02

### Changed

- Intercept target selection now follows Music Assistant's shared list of audio-capable player types.

## [1.5.14] - 2026-09-30

### Fixed

- Linked Yandex Music accounts now wait for the selected account to load during startup, even when another account is already ready.

## [1.5.13] - 2026-09-29

### Removed

- Removed unused CSRF handling from Yandex Station requests.

### Fixed

- Setup errors retain their translated messages and placeholders when a failed setup is retried.

## [1.5.12] - 2026-09-29

### Fixed

- Late playback-command responses no longer restore a paused or completed stream or replace a newer playback request.
- Player setup remains compatible with current Music Assistant versions when selecting an intercept target.

## [1.5.11] - 2026-09-01

### Fixed

- Audio-client playback now rejects stale state updates received while the new stream command is still pending.
- Linked Yandex Music startup now waits for Music Assistant's provider-ready signal instead of polling at fixed intervals.

## [1.5.10] - 2026-08-28

### Changed

- Updated `ya-passport-auth[ma]` to 2.0.1 for exact linked-account credential lookup.

### Fixed

- Audio-client playback now starts reliably when a Yandex Station is already idle.

## [1.5.9] - 2026-08-28

### Fixed

- Borrowed Yandex Music setup credentials now remain bound to the selected account when it is temporarily unavailable.

## [1.5.8] - 2026-08-28

### Fixed

- Intercept target selection remains compatible with current Music Assistant player-type definitions.

## [1.5.7] - 2026-08-28

### Fixed

- Audio-client playback now distinguishes a completed stream from a physical pause, allowing
  Music Assistant queues to advance normally at the end of a track.
- Audio-client playback now waits for the previous source to stop before accepting a matching
  title as confirmation, preventing same-titled consecutive tracks from being misidentified.
- Borrowed Yandex Music credentials now retry only while the linked provider is still loading;
  transient Yandex Passport failures are returned for normal Music Assistant retry handling.
- Capture-only audio inputs are excluded from the intercept target selector, preventing selection
  of devices that cannot play a redirected track.

## [1.5.6] - 2026-08-12

### Fixed

- Provider releases now pass upstream Music Assistant validation when standalone-only
  development files are not included in the synchronized package.

## [1.5.5] - 2026-08-12

### Fixed

- Yandex Station can again borrow authentication from Yandex Music instances created by
  the guided setup flow. Borrowed credentials are read from encrypted setup data while
  retaining compatibility with legacy config storage.
- Development metadata now consistently installs `ya-passport-auth[ma]==1.8.0` and
  `segno==1.6.6`; standalone setup safely recovers an empty invalid MA checkout, and the
  Docker test environment uses host networking for LAN discovery and stream access.
- Current Yandex Station firmware now receives Music Assistant streams through the
  advertised `audio_play` client instead of ignoring the legacy URL and starting Yandex
  Radio; older firmware retains the `radio_play` fallback.
- Track handoffs no longer treat a stale `playing=True` update from the previous source
  as confirmation of the new stream, preventing startup from being reported as a
  physical pause.

## [1.5.4] - 2026-08-11

### Fixed

- Upstream synchronization now recognizes the guided setup-flow port while preserving compatibility with Music Assistant versions that do not expose the announcement-duration resolver.

## [1.5.3] - 2026-08-11

### Changed

- Initial setup now uses Music Assistant's guided flow for choosing a linked Yandex Music account or signing in with a device code, QR code, or browser cookies.

## [1.5.2] - 2026-08-11

### Fixed

- Announcements now use the duration of the generated audio stream, so they start promptly and are not cut off when the incoming media metadata has no reliable duration.

## [1.5.1] - 2026-07-13

### Changed

- The shared authentication texts (login buttons, "Remember session", the device-code login page) now reference Music Assistant's common translation catalog instead of carrying local copies — translations arrive once for all yandex providers. The page title keeps its provider-specific wording; visible English texts are unchanged.

## [1.4.26] - 2026-07-09

### Added

- **Yandex account source**: the provider can now borrow the Yandex account of a configured Yandex Music provider instead of running its own login — one sign-in, one token family for the whole household. Pick the source in the provider settings; "Use own credentials" remains the default and behaves exactly as before. When borrowing, the provider reads the linked account tokens without ever writing or rotating them (Yandex Music stays in charge), the provider-local login buttons are hidden, and a Yandex Music instance that has not started yet is treated as a temporary condition with automatic retry.

## [1.4.25] - 2026-07-09

### Added

- The device-code login page is fully modernized via the shared `ya-passport-auth[ma]` layer: Russian/English localization through Music Assistant's translation pipeline, dark-theme support, tap-to-copy code that works on plain-HTTP LAN deployments, an honest countdown of the code's remaining lifetime, and clear terminal states explaining why a login failed (expired / denied / error).

### Changed

- The login dialog now responds the moment the outcome is known instead of pausing for a grace period; the login page keeps polling in the background and closes itself.
- Login flows, the silent credential-refresh cascade and token maintenance now come from the shared `ya-passport-auth[ma]` layer used by all Music Assistant yandex providers — one implementation to receive fixes.
- Transient Yandex Passport failures (network, rate limiting) now consistently surface as "temporarily unavailable" in every path — including interactive logins and token validation — so stored credentials survive hiccups; a silent refresh only clears credentials when Yandex explicitly rejects them.

## [1.4.24] - 2026-07-09

### Changed

- Provider and player settings texts (labels, descriptions, action buttons) are now served through Music Assistant's translation system, so the settings UI can be localized. The "Reset authentication" action reuses the shared server-wide strings.

### Fixed

- Intercept target dropdown stored player display names instead of player ids after a Music Assistant models update, which broke target selection (surfaced by upstream MA PR #3605 CI).

## [1.4.23] - 2026-05-09

### Changed

- Rewrote three Google-style docstrings (`refresh_music_token`, `refresh_credentials_via_passport`, `_init_session`) to Sphinx-style `:param:` / `:returns:` / `:raises:` per the upstream music-assistant/server CLAUDE.md docstring rule.

## [1.4.22] - 2026-05-07

### Fixed
- **Avoid mypy `[unreachable]` in `test_devices_cache_is_per_instance`** (upstream MA PR #3605 CI): the prior `assert q1.devices is None` narrowed the attribute type to `None` permanently — mypy can't see that `await q1.get_devices()` mutates it, so the subsequent `q1.devices[0]` access was treated as unreachable. Reordered: populate q1 first, then capture the post-state via a local variable to avoid type narrowing on the attribute access chain.

## [1.4.21] - 2026-05-07

### Fixed
- **`YandexQuasar.devices` is now a per-instance attribute** (upstream MA PR #3605, Copilot): the cached bulk device list was previously declared at the class level (`devices: list[dict] | None = None`). The current `None` default isn't a sharing risk on its own, but it's a recurring footgun pattern — any future change to a mutable default (or in-place mutation by a caller) would silently leak state across instances. Moved into `__init__` so multiple `YandexQuasar` instances (across reload cycles or parallel tests) each carry their own cache. New regression test `test_devices_cache_is_per_instance` pins the contract.

## [1.4.20] - 2026-05-05

### Fixed
- **Removed dead `cookie` persistence surface from `YandexSession`** (upstream MA PR #3605, Copilot): the constructor accepted a base64-encoded `cookie` argument and the class exposed a `cookie` property to serialise the cookie jar, but the provider never persisted to or restored from any config key — the surface was unused and could mislead future maintainers into thinking cookie state survived restarts. Removed the constructor argument, the property, the `CONF_COOKIE` constant, and now-unused imports (`base64`, `json`, `yarl`). Cookie-based authentication still works (it goes through the `CONF_COOKIES` action input flow which is unrelated to the session-side persistence).
- **Removed dead `load_device_config` enrichment loop in `discover_players`** (upstream MA PR #3605, Copilot): `YandexQuasar.get_speakers()` already filters the bulk device list to only entries that carry `quasar_info`, so the post-fetch `if "quasar_info" not in speaker: await load_device_config(speaker)` branch was unreachable. `load_device_config` itself remains available as a public method for callers that bypass the filter.
- **`tests/test_quasar.py` docstring no longer pins a specific version** (upstream MA PR #3605, Copilot): the module docstring referenced "v1.4.18" while the upstream PR description references a different sync version. Reworded to describe the contract without a version anchor so the docstring stays accurate as upstream tracks rolling-version syncs from the source repo.

## [1.4.19] - 2026-05-05

### Fixed
- **`tests/test_quasar.py` annotates `device` as `dict[str, Any]`** (upstream MA PR #3605 CI): mypy strict mode flagged `[comparison-overlap]` on `device["quasar_info"] == {...}` because `device = {"id": "..."}` was inferred as `dict[str, str]`. Widened the annotation so the equality check is type-valid.

## [1.4.18] - 2026-05-05

### Fixed
- **Quasar HTTP responses are now released back to the connector pool** (upstream MA PR #3605, Copilot, ×3): `get_devices`, `load_device_config` and `get_local_speakers` previously did `r = await self.session.get(...); resp = await r.json()` without releasing `r`. Wrapped each in `async with await self.session.get(...) as r:` so the connector slot returns to aiohttp's pool when the body is fully read. Without this, repeated discovery retries (or other long-lived providers calling here) could exhaust the connection pool over time. New `tests/test_quasar.py` validates the context-manager protocol is exercised on every endpoint.
- **`glagol.send()` results are now validated via `_raise_if_failed`** (upstream MA PR #3605, Copilot, ×4): `YandexGlagol.send()` reports transport failures via `{"error": ...}` instead of raising — so the previous bare `try/except` blocks around the alice-active unmute, alice-idle re-mute, intercept-handoff mute, and `_restore_station_volume` could silently mark `_station_muted_by_intercept = True` while the device was still actually muted (or vice-versa), leaving session state inconsistent with the device. Each call now captures the result, runs it through `_raise_if_failed`, and only mutates state on confirmed success. `_restore_station_volume` failures now log at WARNING (not DEBUG) since a stuck-muted Station is user-visible. Four new tests pin the contract.
- **`CONF_INTERCEPT_ENABLED` description matches the actual behaviour** (upstream MA PR #3605, Copilot): the description still said "stop the Station" from before the v1.4.14 continuous-playback rework. Updated to "silence the Station (setVolume 0; the Station keeps playing its own queue in the background…)" so users aren't misled at config time.

## [1.4.17] - 2026-05-05

### Fixed
- **Target audio no longer stutters every ~5 seconds during continuous-mode intercept** (live-station bug report): Glagol emits `playerState` ~1Hz with the same `id` for the *entire* track duration (3-5min). The 5-second failure-debounce we kept from one-shot intercept expired mid-track, and every subsequent tick fired a fresh `play_media(REPLACE)` on the target — manifesting as repeated `StreamEnd`/`StreamStart` cycles and audible stuttering in the live MA logs. The same-track guard is now: skip the handoff if `_intercept_active=True` *regardless of time elapsed*; only apply the 5-second debounce to failed prior attempts (where `_intercept_active=False`). New regression test `test_same_track_during_active_session_is_no_op` pins down the contract.

## [1.4.16] - 2026-05-05

### Fixed
- **`setattr()` for method-assign in `test_provider_cascade` fallback tests** (upstream MA PR #3605 CI): mypy strict mode flagged 6 `[method-assign]` errors on direct `AsyncMock` assignment to provider methods (`_init_session`, `_silent_reauth`, `_create_player`). Same pattern previously applied to `test_intercept.py` — switched to `setattr(..., noqa: B010)`. Tests still green.

## [1.4.15] - 2026-05-05

### Fixed
- **`discover_players` falls back to Glagol `device_list` when Quasar fails** (upstream MA PR #3605, Copilot): the cloud `get_speakers` call uses cookie/CSRF auth while `get_local_speakers` uses Glagol/music_token auth — these are independent paths. Previously, a failing Quasar call (stale cookies, transient API issue) returned early and never tried the local list, leaving users with an empty integration even when their `music_token` was still valid and the Glagol API would have surfaced their devices. We now build a synthetic speaker list from the Glagol response (with `quasar_info` containing `device_id` + `platform`) so registration still succeeds. If both paths fail, `_discovery_done` stays `False` for MA's retry loop.

## [1.4.14] - 2026-05-04

### Changed
- **Intercept now keeps the Station playing silently in the background, enabling track-by-track continuous handoff for the whole Alice session.** Previously sent `setVolume(0)` followed by `{"command":"stop"}`. The `stop` command halts the Station's queue and stops `playerState` updates — so only one Alice-initiated track played on the target before silence, and every subsequent track required a fresh "Алиса, включи..." command. Now we send `setVolume(0)` only; the Station continues its own playlist silently and emits `playerState` ticks with each new track ID, which we forward to the target on every change. Mirrors AlexxIT/YandexStation's `sync_mute` approach.

### Added
- **Mute lifecycle around Alice activity**: when Alice transitions to LISTENING/SPEAKING during an active session, the Station is unmuted so her reply is audible; on transition back to IDLE the Station is re-muted. Covers "Алиса, что играет?" / "Алиса, погода" without bleeding native music.
- **Pause-mirror on Station `playing=False`** (gated on an established session): physical pause / "Алиса, пауза" during a session pauses the target; same-track resume re-triggers handoff via cleared debounce.
- **Volume mirror skips `vol=0` during a session**: the self-induced mute no longer silences the target. A user-initiated unmute (`vol > 0` differing from the saved baseline via Yandex app or "Алиса, громче") clears the self-mute flag and updates the saved baseline.
- **`on_unload` ends any active intercept session** so the Station's volume is restored before the integration tears down — users disabling the integration mid-session no longer leave their Station stuck at vol=0.
- **Single funnel `_end_intercept_session` for session-end side effects** (volume restore + flag reset). Reduces the previous handful of inline cleanup paths to one consistent helper.

### Fixed
- **Volume restore deferred to session end** instead of after every handoff. Previously every handoff scheduled a background `setVolume(saved)` task that raced the next handoff's mute, leaving timing-dependent audio leaks. The restore now fires once, in `_end_intercept_session`.
- **Re-mute conditional on `_station_muted_by_intercept`** so back-to-back track handoffs don't spam the WS with redundant `setVolume(0)` commands. Re-mute still fires after an alice-active unmute so the next handoff re-silences the Station.
- **`_handle_intercept_tick` now receives `prev_alice_state` via parameter** (PR #57, Copilot): `_on_glagol_update` overwrites `self._prev_alice_state` with the current `aliceState` *before* scheduling the tick via `mass.create_task` — so the tick used to read the post-assignment value, making the `LISTENING/SPEAKING → IDLE` edge re-mute branch dead code in production (passing only in tests that manually preset the field). The dispatcher now snapshots the field before assignment and threads it in.
- **`playing=False` during a session ends the session** (PR #57, Copilot): previously kept `_intercept_active=True` and only cleared debounce, which left the Station stuck at `vol=0` indefinitely on end-of-queue or any `playing=False` not followed by a same-track resume. We can't reliably distinguish "transient pause" from "queue ended" in a single event, so always end the session — accepting ~one WS round-trip of native audio leak on quick resume (matches v1.4.7 baseline).

## [1.4.13] - 2026-05-04

### Changed
- **Surface intercept settings out of "advanced"**: dropped `advanced=True` from `CONF_INTERCEPT_FEATURE_ENABLED` (provider-level master switch) and from the per-player `CONF_INTERCEPT_ENABLED` / `CONF_INTERCEPT_TARGET`. Hiding them in the advanced section made the feature hard to discover for users who explicitly want to configure it. They remain `default_value=False` and labeled "Experimental:" so the opt-in nature is clear at the top level too.

## [1.4.12] - 2026-05-04

### Fixed
- **`CONF_INTERCEPT_TARGET` description matches the actual filter** (upstream MA PR #3605, Copilot): the dropdown's description still read "Lists every player that supports play_media" from before the v1.4.11 filter relaxation. Updated to "Lists every registered player except this Station" so users aren't misled when picking a target. The mirror-helpers caveat ("pause / volume_set / seek mirrors gracefully no-op on players that don't support them") is preserved.

## [1.4.11] - 2026-05-04

### Fixed
- **Intercept target dropdown was still hiding many legitimate players.** v1.4.7 relaxed the filter from "PLAY_MEDIA + PAUSE + VOLUME_SET + SEEK" to just `PLAY_MEDIA`, but in practice that still hid AirPlay / DLNA / BT-bridge players that don't advertise `PLAY_MEDIA` even though queue-routed playback works for them. Intercept dispatches via `mass.player_queues.play_media(queue_id=...)` which routes through the per-player queue, so any registered player is a valid target — feature filtering at the picker only ends up hiding usable targets. The dropdown now lists every registered player except the Station itself, sorted alphabetically by display name. Mirror helpers (volume / pause / seek) already catch `UnsupportedFeaturedException` and gracefully no-op when the target lacks them.

## [1.4.10] - 2026-05-04

### Security
- **Glagol `send()` no longer logs full outbound payloads at DEBUG** (upstream MA PR #3605, Copilot): the previous `=> local | %s` line dumped the whole `payload` dict, which for `externalCommandBypass` includes the base64-encoded JSON containing `streamUrl`. MA stream URLs embed session IDs / tokens; logging them at DEBUG would leak credentials into log files. The line now logs only the command name and the names (not values) of accompanying keys: `=> local | radio_play (extras: ['data'])`.

## [1.4.9] - 2026-05-04

### Fixed
- **Mirror functions actually no-op on unsupported targets** (upstream MA PR #3605, Copilot): the v1.4.7 dropdown change documented that `pause / volume / seek` "gracefully no-op" when the target lacks support, but `_maybe_mirror_volume` and `_maybe_mirror_seek` called `mass.players.cmd_volume_set` / `cmd_seek` unguarded — and MA raises `UnsupportedFeaturedException` for those, which would crash the background intercept task on every WS tick. Both helpers now catch `UnsupportedFeaturedException` and log at DEBUG. (`_pause_target` was already wrapped in `try/except` so it was unaffected.)

## [1.4.8] - 2026-05-04

### Changed
- **Mute the Station before the intercept stop to mask the brief native-playback blip.** When intercept handoff fires, the Station has already started playing the track Alice asked for (we react to the Glagol `playing=True` notification, which arrives after audio output begins). The user previously heard a short burst of native audio between Alice's command and our `stop` command arriving over the WebSocket. We now send `setVolume(0)` immediately before the `stop` so the Station goes silent as fast as the WS round-trip allows. Saved volume is restored in the background after the target handoff completes (and on handoff failure) so the next non-intercepted native playback isn't muted.

## [1.4.7] - 2026-05-04

### Fixed
- **Intercept target dropdown was empty in many real-world setups**: the previous filter required `PLAY_MEDIA + PAUSE + VOLUME_SET + SEEK` simultaneously, which excluded common players (some Chromecasts and DLNA receivers don't expose `SEEK`; some media renderers don't expose `VOLUME_SET`). The dropdown now lists every player that supports `PLAY_MEDIA` (the only essential capability) and includes currently-unavailable players so a target can be preselected before it comes online. The mirror commands (pause / volume / seek) gracefully no-op when the target doesn't support them.

## [1.4.6] - 2026-05-04

### Fixed
- **`update_connection()` no longer triggers a duplicate `glagol.start()`** (upstream MA PR #3605, Copilot): the helper used to schedule a background reconnect, but the mDNS handler in `provider.py` also called `await async_setup()` (which itself awaits `glagol.start()`) for the not-connected branch — so a single mDNS update could trigger concurrent/duplicate reconnect attempts and potentially drop early WS updates before `update_handler` was set. The helper is now pure mutation (host/port + identifier); callers decide whether to (re)connect via `async_setup()`. For an already-connected player, Glagol's auto-reconnect loop handles a stale endpoint when it fails.
- **Removed dead `_encode_uid` / `MASK_EN` / `MASK_RU`** from `quasar.py` (upstream MA PR #3605, Copilot): unused helpers (originally for Yandex scenario-trigger UID encoding) — dropped to keep the module focused on what's actually called.
- **`_request_glagol()` error includes HTTP status** (upstream MA PR #3605, Copilot): the terminal-failure `RuntimeError` previously read just `"<url> returned error"`. Now `"<url> returned HTTP <status> (<reason>)"` so auth vs. network vs. server failures are distinguishable in logs.

## [1.4.5] - 2026-05-04

### Fixed
- **Remove dead `_intercept_self_stop_until` field** (upstream MA PR #3605, Copilot): the field was set right before `glagol.send({"command": "stop"})` to suppress mirror-pause on the resulting `playing=False`, but its only reader (the auto-end-session branch in `_handle_intercept_tick`) was removed in v1.4.0 (round 4 of the source-PR review) when the auto-end behaviour was found to break the contract that intercept survives Alice queries. With no reader, the field was just noise that made the state machine harder to reason about. Removed from `__init__`, from the lone write site, and from both test fixtures.

## [1.4.4] - 2026-05-04

### Fixed
- **Player registration race in `_create_player`** (upstream MA PR #3605, Copilot): the Glagol WS connect callback can fire `update_handler` very quickly, and the resulting `player.update_state()` would otherwise run before `mass.players.register_or_update(player)` had completed — triggering queue/state side-effects on a player the controller doesn't know about yet. Now register the player first, then start Glagol.
- **`refresh_cookies()` no longer raises on non-JSON responses** (upstream MA PR #3605, Copilot): when Yandex answered with an HTML error/redirect page (typical for stale cookies), the unconditional `await r.json()` raised `aiohttp.ContentTypeError` and broke the `_request()` 401 retry/reauth flow. Now treat any non-200 response or non-JSON body as "cookies invalid" and fall back to `login_token()`.

## [1.4.3] - 2026-05-04

### Fixed
- **Remaining mypy strict-mode errors in `test_on_glagol_update_dispatches_intercept_tick_via_create_task`** (upstream MA PR #3605 CI):
  - Use `setattr(player, "update_state", ...)` / `setattr(player, "set_current_media", ...)` to dodge `[misc] Cannot assign to final attribute`.
  - Initialise `_attr_playback_state` to `PlaybackState.IDLE` instead of `None` (matches the declared type).
  - Drop `# type: ignore[index]` from the `slow_first` / `fast` helpers in `test_concurrent_mirror_volume_serialised` — the strict-mode mypy doesn't need them and flagged them as `unused-ignore`.

## [1.4.2] - 2026-05-04

### Fixed
- **`_raise_if_failed` now also raises on non-`SUCCESS` status** (upstream MA PR #3605, Copilot): Glagol responses can carry `status: "ERROR"` (with an optional `message`) without populating an `error` key. The transport helpers (`play`, `pause`, `stop`, `next/prev_track`, `seek`, `volume_set`, `power`) all rely on `_raise_if_failed`, so a device-side rejection used to silently succeed in MA. The check now mirrors the previously inline logic in `play_media`. Bonus: `play_media` was deduplicated to call `_raise_if_failed` instead of repeating the same checks.
- **Portable coroutine introspection in `test_on_glagol_update_dispatches_intercept_tick_via_create_task`** (upstream MA PR #3605, Copilot): the test used `getattr(c, "__name__", "")` which is brittle across Python versions. Switched to `getattr(c.cr_code, "co_name", "")` which works for any coroutine object regardless of Python version.

## [1.4.1] - 2026-05-04

### Fixed
- **`tests/test_intercept.py`: silence mypy strict-mode noise from MagicMock-based tests** (upstream MA PR #3605 CI): added `# mypy: disable-error-code="attr-defined,method-assign,unreachable"` at the top of the file. The errors are intrinsic to using `MagicMock` / `AsyncMock` (assert-awaited helpers, mock reassignment) plus the `_intercept_enabled is False` branch in `test_intercept_master_switch_off` which mypy correctly proves unreachable. None affect runtime behaviour or actual type safety of the code under test.

## [1.4.0] - 2026-05-04

### Added
- **Experimental: intercept Alice playback to a target MA player.** When Alice starts music on a Yandex Station, the provider can stop the Station's native player, resolve the track via the `yandex_music` MA music provider, and start playback on a chosen target player. Volume / seek / pause / Alice-speech mirror from the Station to the target while intercept is active. Gated by two switches, both default OFF: a provider-level master toggle (`intercept_feature_enabled`) and a per-player toggle + target dropdown.

### Fixed
PR #45 review (Copilot) hardening before the feature ships:
- **Resolve before silencing the Station**: previously the stop command was sent first, so any failed lookup left the user with no audio. The Station is now muted only after a working track URI is in hand.
- **Self-stop window**: the `playing=False` produced by our own stop command no longer bounces back through pause-mirror and pauses the target we just started. The window timer is set right before `glagol.send({"command": "stop"})` rather than at tick-start, so a slow `get_item` doesn't burn most of it.
- **Alice voice activity actually pauses the target**: the original branch lived in `_handle_voice_interrupt` which is only reachable while `_external_playing=True` — meaning intercept-mode voice handling never fired. Moved into `_handle_intercept_tick`. The intercept session stays open so a follow-up Alice track resumes it; the same-track debounce is cleared so a quick same-song resume after a question triggers a fresh intercept; cmd_pause is issued once per Alice interaction rather than every WS tick; and a fresh `playerState.id` arriving in the same tick as alice activity does NOT start a new handoff over Alice's speech.
- **Serialise concurrent handoffs**: `_on_glagol_update` schedules `_handle_intercept_tick` as a background task on every WS message; two near-simultaneous `playing=True` updates could race and issue duplicate `stop`/`play_media` for the same track. `_maybe_intercept` is wrapped in an `asyncio.Lock`, stamps the debounce state up-front, and re-reads `time.time()` inside the lock so a slow handoff doesn't leave the next task with a stale timestamp that bypasses debounce.
- **Debounce failed attempts**: the 5-second debounce was only stamped after a successful handoff; missing `yandex_music` / lookup failures / no-URI tracks re-ran on every WS tick and spammed `WARNING` logs. The debounce timestamp is now updated on every attempt regardless of outcome.
- **Pre-validate target player before silencing the Station**: `_maybe_intercept` now checks `mass.players.get_player(target_id)` AND that the returned player has `available=True`, so a vanished or unavailable target doesn't trigger the stop.
- **End stale session on failed re-intercept**: when a new track fails mid-session, the previous target is paused and `_intercept_active` is cleared so seek/volume from the Station's native fallback playback don't leak to the stale target. The new track's debounce stamp is preserved so the failure isn't retried on every WS tick.
- **Clear `_intercept_active` on handoff failure**: when `play_media` raises after the Station was silenced, the active flag is cleared so mirror code stops forwarding to a target that isn't playing.
- **Clear debounce on session end**: physical-pause / end-of-queue now resets `_last_intercepted_track_id` and `_last_intercept_time` too, so a quick same-track resume isn't blocked.
- **Seek baseline anchored at play start**, not tick start — a slow handoff used to make every progress update look like a backwards seek.
- **Decoupled session vs debounce flags** in the pause helper (`_pause_target(clear_session=..., clear_debounce=...)`): callers can independently end the session or clear the debounce instead of always doing both.
- **Intercept track_id log demoted to DEBUG** — used to be INFO on every intercepted track, which would dominate the log once the format had been verified.
- **Serialise the whole intercept tick, not just `_maybe_intercept`**: the dispatcher schedules every WS message as a background task, so back-to-back updates could apply mirror operations out of order — an older `cmd_volume_set` finishing after a newer one would leave the target stale, and two near-simultaneous `LISTENING` ticks could race past `_alice_active_pause_sent` and send duplicate pauses. `_handle_intercept_tick` now holds `_intercept_lock` for the whole tick; `_maybe_intercept` is no longer self-locking (caller holds it).
- **Don't tear down the session on lingering `playing=False`**: after intercept the Station stays stopped, so every later state update arrives with `playing=False`. The previous design treated those (after the 3-second self-stop window) as user-initiated pauses, ending the session and breaking the contract that intercept survives Alice queries until the next track. The auto-end-session branch was removed; the session ends instead via the next intercepted track (success or clean failure) or provider unload.
- **`_pause_target` cleanup runs even if `cmd_pause` raises**: the state-cleanup (`_intercept_active`, debounce reset) is now in a `finally` block, so a target that went unavailable after the handoff doesn't leave the stale flags that would cause every later WS update to retry the failing path.
- **Filter intercept target dropdown by required PlayerFeatures** (PLAY_MEDIA, PAUSE, VOLUME_SET, SEEK): players that can't service the mirror commands no longer appear in the picker, so the incompatibility surfaces at config time rather than silently at runtime.
- **Honest copy in intercept config entries**: the labels now say "native Station playback" instead of "Alice playback" — the trigger is any native Yandex Music playback with a `playerState.id`, which is *typically* Alice but also fires for touch-UI starts.

## [1.3.4] - 2026-04-28

### Fixed
- **Announcements spoke the literal word "Announcement"** (upstream PR review, Copilot): `play_announcement` was reading `announcement.title` and synthesising it via Alice TTS, but MA core hard-codes that title to `"Announcement"` regardless of the original audio source — so every announcement on this provider TTS'd that one word instead of playing the requested clip. Removed the TTS branch entirely; announcements now stream the MA-hosted `announcement.uri` (which already includes the optional pre-announce chime). The dependent `_announcement_done` / `_announcement_phase` / `_check_announcement_done` machinery was dropped along with it.

### Security
- **`perform_qr_auth` session_id validation** (upstream PR review, Copilot): `session_id` was forwarded to `AuthenticationHelper`, which registers a callback route containing that value, without sanitisation. An attacker-controlled value with slashes / traversal sequences could have created an unintended route path. Now validated against the same `_SAFE_SESSION_ID_RE = ^[A-Za-z0-9_-]{1,64}$` pattern that already guarded `perform_device_auth`. Mirrored test added in `tests/test_auth.py`.

## [1.3.3] - 2026-04-28

### Fixed
- **Auth regression introduced in 1.3.2**: switching the dedicated `ClientSession` to MA's `create_clientsession()` helper broke Yandex Passport's session refresh — every `refresh_passport_cookies()` call now hit `HTTP 400 from redirect chain`, flooding logs and preventing player creation. Reverted to a bare `aiohttp.ClientSession(cookie_jar=CookieJar(quote_cookie=False))`. The exact incompatibility (custom connector / SSL context / `_default_headers` override) wasn't isolated, but the symptom was reproducible on every station and disappeared on rollback.

## [1.3.2] - 2026-04-28

### Changed
- **Player identifiers** (upstream PR review): `DeviceInfo.identifiers` now carries `IP_ADDRESS` and `UUID` (Yandex `device_id`) so MA can auto-link the player with other protocols on the same speaker. The IP identifier is refreshed in `update_connection()` when mDNS reports a new address.
- **Log levels** (upstream PR review): demoted high-frequency per-event logs to `DEBUG` — `play_media`, voice-interrupt / voice-end / physical-pause / native-player-after-voice transitions, and post-voice queue auto-resume. `INFO` is now reserved for provider-level milestones.
- **HTTP session via MA helper** (upstream PR review): the dedicated Yandex `ClientSession` is now built through `music_assistant.helpers.aiohttp_client.create_clientsession()` instead of a bare `aiohttp.ClientSession(...)`, so it picks up MA's connector pool, `MusicAssistant/<ver>` User-Agent, and `MassClientResponse`. Kept a private `CookieJar(quote_cookie=False)` because Yandex Passport rejects percent-encoded cookies (a `CookieJar` constructor-only kwarg, can't be applied to `mass.http_session`).

## [1.3.1] - 2026-04-22

### Fixed
- **Physical pause sync**: pressing pause on the Yandex Station speaker while MA was streaming via `radio_play` no longer leaves MA stuck in `PLAYING`. The player now distinguishes the startup window from real pause events (Glagol `playing=False` + `aliceState="IDLE"`) and propagates `PAUSED` to MA, arming a re-play for the next `play()`.
- **`_init_session()` concurrency race** (upstream PR review): concurrent calls from `discover_players()` and mDNS-triggered `_create_player()` could close another task's freshly created `ClientSession` in the orphan-cleanup branch. Wrapped session init in a dedicated `asyncio.Lock` so only one cascade runs at a time.

### Security
- **Glagol WS peer restriction** (upstream PR review): the Glagol WebSocket uses a self-signed device cert and therefore runs with `ssl=False`. Combined with untrusted mDNS input this allowed a spoofed record to redirect the `conversationToken` to an arbitrary host. `start()` now rejects any host that isn't in the private/link-local/loopback range.

## [1.3.0] - 2026-04-20

### 🔐 Refactored authentication (Device Flow + auto-refresh cascade)

Aligned the auth surface with `ma-provider-yandex-music`: Device Flow is now the recommended primary login method, credential refresh is silent end-to-end, and a `Remember session` toggle lets users opt out of long-lived tokens.

#### Added
- **Device Flow login** (recommended): opens a short code + verification URL on an MA-hosted page; yields the full `(x_token, music_token, refresh_token)` triple for silent auto-refresh.
- **Refresh token storage** (`CONF_REFRESH_TOKEN`) — Device-Flow accounts can silently rotate the full credential triple when `x_token` expires.
- **Remember session toggle** (`CONF_REMEMBER_SESSION`, default `True`) — when `False`, only `music_token` is persisted; no silent refresh path.
- **Credential cascade in `_init_session`**: fast path → `x_token → music_token` refresh → `refresh_token → triple` rotation → terminal clear.
- **Runtime silent re-auth** on Quasar 401/403: `_silent_reauth()` retries the failed call after rotating credentials.
- `refresh_credentials_via_passport()` helper and `perform_device_auth()` auth flow.
- New tests: `tests/test_provider_cascade.py` (12 cases) + expanded `tests/test_auth.py` Device Flow + `refresh_credentials_via_passport` scenarios.

#### Changed
- Renamed `provider/yandex_auth.py` → `provider/auth.py` and `tests/test_yandex_auth.py` → `tests/test_auth.py` for parity with `ma-provider-yandex-music`.
- Validation errors in `get_config_entries()` (missing `session_id`, empty/invalid cookies) now raise `InvalidDataError` instead of `LoginFailed`; `LoginFailed` is reserved for real Passport failures and `setup()`.
- `setup()` no longer requires `x_token` — either `music_token` or `x_token` is enough.
- `YandexSession.__init__` gained an optional `refresh_token` parameter so the cascade can rotate it in place.

#### Dependencies
- Bumped `ya-passport-auth` from `>=1.2.3` to `~=1.3.0` (Device Flow + `refresh_credentials` API).

## [1.2.0] - 2026-04-11

### 🔧 Upgrade ya-passport-auth to 1.2.0

#### Fixed
- **Quasar IoT 401 errors**: library's `refresh_passport_cookies` now follows redirect chain, setting cookies on `.yandex.ru` domain (no code changes needed)

#### Changed
- Replaced ~90 lines of custom cookie→x_token HTTP exchange with `PassportClient.login_cookies()` (~15 lines)
- Removed `_PASSPORT_CLIENT_ID`, `_PASSPORT_CLIENT_SECRET` hardcoded credentials (now in library)
- Removed `PASSPORT_API_URL` constant (no longer needed)
- Removed `aiohttp` direct import from `yandex_auth.py`
- Rewrote cookie login tests to mock `PassportClient.login_cookies()` instead of raw `aiohttp`

#### Added
- `test_login_with_cookies_auth_error_raises_login_failed` test (16 total)

---

## [1.1.0] - 2026-04-10

### 🔐 Authentication migration to `ya-passport-auth`

#### Changed
- Migrated all Yandex Passport authentication to the [`ya-passport-auth`](https://github.com/trudenboy/ya-passport-auth) library
- QR code auth, music token refresh, device token, cookie refresh — all delegated to `PassportClient`
- Tokens wrapped in `SecretStr` throughout the codebase for secret hygiene
- `YandexSession` now accepts a shared `PassportClient` instance (shared aiohttp session + cookie jar)
- `YandexGlagol` uses `PassportClient.get_glagol_device_token()` instead of direct HTTP calls
- Removed 4 hardcoded constants (`GLAGOL_TOKEN_URL`, `MUSIC_TOKEN_URL`, `MUSIC_CLIENT_ID`, `MUSIC_CLIENT_SECRET`) — now in the library
- Cookie domain normalization for browser-exported JSON cookies
- Proper `content_type` validation and `JSONDecodeError` handling in cookie auth

#### Added
- 13 unit tests for all auth functions (`test_yandex_auth.py`)
- Comprehensive MA module stubs in `conftest.py` for isolated testing

---

## [1.0.0] - 2026-04-07

### 🎉 First stable release

#### Core
- Local playback via Glagol WebSocket `externalCommandBypass` / `radio_play`
- Auto-discovery via mDNS (`_yandexio._tcp.local.`)
- Cloud discovery fallback via Quasar IoT API + Glagol device_list API
- Real-time state updates from Glagol WebSocket

#### Authentication
- QR code authentication (scan with Yandex app)
- Cookies-based authentication (advanced fallback)
- Automatic token refresh (x_token → music_token → device_token)

#### Transport Controls
- Play / Pause / Stop / Resume
- Next / Previous track
- Seek (rewind)
- Volume set / mute
- Power on/off via Yandex scenarios

#### Playback
- FLAC lossless streaming with forced Content-Length
- Track info display (title, artist, cover, duration)
- Automatic track transitions on queue advancement
- Pause via radio_play with unreachable URL (fully local, no cloud)
- Resume via MA queue replay

#### Announcements
- Native TTS via Alice's voice (repeat_phrase)
- Audio announcement fallback via stream URL

#### Voice Control (Experimental, off by default)
- Detect Alice activation during bypass playback
- Auto-resume after informational queries (weather, etc.)
- Auto-resume after volume adjustments
- Stay paused on control commands (стоп, пауза)
- Accept native playback when Alice starts her own music

---

## [0.1.1] - 2026-04-07

- fix: remove duplicate type annotation for _auth_payload (mypy no-redef) (`a11e504`)
- fix: add --frozen to uv run in pre-commit to prevent uv.lock modification in CI (`27e7f4f`)
- fix: add changelog marker for release workflow (`0000d88`)

---

## [0.1.2] - 2026-04-07

- chore: update changelog for v0.1.1 [skip ci] (`8826bda`)

---

## [0.1.3] - 2026-04-07

- chore: set provider stage to alpha (`bff1236`)
- feat(auth): add cookies-based authentication as advanced fallback (`1ee1f42`)
- refactor: extract auth into yandex_auth.py module (`25cb48c`)
- chore: update changelog for v0.1.2 [skip ci] (`967490b`)

---

## [0.2.0] - 2026-04-07

- feat(player): add native TTS announcements via Alice voice (`2e6a806`)
- chore: update changelog for v0.1.3 [skip ci] (`0e47cfb`)

---

## [0.3.0] - 2026-04-07

- feat(player): add power control and update_form helper (`a5dc2c0`)
- chore: update changelog for v0.2.0 [skip ci] (`f2a9246`)

---

## [1.0.0] - 2026-04-07

- fix(player): import ConfigEntryType from enums for mypy (`c57d39f`)
- refactor(player): extract voice control methods, fix E402 import order (`d21da16`)
- style: apply ruff formatter (`6743a48`)
- fix: resolve ruff lint errors (line length, duplicate imports) (`7e62bb3`)
- chore: update documentation URL to music-assistant.io (`d1b2a41`)
- chore: add Alice gradient icon as provider icon (`b68da33`)
- chore: prepare v1.0.0 release — stage beta, updated README and CHANGELOG (`6c3ada3`)
- fix(player): smart voice control — distinguish commands from queries (`1ddc25b`)
- feat(player): add experimental voice control toggle (off by default) (`067351f`)
- feat(player): detect voice commands during bypass playback (`d568c7f`)
- fix(player): show correct track info during bypass playback (`eb19f80`)
- fix(player): use local radio_play for bypass pause instead of cloud sendText (`afe6bd3`)
- fix(player): implement pause/resume for externalCommandBypass playback (`39f649c`)
- fix(player): use forced_content_length HTTP profile for playback (`cd4baa1`)
- chore: update changelog for v0.3.0 [skip ci] (`fccb5cd`)

---

## [1.1.0] - 2026-04-10

- chore: bump version to 1.1.0, update changelog (`a13786f`)
- refactor(auth): migrate to ya-passport-auth library (#19) (`ae443f9`)
- chore: sync workflow wrappers from ma-provider-tools (#17) (`cac6963`)
- chore: sync workflow wrappers from ma-provider-tools (#15) (`237c322`)
- chore: sync workflow wrappers from ma-provider-tools (#13) (`57bac90`)
- chore: sync workflow wrappers from ma-provider-tools (#11) (`8ebd65f`)
- chore: sync workflow wrappers from ma-provider-tools (#8) (`01a5f7f`)
- chore: add VERSION file (0.1.2) (`18f5215`)
- chore: sync workflow wrappers from ma-provider-tools (#6) (`32c138a`)

---

## [1.2.1] - 2026-04-16

- Bump version from 1.2.0 to 1.2.1 (`b05e71d`)
- chore: sync workflow wrappers from ma-provider-tools (#32) (`74e649c`)
- fix: surface errors in power() and handle empty cookie domain on restore (`a4546c7`)
- style: auto-fix ruff (`949f8d6`)
- fix(player): raise on failed Glagol sends and fix audio announcement wait (`5b5da85`)
- chore: sync workflow wrappers from ma-provider-tools (#30) (`c40e82d`)
- style: auto-fix ruff (`305d35c`)
- chore: sync workflow wrappers from ma-provider-tools (#27) (`59e8be7`)
- style: auto-fix ruff (`c8973a6`)
- fix(glagol): move class attributes to instance attributes (`60d7c56`)
- style: auto-fix ruff (`b17c946`)
- fix(session): strip leading dot from cookie domain in serialization (`c0d0492`)
- fix(auth): remove unnecessary type: ignore comment (`214f8d0`)
- style: auto-fix ruff (`de305df`)
- fix(auth): add type: ignore for mypy compat with older ya-passport-auth (`8f41a3a`)
- style: auto-fix ruff (`88c1dcf`)
- fix(player): block play_announcement until playback finishes (`94f36f8`)
- chore(deps): bump ya-passport-auth to 1.2.3 (`543a6df`)
- fix(provider): disable cookie quoting for Yandex compatibility (`bfc02f6`)
- fix(session): delegate login_token() back to ya-passport-auth 1.2.2 (`3a05750`)
- fix(session): pass track_id as query param, not header (`a99f900`)
- fix(session): use library refresh_passport_cookies (ya-passport-auth 1.2.1) (`f6f2a2a`)

---

## [1.3.2] - 2026-04-28

- test: patch create_clientsession in cascade tests (`b13f12e`)
- style: auto-fix ruff (`c46a231`)
- fix: address upstream PR #3605 review (Marvin) (`e869697`)
- style: auto-fix ruff (`621112e`)
- style: auto-fix ruff (`c13bfd2`)
- test: appease upstream mypy on test_provider_cascade.py (`d14e5e0`)
- style: auto-fix ruff (`a4febf3`)
- fix: address upstream PR #3605 Copilot review (`454f215`)
- style: auto-fix ruff (`2456b83`)

---

## [1.3.3] - 2026-04-28

- fix: revert create_clientsession switch — Passport refresh 400s (`3ed2795`)
- Update ya-passport-auth requirement version (`858ce0d`)
- chore: update changelog for v1.3.2 [skip ci] (`e74d309`)

---

## [1.3.4] - 2026-04-28

- fix: address upstream PR #3605 review (Copilot) (`dfd3282`)
- docs: drop the "MAC not surfaced" caveat (`bf7f786`)
- chore: update changelog for v1.3.3 [skip ci] (`a0e5bd1`)

---

## [1.4.1] - 2026-05-04

- chore: bump version to 1.4.1 — mypy pragma for upstream CI (`36b981f`)
- test: silence mypy strict-mode noise in test_intercept (`a34183c`)
- style: auto-fix ruff (`52716fd`)

---

## [1.4.3] - 2026-05-04

- fix: residual mypy strict-mode errors in upstream PR #3605 CI (`c25a600`)
- style: auto-fix ruff (`bb1fe3f`)

---

## [1.4.4] - 2026-05-04

- fix: address upstream PR #3605 review (Copilot) (`e36c6d6`)
- chore: update changelog for v1.4.3 [skip ci] (`89cfc52`)

---

## [1.4.6] - 2026-05-04

- fix: address upstream PR #3605 review (Copilot) (`7305cf3`)
- style: auto-fix ruff (`396674f`)

---

## [1.4.7] - 2026-05-04

- style: codespell — fix preselect spelling (`2a5382a`)
- fix: intercept target dropdown was empty in real setups (`3fd292a`)
- chore: update changelog for v1.4.6 [skip ci] (`dc9e636`)

---

## [1.4.8] - 2026-05-04

- style: codespell — rephrase auto-changelog entry (`03a04fe`)
- style: auto-fix ruff (`3eaf7c7`)
- fix: mute Station before intercept stop to mask native-playback blip (`6730c5f`)
- chore: update changelog for v1.4.7 [skip ci] (`8cf195a`)

---

## [1.4.10] - 2026-05-04

- fix(security): redact Glagol send() debug log (`3c531df`)
- style: auto-fix ruff (`7b29f6d`)

---

## [1.4.12] - 2026-05-04

- chore: bump VERSION to 1.4.12 to sync description fix to upstream (`f6efc93`)
- fix: align CONF_INTERCEPT_TARGET description with actual filter (`19e75bb`)
- style: auto-fix ruff (`633401b`)

---

## [1.4.13] - 2026-05-04

- feat: surface intercept settings out of "advanced" section (`b787972`)
- chore: update changelog for v1.4.12 [skip ci] (`e61b20b`)

---

## [1.4.16] - 2026-05-05

- chore: bump VERSION to 1.4.16 to push setattr test fix to upstream (`22bf95b`)
- fix: setattr() for method-assign in test_provider_cascade fallback tests (`a01f085`)
- style: auto-fix ruff (`b282fcd`)

---

## [1.4.17] - 2026-05-05

- fix: same-track no-op during active intercept session (`6c95228`)
- chore: update changelog for v1.4.16 [skip ci] (`c6813f1`)

---

## [1.4.19] - 2026-05-05

- chore: bump VERSION to 1.4.19 to push mypy fix to upstream (`bb140a1`)
- fix: annotate device dict in test_quasar to satisfy mypy strict (`aa3fb9d`)
- style: auto-fix ruff (`e387707`)

---

## [1.4.22] - 2026-05-07

- chore: bump VERSION to 1.4.22 to push mypy fix to upstream (`b8097fe`)
- fix: avoid mypy [unreachable] in test_devices_cache_is_per_instance (`7321e93`)
- style: auto-fix ruff (`704a741`)

---

## [1.4.23] - 2026-05-09

- fix: rewrite 3 Google-style docstrings to Sphinx style (#70) (`e5624c9`)
- chore: sync workflow wrappers from ma-provider-tools (#69) (`ac489f7`)
- style: auto-fix ruff (`5cc1308`)
- chore: sync workflow wrappers from ma-provider-tools (#68) (`47866e3`)
- chore: sync workflow wrappers from ma-provider-tools (#67) (`e42abc9`)
- chore: update changelog for v1.4.22 [skip ci] (`b0edf30`)

---

## [1.5.0] - 2026-07-09

- Bump version from 1.4.23 to 1.5.0 (`8f9540e`)
- refactor(auth): adopt the shared ya_passport_auth.ma layer (#97) (`9a22342`)
- style: auto-fix ruff (`c6a7b81`)
- chore: sync workflow wrappers from ma-provider-tools (#99) (`520c677`)
- chore: sync workflow wrappers from ma-provider-tools (#93) (`9a6904b`)
- chore(deps): bump ya-passport-auth to 1.5.0 (#92) (`ffd18d0`)
- style: auto-fix ruff (`6834374`)
- fix: address final upstream review round on MA PR #3605 (#91) (`e9f3af7`)
- style: auto-fix ruff (`5b456f1`)
- chore: sync workflow wrappers from ma-provider-tools (#88) (`7e965f8`)
- style: auto-fix ruff (`7ef2848`)
- style: auto-fix ruff (`890c2cd`)
- style: auto-fix ruff (`398693b`)
- chore: sync workflow wrappers from ma-provider-tools (#86) (`224551e`)
- style: auto-fix ruff (`c676972`)
- style: auto-fix ruff (`83201b2`)
- style: auto-fix ruff (`ea80a79`)
- style: auto-fix ruff (`20122f8`)
- chore: sync workflow wrappers from ma-provider-tools (#83) (`491579b`)
- chore: sync workflow wrappers from ma-provider-tools (#82) (`9d4cc92`)
- chore: sync workflow wrappers from ma-provider-tools (#81) (`5202a70`)
- style: auto-fix ruff (`9fc247f`)
- Update ya-passport-auth requirement to version 1.4.1 (`516d448`)
- style: auto-fix ruff (`e3740ef`)
- chore: sync workflow wrappers from ma-provider-tools (#80) (`52d0a73`)
- style: auto-fix ruff (`01d61e3`)
- chore: sync workflow wrappers from ma-provider-tools (#77) (`79149e3`)
- chore: sync workflow wrappers from ma-provider-tools (#76) (`8f4525b`)
- chore: sync workflow wrappers from ma-provider-tools (#75) (`3d7307b`)
- chore: sync workflow wrappers from ma-provider-tools (#74) (`76a40a3`)
- chore: sync workflow wrappers from ma-provider-tools (#73) (`b1b760b`)
- chore: sync workflow wrappers from ma-provider-tools (#71) (`7ff3519`)
- style: auto-fix ruff (`9945b23`)
- chore: update changelog for v1.4.23 [skip ci] (`d033fe2`)

---

<!-- changelog entries will be added here by release workflow -->

## [0.0.1] - 2026-04-06

### Added
- Initial project structure
- Provider skeleton: `__init__.py`, `manifest.json`, `constants.py`
- Yandex Session authentication module (adapted from AlexxIT/YandexStation)
- Yandex Glagol WebSocket client for local device control
- Yandex Quasar cloud API client for device discovery
- `YandexStationProvider(PlayerProvider)` with mDNS discovery
- `YandexStationPlayer(Player)` with play/pause/stop/seek/volume/next/prev
- Protobuf utility for `externalCommandBypass` encoding
- Reverse-synced upstream PR #6904 (WIP)
- Reverse-synced upstream PR #8980 (WIP)
