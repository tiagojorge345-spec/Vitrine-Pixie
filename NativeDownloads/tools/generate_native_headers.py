"""Regenerate every generated native header from the selected target profile.

TargetProfile.h and the restriction headers are pure Python. The key-mode and
trace headers assemble ARM64 templates, so this script needs macOS with Xcode's
clang (the same requirement as the IPA build).
"""
from pathlib import Path

from patch_key_request_mode import key_header
from patch_native_restrictions import guard_header, limits_header
from patch_native_trace import header as trace_header
from pixie_target import ROOT, target_header

OUTPUTS = {
    ROOT / "src/Generated/TargetProfile.h": target_header,
    ROOT / "src/Generated/NativeRestrictionsPatch.h": guard_header,
    ROOT / "src/Generated/OfflineLimits.h": limits_header,
    ROOT / "src/Generated/NativeKeyModePatch.h": key_header,
    ROOT / "src/Generated/NativeTracePatch.h": trace_header,
}


def main():
    changed = []
    for path, generate in OUTPUTS.items():
        value = generate()
        if not path.is_file() or path.read_text() != value:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(value)
            changed.append(path.name)
    print("updated: " + (", ".join(changed) if changed else "nothing"))


if __name__ == "__main__":
    main()
