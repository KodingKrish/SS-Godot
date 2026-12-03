#!/usr/bin/env bash
set -euo pipefail

ROOT="/home/root1/SpadeScriptGodot"
CPP_FILE="$ROOT/spadescript_sdk/libspadescript/spadescript.cpp"
SDK_DIR="$ROOT/spadescript_godot_mono_sdk"
SRC_DIR="$ROOT/spadescript_src"
GCPP_DIR="$SDK_DIR/third_party/godot-cpp"
OUT_DIR="$SDK_DIR/godot_addon/addons/spadescript/bin"

echo "=== [1/3] Patching spadescript.cpp ==="
python3 - << 'PY_EOF'
from pathlib import Path

p = Path("/home/root1/SpadeScriptGodot/spadescript_sdk/libspadescript/spadescript.cpp")
text = p.read_text(encoding="utf-8")

bad_sig = "ExecFlow& flow, flow)"
good_sig = "ExecFlow& flow)"
if bad_sig in text:
    text = text.replace(bad_sig, good_sig, 1)
    print("Fixed invoke_func signature.")

# Ensure Engine::execute has a local ExecFlow flow before the loop
old_exec = """        Lexer lx(source);
        auto toks = lx.tokenize();
        Parser ps(toks);
        auto stmts = ps.parse_program();

        for (const auto& s : stmts) {
            impl_->eval_stmt(s, flow);"""

new_exec = """        Lexer lx(source);
        auto toks = lx.tokenize();
        Parser ps(toks);
        auto stmts = ps.parse_program();
        ExecFlow flow;

        for (const auto& s : stmts) {
            impl_->eval_stmt(s, flow);"""

if old_exec in text:
    text = text.replace(old_exec, new_exec, 1)
    print("Added local ExecFlow flow in Engine::execute.")

# Ensure Engine::trigger_event has a local ExecFlow flow before the loop
old_trig = """    if (it == impl_->events.end() || !it->second) return false;
    for (const auto& s : it->second->stmts) {
        impl_->eval_stmt(s, flow);"""

new_trig = """    if (it == impl_->events.end() || !it->second) return false;
    ExecFlow flow;
    for (const auto& s : it->second->stmts) {
        impl_->eval_stmt(s, flow);"""

if old_trig in text:
    text = text.replace(old_trig, new_trig, 1)
    print("Added local ExecFlow flow in Engine::trigger_event.")

p.write_text(text, encoding="utf-8")
PY_EOF

echo "=== [2/3] Filtering build/test .cpp files out of SConstruct ==="
python3 - << 'PY_EOF'
from pathlib import Path
import os

root = Path("/home/root1/SpadeScriptGodot")
sdk_dir = root / "spadescript_godot_mono_sdk"
src_dir = root / "spadescript_src"
gcpp_dir = sdk_dir / "third_party" / "godot-cpp"
out_dir = sdk_dir / "godot_addon" / "addons" / "spadescript" / "bin"

excluded_parts = {"build", "CMakeFiles", "test", "tests", ".git"}

cpp_files = []
for p in sorted(root.rglob("*.cpp")):
    parts = set(p.parts)
    if any(part.startswith(".") for part in p.parts):
        continue
    if parts & excluded_parts:
        continue
    if str(p).startswith(str(gcpp_dir)) or str(p).startswith("/tmp/gcpp"):
        continue
    cpp_files.append(str(p))

cpp_path_list = [
    str(gcpp_dir / "include"),
    str(gcpp_dir / "gen" / "include"),
    str(gcpp_dir / "gdextension"),
    str(root / "src"),
    str(sdk_dir / "src"),
    str(src_dir / "SpadeScript"),
]
for inc in sorted({str(Path(f).parent) for f in cpp_files}):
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
print(f"Updated SConstruct with {len(cpp_files)} clean .cpp source(s).")
PY_EOF

echo "=== [3/3] Compiling shared library ==="
scons -C "$ROOT" -j4
ls -lh "$OUT_DIR"
