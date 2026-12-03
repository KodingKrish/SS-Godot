#!/usr/bin/env python3
import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/root1/SpadeScriptGodot")
TARGETS = [
    ROOT / "spadescript_src" / "SpadeScript" / "godot.ss",
    ROOT / "spadescript_godot_mono_sdk" / "spadescript_lib" / "godot.ss",
    ROOT / "spadescript_godot_mono_sdk" / "godot_addon" / "addons" / "spadescript" / "lib" / "godot.ss",
]

CORE_SYMBOLS = [
    "GD_Print",
    "Vector2",
    "Vector3",
    "Color",
    "Node2D",
    "Node3D",
    "CharacterBody2D",
    "CharacterBody3D",
    "Area2D",
    "Area3D",
    "SceneTree",
    "PackedScene",
    "Tween",
]

def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def strip_comments_and_strings(text: str) -> str:
    out = []
    i = 0
    n = len(text)
    in_str = False
    escape = False
    while i < n:
        ch = text[i]
        if in_str:
            out.append(" ")
            if escape:
                escape = False
            elif ch == "\\":
                escape = True
            elif ch == '"':
                in_str = False
            i += 1
        else:
            if ch == '"':
                in_str = True
                out.append(" ")
                i += 1
            elif ch == "/" and i + 1 < n and text[i + 1] == "/":
                while i < n and text[i] != "\n":
                    i += 1
            else:
                out.append(ch)
                i += 1
    return "".join(out)

def check_syntax_balance(text: str) -> list[str]:
    issues = []
    code_no_comments = strip_comments_and_strings(text)
    pairs = [("{", "}", "curly braces"), ("[", "]", "square brackets")]
    for open_ch, close_ch, label in pairs:
        depth = 0
        for idx, ch in enumerate(code_no_comments):
            if ch == open_ch:
                depth += 1
            elif ch == close_ch:
                depth -= 1
                if depth < 0:
                    line_no = code_no_comments[:idx].count("\n") + 1
                    issues.append(f"Unmatched '{close_ch}' ({label}) around line {line_no}")
                    depth = 0
        if depth != 0:
            issues.append(f"Unclosed '{open_ch}' ({label}): net depth {depth}")
    return issues

def find_duplicates(text: str) -> list[str]:
    defs = re.findall(r"^\s*(?:class|define)\s+([A-Za-z0-9_]+)\s*\[", text, flags=re.MULTILINE)
    seen = set()
    dups = []
    for name in defs:
        if name in seen:
            dups.append(name)
        else:
            seen.add(name)
    return sorted(set(dups))

def run_tests(runtime_bin: str | None = None) -> int:
    failures = 0

    print("=== [1] Target Presence & Sync Check ===")
    hashes = {}
    for target in TARGETS:
        if not target.exists():
            print(f"FAIL: Missing {target}")
            failures += 1
            continue
        lines = sum(1 for _ in target.open("r", encoding="utf-8"))
        size = target.stat().st_size
        digest = sha256_file(target)
        hashes[target] = digest
        print(f"OK: {target} ({lines} lines, {size} bytes, sha256={digest[:12]}...)")

    unique_hashes = set(hashes.values())
    if len(unique_hashes) > 1:
        print("FAIL: godot.ss copies are out of sync across targets!")
        failures += 1
    elif len(unique_hashes) == 1:
        print("OK: All present godot.ss targets match SHA-256.")

    if not TARGETS[0].exists():
        return 1

    text = TARGETS[0].read_text(encoding="utf-8")

    print("\n=== [2] Wave & Core Symbol Coverage ===")
    wave_count = len(re.findall(r"^//\s*WAVE\s+\d+", text, flags=re.MULTILINE))
    print(f"Wave headers found: {wave_count}")
    if wave_count < 100:
        print("WARN: Fewer than 100 wave headers found.")

    missing_syms = [
        sym for sym in CORE_SYMBOLS
        if not re.search(rf"\b(?:class|define)\s+{re.escape(sym)}\b", text)
    ]
    if missing_syms:
        print(f"FAIL: Missing core symbols: {missing_syms}")
        failures += 1
    else:
        print(f"OK: All {len(CORE_SYMBOLS)} core symbols present.")

    print("\n=== [3] Delimiter Balance & Duplicate Symbol Check ===")
    issues = check_syntax_balance(text)
    if issues:
        for item in issues:
            print(f"FAIL: {item}")
        failures += 1
    else:
        print("OK: Braces and brackets are balanced.")

    dups = find_duplicates(text)
    if dups:
        print(f"WARN: Duplicate class/define names ({len(dups)}): {', '.join(dups[:15])}{' ...' if len(dups) > 15 else ''}")
    else:
        print("OK: No duplicate class or define names found.")

    if runtime_bin:
        print(f"\n=== [4] SpadeScript Runtime Execution Test ({runtime_bin}) ===")
        smoke_script = ROOT / "smoke_test_godot_lib.ss"
        smoke_script.write_text(
            'import "godot.ss";\nGD_Print["SpadeScript godot.ss smoke test OK"];\n',
            encoding="utf-8",
        )
        try:
            proc = subprocess.run(
                [runtime_bin, str(smoke_script)],
                capture_output=True,
                text=True,
                timeout=30,
            )
            print(f"Exit code: {proc.returncode}")
            if proc.stdout.strip():
                print("STDOUT:\n" + proc.stdout.strip())
            if proc.stderr.strip():
                print("STDERR:\n" + proc.stderr.strip())
            if proc.returncode != 0:
                failures += 1
        except Exception as exc:
            print(f"FAIL: Could not run runtime binary: {exc}")
            failures += 1

    print("\n=== Summary ===")
    if failures == 0:
        print("PASS: Library checks succeeded.")
        return 0
    print(f"FAIL: {failures} check(s) failed.")
    return 1

if __name__ == "__main__":
    bin_arg = sys.argv[1] if len(sys.argv) > 1 else None
    sys.exit(run_tests(bin_arg))
