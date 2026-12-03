#!/usr/bin/env python3
from pathlib import Path

SS_SRC = Path("/home/root1/SpadeScriptGodot/spadescript_src/SpadeScript")
MONO_SDK = Path("/home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk")

TARGETS = [
    SS_SRC / "godot.ss",
    MONO_SDK / "spadescript_lib" / "godot.ss",
    MONO_SDK / "godot_addon" / "addons" / "spadescript" / "lib" / "godot.ss",
]

WAVE3_APPEND = r"""

// ==================================================
// 15. Engine & Time Helpers
// ==================================================

define Engine_GetFramesPerSecond[]
{
    return[60.0];
};

define Engine_GetPhysicsFrames[]
{
    return[0];
};

define Time_GetUnixTimeFromSystem[]
{
    return[terminal.command["date +%s" | return_output: True]];
};

define Time_GetDatetimeStringFromSystem[]
{
    return[terminal.command["date -Iseconds" | return_output: True]];
};

define NodePath_Create[path_str]
{
    return[cast[path_str, str]];
};

// ==================================================
// 16. RayCasts, Navigation & Static Bodies
// ==================================================

class RayCast2D[name, path, self]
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

    define ForceRaycastUpdate[self]
    {
        GD_Print[f"RayCast2D.ForceRaycastUpdate: f(self.name)"];
    };
};

class RayCast3D[name, path, self]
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

    define ForceRaycastUpdate[self]
    {
        GD_Print[f"RayCast3D.ForceRaycastUpdate: f(self.name)"];
    };
};

class NavigationAgent2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.target_x = 0.0;
        self.target_y = 0.0;
        self.navigation_finished = false;
    };

    define SetTargetPosition[self, tx, ty]
    {
        self.target_x = tx;
        self.target_y = ty;
        self.navigation_finished = false;
    };

    define GetNextPathPosition[self]
    {
        return[Vector2[self.target_x, self.target_y]];
    };

    define IsNavigationFinished[self]
    {
        return[self.navigation_finished];
    };
};

class NavigationAgent3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.target_x = 0.0;
        self.target_y = 0.0;
        self.target_z = 0.0;
        self.navigation_finished = false;
    };

    define SetTargetPosition[self, tx, ty, tz]
    {
        self.target_x = tx;
        self.target_y = ty;
        self.target_z = tz;
        self.navigation_finished = false;
    };

    define GetNextPathPosition[self]
    {
        return[Vector3[self.target_x, self.target_y, self.target_z]];
    };

    define IsNavigationFinished[self]
    {
        return[self.navigation_finished];
    };
};

class StaticBody2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.constant_linear_velocity_x = 0.0;
        self.constant_linear_velocity_y = 0.0;
    };

    define SetConstantLinearVelocity[self, vx, vy]
    {
        self.constant_linear_velocity_x = vx;
        self.constant_linear_velocity_y = vy;
    };
};

class StaticBody3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.constant_linear_velocity_x = 0.0;
        self.constant_linear_velocity_y = 0.0;
        self.constant_linear_velocity_z = 0.0;
    };

    define SetConstantLinearVelocity[self, vx, vy, vz]
    {
        self.constant_linear_velocity_x = vx;
        self.constant_linear_velocity_y = vy;
        self.constant_linear_velocity_z = vz;
    };
};

// ==================================================
// 17. AnimationPlayer, Lights & Extra UI Controls
// ==================================================

class AnimationPlayer[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.current_animation = "";
        self.playing = false;
        self.speed_scale = 1.0;
    };

    define Play[self, anim_name]
    {
        self.current_animation = anim_name;
        self.playing = true;
    };

    define Stop[self]
    {
        self.playing = false;
    };

    define Pause[self]
    {
        self.playing = false;
    };

    define IsPlaying[self]
    {
        return[self.playing];
    };
};

class DirectionalLight3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.energy = 1.0;
        self.shadow_enabled = true;
    };

    define SetEnergy[self, val]
    {
        self.energy = val;
    };
};

class OmniLight3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.energy = 1.0;
        self.range = 5.0;
    };

    define SetRange[self, r_val]
    {
        self.range = r_val;
    };
};

class SpotLight3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.energy = 1.0;
        self.spot_range = 5.0;
        self.spot_angle = 45.0;
    };

    define SetSpotAngle[self, deg]
    {
        self.spot_angle = deg;
    };
};

class TextureRect[name, path, self]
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

class LineEdit[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.text = "";
        self.placeholder_text = "";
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

class ProgressBar[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.value = 0.0;
        self.min_value = 0.0;
        self.max_value = 100.0;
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
"""

for target in TARGETS:
    target.parent.mkdir(parents=True, exist_ok=True)
    current = target.read_text(encoding="utf-8") if target.exists() else ""
    if "Engine & Time Helpers" not in current:
        target.write_text(current + WAVE3_APPEND, encoding="utf-8")
        print(f"[patched wave 3] {target}")
    else:
        print(f"[already patched wave 3] {target}")
