# Vitrine + Pixie Download Manager

Liquid Glass Spotify with **Pixie Download Manager**. Based on [Vitrine](https://github.com/My-Name-Is-Jeff/vitrine), with native offline downloads and a download manager.

**Pixie Manager: v1.4** · **Spotify version: 9.2.6** · **Vitrine: 1.0.0-beta.18** · **Maintainer: [Glongq](https://github.com/Glongq)** (fork maintained by [tiagojorge345-spec](https://github.com/tiagojorge345-spec))

## Downloads and updates

**[Download Spotify 9.1.90 + Pixie Manager — Telegram post](https://t.me/glongqforks/22)**

Download the IPA from the linked post. Updates and release announcements: [@glongqforks](https://t.me/glongqforks). This repository contains source code and patches; no IPA files are hosted here. GitHub's “Source code” archives are not installable apps.

**Jailbreak packages:** [rootless / rootful DEBs](https://github.com/Glongq/Vitrine-Pixie/releases/tag/pixie-9.1.90-jailbreak-1). These remain the previous release and have not been rebuilt from v1.4 sources.

**Regular IPA version: tested through LiveContainer and SideStore.**

**Jailbreak version: NOT TESTED on a jailbroken device.**

## Pixie

<p align="left">
  <img src="Images/pixie-manager.gif" width="200" alt="Pixie Manager downloading artist releases">
</p>

- Native offline downloads for tracks, albums and playlists.
- Download the album of the currently playing track from the manager.
- **Vitrine settings → Pixie Download Manager**: current-track actions, with download status inside **Audio diagnostics** and one **Send log** action for JSON diagnostic export.
- Offline-device management lists offline-enabled registrations, marks the exact current entry with **(current)** beside its name, and offers a native **Remove** swipe action.
- English interface.
- Redesigned album controls, plus playlist and mix headers where Spotify supplies both Add and Download: Play on the right, separate glass controls on the left, horizontal scrolling when needed.
- Diagnostics can be switched off. WAV capture and its implementation have been removed.

Music stays in **Spotify's offline storage**, for playback inside Spotify. Downloaded tracks can also be exported as ordinary audio files (M4A by default, Ogg optional) from the **Downloaded tracks** manager or the native share menu.

See [CHANGELOG.md](CHANGELOG.md) for source updates.

## Compatibility

The Pixie extension targets Spotify **9.2.6** (build `920602785`), ARM64 UUID `e6a02ac3684837989354259cb0f381e9`, with Vitrine **1.0.0-beta.18** as the base. The builder checks the executable UUID and instruction bytes.

Ported and verified against the 9.2.6 executable: the quota setter, the key-request window and call site, the native key provider, the mapping, the `_dlsym` stub binding, and the AudioUnit import redirection. Not yet relocated: the exact offline-manager vtable, the render callback, and the success/failure trace boundaries. Those exact-address checks are compiled out for this target instead of being guessed; the surrounding structural checks stay in place. Exporting downloaded tracks to files is disabled for this target until its native boundary chain is ported; native downloads, the download manager and settings remain available.

Native downloads and album controls were checked on an iPhone 15 Pro Max, iOS 27.0.1, using LiveContainer. Vitrine's Liquid Glass redesign requires iOS 26 or later. Long-term offline licence renewal has not been verified.

## Latest update — Vitrine beta 16 + Pixie Manager v1.4

- Export downloaded tracks to files: M4A (default) or Ogg
- Share audio files straight from the Spotify share menu
- Downloaded tracks manager: browse by artist and release, select, export or delete
- Faster artist downloads

The jailbreak DEBs linked above remain the **previous release**. They have not been rebuilt from these sources. See [CHANGELOG.md](CHANGELOG.md).

## Source and build

This is a compact source overlay: Pixie sources plus the changes to Vitrine, rather than a copy of its entire repository or Git history.

See [BUILD.md](BUILD.md) for the pinned upstream revision, patch application and build commands. The [integration map](NativeDownloads/docs/INTEGRATION-MAP.md) describes the module layout. [SOURCE.md](SOURCE.md) records authorship, scope and source hashes.

## Credits

A fork of **[My-Name-Is-Jeff/vitrine](https://github.com/My-Name-Is-Jeff/vitrine)**, itself based on [spoti.pw](https://github.com/skopevoj/spoti.pw). Vitrine and its contributors retain credit for the base tweak and redesign.

Pixie development, integration and builds: OpenAI Codex under Glongq's direction. Device testing and feedback: Glongq. The earlier download-manager work is available in [Glongq/EeveeSpotifyReincarnated](https://github.com/Glongq/EeveeSpotifyReincarnated).

[GPL-3.0](LICENSE). Existing source notices are retained.
