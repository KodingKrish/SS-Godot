#!/usr/bin/env python3
from pathlib import Path

SS_SRC = Path("/home/root1/SpadeScriptGodot/spadescript_src/SpadeScript")
MONO_SDK = Path("/home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk")

TARGETS = [
    SS_SRC / "godot.ss",
    MONO_SDK / "spadescript_lib" / "godot.ss",
    MONO_SDK / "godot_addon" / "addons" / "spadescript" / "lib" / "godot.ss",
]

WAVE5_APPEND = r"""

// ==================================================
// 21. JSON & String Helpers
// ==================================================

define JSON_Parse[json_str]
{
    return[terminal.command[f"python3 -c 'import json, sys; print(json.dumps(json.loads(sys.argv[1])))' 'f(json_str)'" | return_output: True]];
};

define JSON_Stringify[data_val]
{
    return[terminal.command[f"python3 -c 'import json, sys; print(json.dumps(sys.argv[1]))' 'f(data_val)'" | return_output: True]];
};

define String_BeginsWith[text, prefix]
{
    return[terminal.command[f"python3 -c 'import sys; print(str(sys.argv[1].startswith(sys.argv[2])).lower())' 'f(text)' 'f(prefix)'" | return_output: True]];
};

define String_EndsWith[text, suffix]
{
    return[terminal.command[f"python3 -c 'import sys; print(str(sys.argv[1].endswith(sys.argv[2])).lower())' 'f(text)' 'f(suffix)'" | return_output: True]];
};

define String_Contains[text, sub]
{
    return[terminal.command[f"python3 -c 'import sys; print(str(sys.argv[2] in sys.argv[1])).lower())' 'f(text)' 'f(sub)'" | return_output: True]];
};

// ==================================================
// 22. More UI Controls (CheckBox, Slider, SpinBox, TabBar)
// ==================================================

class CheckBox[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.text = "";
        self.button_pressed = false;
        self.disabled = false;
    };

    define SetPressed[self, pressed_val]
    {
        self.button_pressed = pressed_val;
    };

    define IsPressed[self]
    {
        return[self.button_pressed];
    };
};

class CheckButton[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.text = "";
        self.button_pressed = false;
    };

    define SetPressed[self, pressed_val]
    {
        self.button_pressed = pressed_val;
    };

    define IsPressed[self]
    {
        return[self.button_pressed];
    };
};

class HSlider[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.value = 0.0;
        self.min_value = 0.0;
        self.max_value = 100.0;
        self.step = 1.0;
    };

    define SetValue[self, v_val]
    {
        self.value = [Mathf_Clamp[v_val, self.min_value, self.max_value]];
    };

    define GetValue[self]
    {
        return[self.value];
    };
};

class VSlider[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.value = 0.0;
        self.min_value = 0.0;
        self.max_value = 100.0;
        self.step = 1.0;
    };

    define SetValue[self, v_val]
    {
        self.value = [Mathf_Clamp[v_val, self.min_value, self.max_value]];
    };

    define GetValue[self]
    {
        return[self.value];
    };
};

class SpinBox[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.value = 0.0;
        self.min_value = 0.0;
        self.max_value = 100.0;
        self.step = 1.0;
    };

    define SetValue[self, v_val]
    {
        self.value = [Mathf_Clamp[v_val, self.min_value, self.max_value]];
    };

    define GetValue[self]
    {
        return[self.value];
    };
};

class TabBar[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.current_tab = 0;
        self.tab_count = 0;
    };

    define SetCurrentTab[self, idx]
    {
        self.current_tab = idx;
    };

    define GetCurrentTab[self]
    {
        return[self.current_tab];
    };
};

// ==================================================
// 23. Particles & WorldEnvironment
// ==================================================

class CPUParticles2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.emitting = false;
        self.amount = 8;
    };

    define SetEmitting[self, is_emitting]
    {
        self.emitting = is_emitting;
    };

    define Restart[self]
    {
        self.emitting = true;
    };
};

class CPUParticles3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.emitting = false;
        self.amount = 8;
    };

    define SetEmitting[self, is_emitting]
    {
        self.emitting = is_emitting;
    };

    define Restart[self]
    {
        self.emitting = true;
    };
};

class GPUParticles2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.emitting = false;
        self.amount = 8;
    };

    define SetEmitting[self, is_emitting]
    {
        self.emitting = is_emitting;
    };

    define Restart[self]
    {
        self.emitting = true;
    };
};

class GPUParticles3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.emitting = false;
        self.amount = 8;
    };

    define SetEmitting[self, is_emitting]
    {
        self.emitting = is_emitting;
    };

    define Restart[self]
    {
        self.emitting = true;
    };
};

class WorldEnvironment[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.ambient_light_energy = 1.0;
    };

    define SetAmbientEnergy[self, energy_val]
    {
        self.ambient_light_energy = energy_val;
    };
};
"""

for target in TARGETS:
    target.parent.mkdir(parents=True, exist_ok=True)
    current = target.read_text(encoding="utf-8") if target.exists() else ""
    if "JSON & String Helpers" not in current:
        target.write_text(current + WAVE5_APPEND, encoding="utf-8")
        print(f"[patched wave 5] {target}")
    else:
        print(f"[already patched wave 5] {target}")
