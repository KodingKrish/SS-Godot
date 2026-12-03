#!/usr/bin/env python3
from pathlib import Path

SS_SRC = Path("/home/root1/SpadeScriptGodot/spadescript_src/SpadeScript")
MONO_SDK = Path("/home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk")

TARGETS = [
    SS_SRC / "godot.ss",
    MONO_SDK / "spadescript_lib" / "godot.ss",
    MONO_SDK / "godot_addon" / "addons" / "spadescript" / "lib" / "godot.ss",
]

WAVE10_APPEND = r"""

// ==================================================
// 36. Hardware, System & Microsecond Time Helpers
// ==================================================

define OS_GetProcessorCount[]
{
    return[terminal.command["nproc" | return_output: True]];
};

define OS_GetModelName[]
{
    return[terminal.command["uname -m" | return_output: True]];
};

define Time_GetTicksUsec[]
{
    return[terminal.command["date +%s%6N" | return_output: True]];
};

// ==================================================
// 37. ShapeCasts, Environment & ReflectionProbe
// ==================================================

class ShapeCast2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.enabled = true;
        self.target_position_x = 0.0;
        self.target_position_y = 50.0;
        self.colliding = false;
    };

    define SetTargetPosition[self, tx, ty]
    {
        self.target_position_x = tx;
        self.target_position_y = ty;
    };

    define IsColliding[self]
    {
        return[self.colliding];
    };

    define ForceShapecastUpdate[self]
    {
        GD_Print[f"ShapeCast2D.ForceShapecastUpdate: f(self.name)"];
    };
};

class ShapeCast3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.enabled = true;
        self.target_position_x = 0.0;
        self.target_position_y = 0.0;
        self.target_position_z = -10.0;
        self.colliding = false;
    };

    define SetTargetPosition[self, tx, ty, tz]
    {
        self.target_position_x = tx;
        self.target_position_y = ty;
        self.target_position_z = tz;
    };

    define IsColliding[self]
    {
        return[self.colliding];
    };

    define ForceShapecastUpdate[self]
    {
        GD_Print[f"ShapeCast3D.ForceShapecastUpdate: f(self.name)"];
    };
};

class Environment[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.background_mode = 0;
        self.ambient_light_energy = 1.0;
    };

    define SetAmbientLightEnergy[self, energy_val]
    {
        self.ambient_light_energy = energy_val;
    };
};

class CameraAttributes[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.exposure_multiplier = 1.0;
    };

    define SetExposureMultiplier[self, mult]
    {
        self.exposure_multiplier = mult;
    };
};

class ReflectionProbe[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.intensity = 1.0;
        self.box_size_x = 10.0;
        self.box_size_y = 10.0;
        self.box_size_z = 10.0;
    };

    define SetIntensity[self, val]
    {
        self.intensity = val;
    };
};

// ==================================================
// 38. Layout Containers, ColorRect, NinePatchRect & PopupPanel
// ==================================================

class MarginContainer[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.visible = true;
    };
};

class CenterContainer[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.visible = true;
    };
};

class ColorRect[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.color = [Color[1.0, 1.0, 1.0, 1.0]];
        self.visible = true;
    };

    define SetColor[self, col_obj]
    {
        self.color = col_obj;
    };
};

class NinePatchRect[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.texture_path = "";
        self.visible = true;
    };

    define SetTexture[self, tex_path]
    {
        self.texture_path = tex_path;
    };
};

class PopupPanel[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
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
"""

for target in TARGETS:
    target.parent.mkdir(parents=True, exist_ok=True)
    current = target.read_text(encoding="utf-8") if target.exists() else ""
    if "Hardware, System & Microsecond Time Helpers" not in current:
        target.write_text(current + WAVE10_APPEND, encoding="utf-8")
        print(f"[patched wave 10] {target}")
    else:
        print(f"[already patched wave 10] {target}")
