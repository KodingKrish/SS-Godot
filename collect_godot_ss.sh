#!/usr/bin/env bash
set -euo pipefail

DEST="/home/root1/SpadeScriptGodot/godot_ss_copies"
mkdir -p "$DEST"

cp -f /home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk/spadescript_lib/godot.ss \
      "$DEST/godot_sdk.ss"

cp -f /home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk/godot_addon/addons/spadescript/lib/godot.ss \
      "$DEST/godot_addon.ss"

cp -f /home/root1/SpadeScriptGodot/spadescript_src/SpadeScript/godot.ss \
      "$DEST/godot_src.ss"

echo "=== Copied godot.ss files into $DEST ==="
ls -lh "$DEST"
sha256sum "$DEST"/*.ss
