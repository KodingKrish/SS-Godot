#!/usr/bin/env bash
set -euo pipefail

ROOT="/home/root1/SpadeScriptGodot"
SDK_DIR="$ROOT/spadescript_godot_mono_sdk"
ADDON_DIR="$SDK_DIR/godot_addon/addons/spadescript"
BIN_DIR="$ADDON_DIR/bin"
GCPP_DIR="$SDK_DIR/third_party/godot-cpp"
ARCHIVE_NAME="libgodot-cpp.linux.template_debug.x86_64.a"

echo "=== [1/4] Locating godot-cpp static archive ==="
ARCHIVE_PATH=""
for candidate in \
    "$GCPP_DIR/bin/$ARCHIVE_NAME" \
    "/tmp/gcpp/bin/$ARCHIVE_NAME" \
    "$ROOT/third_party/godot-cpp/bin/$ARCHIVE_NAME"
do
    if [[ -f "$candidate" ]]; then
        ARCHIVE_PATH="$candidate"
        break
    fi
done

if [[ -z "$ARCHIVE_PATH" ]]; then
    ARCHIVE_PATH="$(find "$ROOT" /tmp/gcpp -name "$ARCHIVE_NAME" 2>/dev/null | head -n 1 || true)"
fi

if [[ -z "$ARCHIVE_PATH" ]]; then
    echo "ERROR: Could not find $ARCHIVE_NAME"
    exit 1
fi
echo "Found archive: $ARCHIVE_PATH"

mkdir -p "$GCPP_DIR/bin" "$BIN_DIR"
if [[ "$ARCHIVE_PATH" != "$GCPP_DIR/bin/$ARCHIVE_NAME" ]]; then
    cp -f "$ARCHIVE_PATH" "$GCPP_DIR/bin/$ARCHIVE_NAME"
    echo "Copied archive to $GCPP_DIR/bin/$ARCHIVE_NAME"
fi

echo "=== [2/4] Writing root SConstruct for GDExtension shared library ==="
cat << 'SCONS_EOF' > "$ROOT/SConstruct"
import os
import glob

env = Environment(tools=["default", "g++"])

root_dir = Dir("#").abspath
sdk_dir = os.path.join(root_dir, "spadescript_godot_mono_sdk")
src_dir = os.path.join(root_dir, "spadescript_src")
gcpp_dir = os.path.join(sdk_dir, "third_party", "godot-cpp")
out_dir = os.path.join(sdk_dir, "godot_addon", "addons", "spadescript", "bin")

cpp_sources = []
for search_root in [
    os.path.join(sdk_dir, "src"),
    os.path.join(sdk_dir, "gdextension"),
    os.path.join(src_dir, "SpadeScript"),
]:
    if os.path.isdir(search_root):
        for dirpath, _, filenames in os.walk(search_root):
            for fn in sorted(filenames):
                if fn.endswith(".cpp"):
                    cpp_sources.append(os.path.join(dirpath, fn))

if not cpp_sources:
    raise RuntimeError("No .cpp source files found for SpadeScript GDExtension library.")

env.Append(
    CXXFLAGS=[
        "-std=c++17",
        "-fPIC",
        "-O2",
        "-g",
        "-DDEBUG_ENABLED",
        "-DDEBUG_METHODS_ENABLED",
        "-DLINUX_ENABLED",
        "-DUNIX_ENABLED",
        "-DTHREADS_ENABLED",
    ],
    CPPPATH=[
        os.path.join(gcpp_dir, "include"),
        os.path.join(gcpp_dir, "gen", "include"),
        os.path.join(gcpp_dir, "gdextension"),
        os.path.join(sdk_dir, "src"),
        os.path.join(src_dir, "SpadeScript"),
    ],
    LIBPATH=[
        os.path.join(gcpp_dir, "bin"),
        "/tmp/gcpp/bin",
    ],
    LIBS=[
        "godot-cpp.linux.template_debug.x86_64",
    ],
)

os.makedirs(out_dir, exist_ok=True)
target_so = os.path.join(out_dir, "libspadescript_godot.linux.template_debug.x86_64.so")
lib = env.SharedLibrary(target=target_so, source=cpp_sources)
Default(lib)
SCONS_EOF

echo "=== [3/4] Compiling shared library with SCons ==="
scons -C "$ROOT" -j4

echo "=== [4/4] Syncing .gdextension library entry if present ==="
for ext_file in "$ADDON_DIR"/*.gdextension; do
    [[ -f "$ext_file" ]] || continue
    if grep -q "linux.debug.x86_64" "$ext_file"; then
        sed -i 's|linux\.debug\.x86_64\s*=.*|linux.debug.x86_64 = "res://addons/spadescript/bin/libspadescript_godot.linux.template_debug.x86_64.so"|' "$ext_file"
    else
        printf '\n[libraries]\nlinux.debug.x86_64 = "res://addons/spadescript/bin/libspadescript_godot.linux.template_debug.x86_64.so"\n' >> "$ext_file"
    fi
    echo "Updated $ext_file"
done

echo "=== Done ==="
ls -lh "$BIN_DIR"
