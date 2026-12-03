#!/usr/bin/env python3
from pathlib import Path

SS_SRC = Path("/home/root1/SpadeScriptGodot/spadescript_src/SpadeScript")
MONO_SDK = Path("/home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk")

TARGETS = [
    SS_SRC / "godot.ss",
    MONO_SDK / "spadescript_lib" / "godot.ss",
    MONO_SDK / "godot_addon" / "addons" / "spadescript" / "lib" / "godot.ss",
]

WAVE4_APPEND = r"""

// ==================================================
// 18. ProjectSettings & Extra OS Helpers
// ==================================================

define ProjectSettings_GetSetting[key_path]
{
    GD_Print[f"ProjectSettings.GetSetting: f(key_path)"];
    return[null];
};

define ProjectSettings_SetSetting[key_path, val]
{
    GD_Print[f"ProjectSettings.SetSetting: f(key_path) = f(val)"];
};

define OS_GetUserDataDir[]
{
    return["user://"];
};

define OS_GetLocale[]
{
    return[terminal.command["echo ${LANG:-en_US}" | return_output: True]];
};

// ==================================================
// 19. TileMapLayer, CollisionShapes & Geometry Shapes
// ==================================================

class TileMapLayer[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.enabled = true;
    };

    define SetCell[self, coords_x, coords_y, source_id]
    {
        GD_Print[f"TileMapLayer.SetCell: f(self.name) (f(coords_x), f(coords_y)) src=f(source_id)"];
    };

    define EraseCell[self, coords_x, coords_y]
    {
        GD_Print[f"TileMapLayer.EraseCell: f(self.name) (f(coords_x), f(coords_y))"];
    };

    define GetCellSourceId[self, coords_x, coords_y]
    {
        return[-1];
    };
};

class CollisionShape2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.disabled = false;
    };

    define SetDisabled[self, is_disabled]
    {
        self.disabled = is_disabled;
    };
};

class CollisionShape3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.disabled = false;
    };

    define SetDisabled[self, is_disabled]
    {
        self.disabled = is_disabled;
    };
};

class CircleShape2D[radius, self]
{
    define _loadout_
    {
        self.radius = radius;
    };
};

class RectangleShape2D[size_x, size_y, self]
{
    define _loadout_
    {
        self.size_x = size_x;
        self.size_y = size_y;
    };
};

class BoxShape3D[size_x, size_y, size_z, self]
{
    define _loadout_
    {
        self.size_x = size_x;
        self.size_y = size_y;
        self.size_z = size_z;
    };
};

class SphereShape3D[radius, self]
{
    define _loadout_
    {
        self.radius = radius;
    };
};

// ==================================================
// 20. Spatial Audio, HTTPRequest, Viewport & Window
// ==================================================

class AudioStreamPlayer2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.playing = false;
        self.max_distance = 2000.0;
    };

    define Play[self, from_pos]
    {
        self.playing = true;
        GD_Print[f"AudioStreamPlayer2D.Play: f(self.name) from=f(from_pos)"];
    };

    define Stop[self]
    {
        self.playing = false;
    };
};

class AudioStreamPlayer3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.playing = false;
        self.max_distance = 0.0;
    };

    define Play[self, from_pos]
    {
        self.playing = true;
        GD_Print[f"AudioStreamPlayer3D.Play: f(self.name) from=f(from_pos)"];
    };

    define Stop[self]
    {
        self.playing = false;
    };
};

class HTTPRequest[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.timeout = 30.0;
    };

    define Request[self, url]
    {
        GD_Print[f"HTTPRequest.Request: f(self.name) -> f(url)"];
        return[0];
    };

    define CancelRequest[self]
    {
        GD_Print[f"HTTPRequest.CancelRequest: f(self.name)"];
    };
};

class Viewport[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.width = 1280;
        self.height = 720;
    };

    define GetVisibleRectSize[self]
    {
        return[Vector2[self.width, self.height]];
    };
};

class Window[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.title = "Godot";
        self.width = 1280;
        self.height = 720;
    };

    define SetTitle[self, new_title]
    {
        self.title = new_title;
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
    if "ProjectSettings & Extra OS Helpers" not in current:
        target.write_text(current + WAVE4_APPEND, encoding="utf-8")
        print(f"[patched wave 4] {target}")
    else:
        print(f"[already patched wave 4] {target}")
