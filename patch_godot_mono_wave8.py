#!/usr/bin/env python3
from pathlib import Path

SS_SRC = Path("/home/root1/SpadeScriptGodot/spadescript_src/SpadeScript")
MONO_SDK = Path("/home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk")

TARGETS = [
    SS_SRC / "godot.ss",
    MONO_SDK / "spadescript_lib" / "godot.ss",
    MONO_SDK / "godot_addon" / "addons" / "spadescript" / "lib" / "godot.ss",
]

WAVE8_APPEND = r"""

// ==================================================
// 30. Clipboard & TranslationServer Helpers
// ==================================================

define DisplayServer_ClipboardSet[text_val]
{
    GD_Print[f"DisplayServer.ClipboardSet -> f(text_val)"];
};

define DisplayServer_ClipboardGet[]
{
    return[""];
};

define TranslationServer_Translate[msg_key]
{
    return[msg_key];
};

// ==================================================
// 31. AnimatableBodies, Visibility Notifiers & FogVolume
// ==================================================

class AnimatableBody2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.position_x = 0.0;
        self.position_y = 0.0;
        self.sync_to_physics = true;
    };

    define MoveAndCollide[self, dx, dy]
    {
        self.position_x = self.position_x + dx;
        self.position_y = self.position_y + dy;
        return[null];
    };
};

class AnimatableBody3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.position_x = 0.0;
        self.position_y = 0.0;
        self.position_z = 0.0;
        self.sync_to_physics = true;
    };

    define MoveAndCollide[self, dx, dy, dz]
    {
        self.position_x = self.position_x + dx;
        self.position_y = self.position_y + dy;
        self.position_z = self.position_z + dz;
        return[null];
    };
};

class VisibleOnScreenNotifier2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.on_screen = false;
    };

    define IsOnScreen[self]
    {
        return[self.on_screen];
    };
};

class VisibleOnScreenNotifier3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.on_screen = false;
    };

    define IsOnScreen[self]
    {
        return[self.on_screen];
    };
};

class FogVolume[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.size_x = 1.0;
        self.size_y = 1.0;
        self.size_z = 1.0;
    };
};

// ==================================================
// 32. SplitContainers, Panels & TabContainer
// ==================================================

class HSplitContainer[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.split_offset = 0;
        self.dragger_visibility = 0;
    };

    define SetSplitOffset[self, offset_val]
    {
        self.split_offset = offset_val;
    };
};

class VSplitContainer[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.split_offset = 0;
        self.dragger_visibility = 0;
    };

    define SetSplitOffset[self, offset_val]
    {
        self.split_offset = offset_val;
    };
};

class Panel[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.visible = true;
    };
};

class PanelContainer[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.visible = true;
    };
};

class TabContainer[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.current_tab = 0;
        self.tabs_visible = true;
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
"""

for target in TARGETS:
    target.parent.mkdir(parents=True, exist_ok=True)
    current = target.read_text(encoding="utf-8") if target.exists() else ""
    if "Clipboard & TranslationServer Helpers" not in current:
        target.write_text(current + WAVE8_APPEND, encoding="utf-8")
        print(f"[patched wave 8] {target}")
    else:
        print(f"[already patched wave 8] {target}")
