#!/usr/bin/env python3
import shutil
import subprocess
from pathlib import Path

OLD_SDK = Path("/home/root1/SpadeScriptGodot/spadescript_sdk")
NEW_SDK = Path("/home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk")
GD_EXT = NEW_SDK / "godot_extension"
THIRD_PARTY = NEW_SDK / "third_party"


def link_or_copy_godot_cpp():
    THIRD_PARTY.mkdir(parents=True, exist_ok=True)
    src_cpp = OLD_SDK / "third_party" / "godot-cpp"
    dst_cpp = THIRD_PARTY / "godot-cpp"

    if dst_cpp.exists() or dst_cpp.is_symlink():
        print(f"[ok] {dst_cpp} already present")
        return

    if src_cpp.exists():
        dst_cpp.symlink_to(src_cpp, target_is_directory=True)
        print(f"[linked] {dst_cpp} -> {src_cpp}")
    else:
        subprocess.run(
            ["git", "clone", "--depth", "1", "-b", "4.3", "https://github.com/godotengine/godot-cpp.git", str(dst_cpp)],
            check=True,
        )


def write_build_files():
    sconstruct = r"""import os
import sys

env = SConscript("../third_party/godot-cpp/SConstruct")

env.Append(CXXFLAGS=["-std=c++17"])
env.Append(CPPPATH=["src"])

sources = Glob("src/*.cpp")

library = env.SharedLibrary(
    "bin/libspadescript_mono{suffix}".format(suffix=env["SHLIBSUFFIX"]),
    source=sources,
)

Default(library)
"""

    gdextension_cfg = r"""[configuration]
entry_symbol = "spadescript_library_init"
compatibility_minimum = "4.2"

[libraries]
linux.debug.x86_64 = "res://addons/spadescript/bin/libspadescript_mono.linux.template_debug.x86_64.so"
linux.release.x86_64 = "res://addons/spadescript/bin/libspadescript_mono.linux.template_release.x86_64.so"
windows.debug.x86_64 = "res://addons/spadescript/bin/libspadescript_mono.windows.template_debug.x86_64.dll"
windows.release.x86_64 = "res://addons/spadescript/bin/libspadescript_mono.windows.template_release.x86_64.dll"
macos.debug = "res://addons/spadescript/bin/libspadescript_mono.macos.template_debug.framework"
macos.release = "res://addons/spadescript/bin/libspadescript_mono.macos.template_release.framework"
"""

    (GD_EXT / "SConstruct").write_text(sconstruct.lstrip("\n"), encoding="utf-8")
    (GD_EXT / "spadescript.gdextension").write_text(gdextension_cfg.lstrip("\n"), encoding="utf-8")
    print(f"[wrote] {GD_EXT / 'SConstruct'}")
    print(f"[wrote] {GD_EXT / 'spadescript.gdextension'}")


def main():
    link_or_copy_godot_cpp()
    write_build_files()

    log_path = Path("/home/root1/SpadeScriptGodot/scons_mono.log")
    print("\n=== Building SpadeScriptEngine GDExtension in background ===")
    with log_path.open("w", encoding="utf-8") as log_f:
        proc = subprocess.Popen(
            ["scons", "-j4"],
            cwd=GD_EXT,
            stdout=log_f,
            stderr=subprocess.STDOUT,
        )
    print(f"Started scons (PID: {proc.pid})")
    print(f"Watch output with: tail -f {log_path}")


if __name__ == "__main__":
    main()
