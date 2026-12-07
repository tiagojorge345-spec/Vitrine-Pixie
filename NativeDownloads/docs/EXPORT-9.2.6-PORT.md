# Export boundary port to Spotify 9.2.6

Status: **blocked, export stays disabled** (`"audio_export": "unsupported"` in
`targets/spotify-9.2.6.json`).

The 9.2.6 executable is build `920602785`, ARM64 UUID
`e6a02ac3684837989354259cb0f381e9`. Each boundary was searched as its exact
original byte signature from the 9.1.90 chain
(`patch_export_boundaries.py`, `patch_export13.py`, `patch_media_context.py`,
`patch_media_record.py`, `patch_export15.py`).

## Located

| Boundary | 9.2.6 address | Evidence |
|---|---|---|
| CacheKey | `0x10732ab3c` | the 16-byte signature occurs exactly once |
| MediaKeyBlob | `0x1003841c4` | the 24-byte unseal caller occurs once at `0x100384224`, exactly `0x60` into the function, as in 9.1.90; its prologue matches |
| MediaRecord | `0x100384254` | `fd7b42a9` at Blob + `0x90`, as in 9.1.90 |
| MediaKeyPath | `0x104b38340` | nearest of three candidates to the key-request window `0x104b384d0` (`-0x190`; 9.1.90 was `-0x1e4`) |

## Not resolved

| Boundary | Why |
|---|---|
| StreamKey | 16-byte prologue shared by 30+ functions |
| CacheCipher | identical 16-byte prologue to MediaKeyBlob, 30+ occurrences |
| CacheCipherApple | 16-byte prologue shared by 30+ functions |
| MediaContext | `a15e4039` has two plausible candidates, `0x1054f965c` and `0x109fc2d90` |
| UnsealedMediaKey | the 12-byte guard is absent; its 8-byte and 4-byte prefixes also have zero hits, so the surrounding code changed |

## What is needed

A Spotify **9.1.90** executable (the IPA linked from the project README's
Telegram post, or any decrypted 9.1.90 IPA). Diffing the two binaries identifies
each function unambiguously and lets the whole chain be ported and verified.
Guessing the remaining addresses would silently observe the wrong boundary, so
they are not filled in.
