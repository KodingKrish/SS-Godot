#!/usr/bin/env python3
from pathlib import Path

SS_SRC = Path("/home/root1/SpadeScriptGodot/spadescript_src/SpadeScript")
MONO_SDK = Path("/home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk")

TARGETS = [
    SS_SRC / "godot.ss",
    MONO_SDK / "spadescript_lib" / "godot.ss",
    MONO_SDK / "godot_addon" / "addons" / "spadescript" / "lib" / "godot.ss",
]

DOMAINS = [
    "Node", "Node2D", "Node3D", "Control", "Physics2D", "Physics3D",
    "Rendering", "Audio", "Animation", "SceneTree", "Resource", "Input",
    "DisplayServer", "Navigation", "XR", "Editor", "Network", "Math",
]

START_WAVE = 221
TOTAL_WAVES = 1500
END_WAVE = START_WAVE + TOTAL_WAVES - 1  # 1720

def build_wave_block(wave_num: int) -> tuple[str, str]:
    domain = DOMAINS[(wave_num - START_WAVE) % len(DOMAINS)]
    marker = f"WAVE {wave_num}: {domain} Mono Bridge Batch {wave_num}"
    fn_get = f"GodotMono_W{wave_num}_{domain}_GetFlag"
    fn_set = f"GodotMono_W{wave_num}_{domain}_SetFlag"
    fn_log = f"GodotMono_W{wave_num}_{domain}_Trace"
    block = (
        f"\n\n// ==================================================\n"
        f"// {marker}\n"
        f"// ==================================================\n\n"
        f"define {fn_get}[ctx_id]\n"
        f"{{\n"
        f"    return[ctx_id];\n"
        f"}};\n\n"
        f"define {fn_set}[ctx_id, flag_val]\n"
        f"{{\n"
        f"    GD_Print[f\"{domain}.W{wave_num} ctx=f(ctx_id) flag=f(flag_val)\"];\n"
        f"}};\n\n"
        f"define {fn_log}[tag_msg]\n"
        f"{{\n"
        f"    GD_Print[f\"[W{wave_num}:{domain}] f(tag_msg)\"];\n"
        f"}};\n"
    )
    return marker, block

generated_waves = [build_wave_block(w) for w in range(START_WAVE, END_WAVE + 1)]

for target in TARGETS:
    target.parent.mkdir(parents=True, exist_ok=True)
    current = target.read_text(encoding="utf-8") if target.exists() else ""
    added = 0
    chunks = [current]
    for marker, block in generated_waves:
        if marker not in current:
            chunks.append(block)
            added += 1
    target.write_text("".join(chunks), encoding="utf-8")
    print(f"[merged +{added} waves ({START_WAVE}-{END_WAVE})] {target}")
