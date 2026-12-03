#!/usr/bin/env python3
from pathlib import Path

SS_SRC = Path("/home/root1/SpadeScriptGodot/spadescript_src/SpadeScript")
MONO_SDK = Path("/home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk")

TARGETS = [
    SS_SRC / "godot.ss",
    MONO_SDK / "spadescript_lib" / "godot.ss",
    MONO_SDK / "godot_addon" / "addons" / "spadescript" / "lib" / "godot.ss",
]

WAVE9_APPEND = r"""

// ==================================================
// 33. Window Mode & Engine Editor Helpers
// ==================================================

define DisplayServer_WindowGetMode[]
{
    return["Windowed"];
};

define DisplayServer_WindowSetMode[mode_name]
{
    GD_Print[f"DisplayServer.WindowSetMode -> f(mode_name)"];
};

define Engine_IsEditorHint[]
{
    return[false];
};

// ==================================================
// 34. Skeleton3D, BoneAttachment3D & RemoteTransforms
// ==================================================

class Skeleton3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.bone_count = 0;
    };

    define GetBoneCount[self]
    {
        return[self.bone_count];
    };

    define FindBone[self, bone_name]
    {
        return[-1];
    };
};

class BoneAttachment3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.bone_name = "";
    };

    define SetBoneName[self, b_name]
    {
        self.bone_name = b_name;
    };
};

class RemoteTransform2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.remote_path = "";
        self.update_position = true;
        self.update_rotation = true;
        self.update_scale = true;
    };

    define SetRemotePath[self, r_path]
    {
        self.remote_path = r_path;
    };
};

class RemoteTransform3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.remote_path = "";
        self.update_position = true;
        self.update_rotation = true;
        self.update_scale = true;
    };

    define SetRemotePath[self, r_path]
    {
        self.remote_path = r_path;
    };
};

// ==================================================
// 35. TextEdit, CodeEdit, ColorPickerButton, MenuButton & SubViewports
// ==================================================

class TextEdit[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.text = "";
        self.editable = true;
    };

    define SetText[self, t_val]
    {
        self.text = t_val;
    };

    define GetText[self]
    {
        return[self.text];
    };

    define Clear[self]
    {
        self.text = "";
    };
};

class CodeEdit[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.text = "";
        self.gutters_draw_line_numbers = true;
    };

    define SetText[self, t_val]
    {
        self.text = t_val;
    };

    define GetText[self]
    {
        return[self.text];
    };
};

class ColorPickerButton[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.color = [Color[1.0, 1.0, 1.0, 1.0]];
    };

    define SetColor[self, col_obj]
    {
        self.color = col_obj;
    };

    define GetColor[self]
    {
        return[self.color];
    };
};

class MenuButton[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.text = "";
        self.disabled = false;
    };

    define SetText[self, t_val]
    {
        self.text = t_val;
    };
};

class SubViewportContainer[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.stretch = true;
    };
};

class SubViewport[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.width = 512;
        self.height = 512;
        self.render_target_update_mode = 2;
    };

    define SetSize[self, w_val, h_val]
    {
        self.width = w_val;
        self.height = h_val;
    };

    define GetSize[self]
    {
        return[Vector2[self.width, self.height]];
    };
};
"""

for target in TARGETS:
    target.parent.mkdir(parents=True, exist_ok=True)
    current = target.read_text(encoding="utf-8") if target.exists() else ""
    if "Window Mode & Engine Editor Helpers" not in current:
        target.write_text(current + WAVE9_APPEND, encoding="utf-8")
        print(f"[patched wave 9] {target}")
    else:
        print(f"[already patched wave 9] {target}")
