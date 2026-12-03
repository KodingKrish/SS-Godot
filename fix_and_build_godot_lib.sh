#!/usr/bin/env bash
set -euo pipefail

ROOT="/home/root1/SpadeScriptGodot"
SDK_DIR="$ROOT/spadescript_godot_mono_sdk"
ADDON_DIR="$SDK_DIR/godot_addon/addons/spadescript"
BIN_DIR="$ADDON_DIR/bin"
GCPP_DIR="$SDK_DIR/third_party/godot-cpp"
STARTER_SRC="$ROOT/src/spadescript_gdextension.cpp"

echo "=== [1/4] Discovering C++ sources in SpadeScriptGodot ==="
mapfile -t FOUND_CPP < <(
    find "$ROOT" \
        -not -path '*/.*' \
        -not -path "$GCPP_DIR*" \
        -not -path '/tmp/gcpp*' \
        -type f -name "*.cpp" | sort
)

if [[ "${#FOUND_CPP[@]}" -eq 0 ]]; then
    echo "No existing .cpp files found; creating starter GDExtension entry at $STARTER_SRC"
    mkdir -p "$(dirname "$STARTER_SRC")"
    cat << 'CPP_EOF' > "$STARTER_SRC"
#include <gdextension_interface.h>
#include <godot_cpp/core/class_db.hpp>
#include <godot_cpp/core/defs.hpp>
#include <godot_cpp/godot.hpp>

using namespace godot;

namespace {

void initialize_spadescript_module(ModuleInitializationLevel p_level) {
    if (p_level != MODULE_INITIALIZATION_LEVEL_SCENE) {
        return;
    }
}

void uninitialize_spadescript_module(ModuleInitializationLevel p_level) {
    if (p_level != MODULE_INITIALIZATION_LEVEL_SCENE) {
        return;
    }
}

} // namespace

extern "C" {

GDExtensionBool GDE_EXPORT spadescript_godot_library_init(
    GDExtensionInterfaceGetProcAddress p_get_proc_address,
    const GDExtensionClassLibraryPtr p_library,
    GDExtensionInitialization *r_initialization
) {
    godot::GDExtensionBinding::InitObject init_obj(p_get_proc_address, p_library, r_initialization);
    init_obj.register_initializer(initialize_spadescript_module);
    init_obj.register_terminator(uninitialize_spadescript_module);
    init_obj.set_minimum_library_initialization_level(MODULE_INITIALIZATION_LEVEL_SCENE);
    return init_obj.init();
}

}
CPP_EOF
    FOUND_CPP=("$STARTER_SRC")
else
    printf 'Found %d .cpp file(s):\n' "${#FOUND_CPP[@]}"
    printf '  %s\n' "${FOUND_CPP[@]}"
fi

echo "=== [2/4] Updating SConstruct with discovered .cpp files ==="
python3 - << 'PY_EOF'
from pathlib import Path
import os

root = Path("/home/root1/SpadeScriptGodot")
sdk_dir = root / "spadescript_godot_mono_sdk"
src_dir = root / "spadescript_src"
gcpp_dir = sdk_dir / "third_party" / "godot-cpp"
out_dir = sdk_dir / "godot_addon" / "addons" / "spadescript" / "bin"

cpp_files = sorted(
    str(p) for p in root.rglob("*.cpp")
    if "/." not in str(p)
    and not str(p).startswith(str(gcpp_dir))
    and not str(p).startswith("/tmp/gcpp")
)

cpp_path_list = [
    str(gcpp_dir / "include"),
    str(gcpp_dir / "gen" / "include"),
    str(gcpp_dir / "gdextension"),
    str(root / "src"),
    str(sdk_dir / "src"),
    str(src_dir / "SpadeScript"),
]

extra_inc_dirs = sorted({
    str(Path(f).parent) for f in cpp_files
})
for inc in extra_inc_dirs:
    if inc not in cpp_path_list:
        cpp_path_list.append(inc)

sconstruct = f"""import os

env = Environment(tools=["default", "g++"])

cpp_sources = {cpp_files!r}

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
    CPPPATH={cpp_path_list!r},
    LIBPATH=[
        {str(gcpp_dir / "bin")!r},
        "/tmp/gcpp/bin",
    ],
    LIBS=[
        "godot-cpp.linux.template_debug.x86_64",
    ],
)

out_dir = {str(out_dir)!r}
os.makedirs(out_dir, exist_ok=True)
target_so = os.path.join(out_dir, "libspadescript_godot.linux.template_debug.x86_64.so")
lib = env.SharedLibrary(target=target_so, source=cpp_sources)
Default(lib)
"""

(root / "SConstruct").write_text(sconstruct, encoding="utf-8")
print(f"Wrote SConstruct with {len(cpp_files)} .cpp source(s).")
PY_EOF

echo "=== [3/4] Compiling shared library with SCons ==="
scons -C "$ROOT" -j4

echo "=== [4/4] Syncing .gdextension entry if present ==="
mkdir -p "$BIN_DIR"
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
