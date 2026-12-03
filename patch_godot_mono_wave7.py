#!/usr/bin/env python3
from pathlib import Path

SS_SRC = Path("/home/root1/SpadeScriptGodot/spadescript_src/SpadeScript")
MONO_SDK = Path("/home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk")

TARGETS = [
    SS_SRC / "godot.ss",
    MONO_SDK / "spadescript_lib" / "godot.ss",
    MONO_SDK / "godot_addon" / "addons" / "spadescript" / "lib" / "godot.ss",
]

WAVE7_APPEND = r"""

// ==================================================
// 27. AudioServer & RenderingServer Helpers
// ==================================================

define AudioServer_SetBusVolumeDb[bus_idx, db_val]
{
    GD_Print[f"AudioServer.SetBusVolumeDb: bus=f(bus_idx) db=f(db_val)"];
};

define AudioServer_GetBusVolumeDb[bus_idx]
{
    return[0.0];
};

define RenderingServer_SetClearColor[r_val, g_val, b_val, a_val]
{
    GD_Print[f"RenderingServer.SetDefaultClearColor: (f(r_val), f(g_val), f(b_val), f(a_val))"];
};

// ==================================================
// 28. CanvasLayer, Parallax, SpringArm3D & 2D Joints
// ==================================================

class CanvasLayer[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.layer = 1;
        self.visible = true;
    };

    define SetLayer[self, layer_num]
    {
        self.layer = layer_num;
    };
};

class ParallaxBackground[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.scroll_x = 0.0;
        self.scroll_y = 0.0;
    };

    define SetScrollOffset[self, sx, sy]
    {
        self.scroll_x = sx;
        self.scroll_y = sy;
    };
};

class ParallaxLayer[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.motion_scale_x = 1.0;
        self.motion_scale_y = 1.0;
    };

    define SetMotionScale[self, mx, my]
    {
        self.motion_scale_x = mx;
        self.motion_scale_y = my;
    };
};

class SpringArm3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.spring_length = 4.0;
        self.margin = 0.2;
    };

    define SetSpringLength[self, length_val]
    {
        self.spring_length = length_val;
    };

    define GetHitLength[self]
    {
        return[self.spring_length];
    };
};

class PinJoint2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.softness = 0.0;
    };

    define SetSoftness[self, soft_val]
    {
        self.softness = soft_val;
    };
};

class DampedSpringJoint2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.length = 50.0;
        self.stiffness = 20.0;
    };

    define SetLength[self, len_val]
    {
        self.length = len_val;
    };
};

// ==================================================
// 29. Containers & Dialogs
// ==================================================

class HBoxContainer[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.visible = true;
    };
};

class VBoxContainer[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.visible = true;
    };
};

class GridContainer[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.columns = 1;
    };

    define SetColumns[self, col_count]
    {
        self.columns = col_count;
    };
};

class AcceptDialog[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.dialog_text = "";
        self.visible = false;
    };

    define PopupCentered[self]
    {
        self.visible = true;
    };

    define Hide[self]
    {
        self.visible = false;
    };
};

class ConfirmationDialog[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.dialog_text = "";
        self.visible = false;
    };

    define PopupCentered[self]
    {
        self.visible = true;
    };

    define Hide[self]
    {
        self.visible = false;
    };
};

class FileDialog[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.current_dir = "res://";
        self.visible = false;
    };

    define PopupFileDialog[self]
    {
        self.visible = true;
    };

    define SetCurrentDir[self, dir_path]
    {
        self.current_dir = dir_path;
    };
};
"""

for target in TARGETS:
    target.parent.mkdir(parents=True, exist_ok=True)
    current = target.read_text(encoding="utf-8") if target.exists() else ""
    if "AudioServer & RenderingServer Helpers" not in current:
        target.write_text(current + WAVE7_APPEND, encoding="utf-8")
        print(f"[patched wave 7] {target}")
    else:
        print(f"[already patched wave 7] {target}")
