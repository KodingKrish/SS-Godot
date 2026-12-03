#!/usr/bin/env bash
set -euo pipefail

SRC_DIR="/home/root1/SpadeScriptGodot/godot_ss_copies"
MERGED_OUT="/home/root1/SpadeScriptGodot/godot_ss_copies/godot_merged.ss"

TARGETS=(
    "/home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk/spadescript_lib/godot.ss"
    "/home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk/godot_addon/addons/spadescript/lib/godot.ss"
    "/home/root1/SpadeScriptGodot/spadescript_src/SpadeScript/godot.ss"
)

echo "=== [1/3] Checking if the 3 godot.ss copies are identical ==="
sha256sum "$SRC_DIR/godot_sdk.ss" "$SRC_DIR/godot_addon.ss" "$SRC_DIR/godot_src.ss"

python3 - << 'PY_EOF'
from pathlib import Path

src_dir = Path("/home/root1/SpadeScriptGodot/godot_ss_copies")
merged_out = Path("/home/root1/SpadeScriptGodot/godot_ss_copies/godot_merged.ss")

files = [
    src_dir / "godot_src.ss",
    src_dir / "godot_sdk.ss",
    src_dir / "godot_addon.ss",
]

contents = [f.read_text(encoding="utf-8") for f in files]

if contents[0] == contents[1] == contents[2]:
    print("All 3 files are identical. Writing clean single copy to godot_merged.ss...")
    merged_out.write_text(contents[0], encoding="utf-8")
else:
    print("Files differ. Merging unique lines in order while preserving structure...")
    seen = set()
    merged_lines = []
    for content in contents:
        for line in content.splitlines(keepends=True):
            if line not in seen:
                seen.add(line)
                merged_lines.append(line)
    merged_out.write_text("".join(merged_lines), encoding="utf-8")
    print(f"Merged into {merged_out} ({len(merged_lines)} unique lines).")
PY_EOF

echo "=== [2/3] Installing merged godot.ss into SpadeScript library locations ==="
for dst in "${TARGETS[@]}"; do
    mkdir -p "$(dirname "$dst")"
    cp -f "$MERGED_OUT" "$dst"
    echo "Installed -> $dst"
done

echo "=== [3/3] Verifying installed library files ==="
ls -lh "$MERGED_OUT" "${TARGETS[@]}"
sha256sum "$MERGED_OUT" "${TARGETS[@]}"
