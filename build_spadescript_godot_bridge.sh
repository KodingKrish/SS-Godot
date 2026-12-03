#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="/home/root1/SpadeScriptGodot"
SS_CANONICAL="$ROOT_DIR/spadescript_src/SpadeScript/godot.ss"
MONO_SDK="$ROOT_DIR/spadescript_godot_mono_sdk"
GCPP_DIR="$MONO_SDK/third_party/godot-cpp"
GCPP_LINK="/tmp/gcpp"

TARGET_1="$SS_CANONICAL"
TARGET_2="$MONO_SDK/spadescript_lib/godot.ss"
TARGET_3="$MONO_SDK/godot_addon/addons/spadescript/lib/godot.ss"

TARGET_PLATFORM="${1:-linux}"
BUILD_TARGET="${2:-template_debug}"
BUILD_ARCH="${3:-x86_64}"
JOBS="${4:-$(nproc)}"

echo "=== [1/4] Syncing godot.ss across all targets ==="
if [[ ! -f "$SS_CANONICAL" ]]; then
    echo "ERROR: Canonical godot.ss not found at $SS_CANONICAL" >&2
    exit 1
fi

for dst in "$TARGET_2" "$TARGET_3"; do
    mkdir -p "$(dirname "$dst")"
    cp -f "$SS_CANONICAL" "$dst"
done

wc -l -c "$TARGET_1" "$TARGET_2" "$TARGET_3"
sha256sum "$TARGET_1" "$TARGET_2" "$TARGET_3"
echo "Wave headers count: $(grep -c '^// WAVE ' "$TARGET_1" || true)"

echo "=== [2/4] Creating short symlink for godot-cpp ==="
if [[ ! -d "$GCPP_DIR" ]]; then
    echo "ERROR: godot-cpp directory not found at $GCPP_DIR" >&2
    exit 1
fi
ln -sfn "$GCPP_DIR" "$GCPP_LINK"

echo "=== [3/4] Building godot-cpp ($TARGET_PLATFORM / $BUILD_TARGET / $BUILD_ARCH) ==="
scons -C "$GCPP_LINK" \
    platform="$TARGET_PLATFORM" \
    target="$BUILD_TARGET" \
    arch="$BUILD_ARCH" \
    -j"$JOBS"

echo "=== [4/4] Building SpadeScriptGodot extension (if SConstruct exists) ==="
if [[ -f "$MONO_SDK/SConstruct" ]]; then
    scons -C "$MONO_SDK" \
        platform="$TARGET_PLATFORM" \
        target="$BUILD_TARGET" \
        arch="$BUILD_ARCH" \
        -j"$JOBS"
elif [[ -f "$ROOT_DIR/SConstruct" ]]; then
    scons -C "$ROOT_DIR" \
        platform="$TARGET_PLATFORM" \
        target="$BUILD_TARGET" \
        arch="$BUILD_ARCH" \
        -j"$JOBS"
else
    echo "No root SConstruct found yet; godot-cpp archive is ready in $GCPP_DIR/bin/."
fi

echo "=== Done ==="
