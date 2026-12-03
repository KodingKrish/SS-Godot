#!/usr/bin/env python3
from pathlib import Path

SS_SRC = Path("/home/root1/SpadeScriptGodot/spadescript_src/SpadeScript")
MONO_SDK = Path("/home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk")

TARGETS = [
    SS_SRC / "godot.ss",
    MONO_SDK / "spadescript_lib" / "godot.ss",
    MONO_SDK / "godot_addon" / "addons" / "spadescript" / "lib" / "godot.ss",
]

EXPANDED_APPEND = r"""

// ==================================================
// 10. Expanded Mathf Functions
// ==================================================

define Mathf_Sign[val]
{
    if[val > 0] then
    {
        return[1];
    };
    if[val < 0] then
    {
        return[-1];
    };
    return[0];
};

define Mathf_MoveToward[current, target, delta]
{
    var diff = [target - current];
    if[[Mathf_Abs[diff]] <= delta] then
    {
        return[target];
    };
    return[current + [Mathf_Sign[diff]] * delta];
};

define Mathf_Floor[val]
{
    return[cast[val, int]];
};

define Mathf_Ceil[val]
{
    var i = [cast[val, int]];
    if[val > i] then
    {
        return[i + 1];
    };
    return[i];
};

define Mathf_Round[val]
{
    if[val >= 0] then
    {
        return[cast[val + 0.5, int]];
    };
    return[cast[val - 0.5, int]];
};

define Mathf_Sqrt[val]
{
    return[terminal.command[f"python3 -c 'import math; print(math.sqrt(float(f(val))))'" | return_output: True]];
};

define Mathf_Pow[base_val, exp_val]
{
    return[terminal.command[f"python3 -c 'print(float(f(base_val)) ** float(f(exp_val)))'" | return_output: True]];
};

define Mathf_Sin[rad]
{
    return[terminal.command[f"python3 -c 'import math; print(math.sin(float(f(rad))))'" | return_output: True]];
};

define Mathf_Cos[rad]
{
    return[terminal.command[f"python3 -c 'import math; print(math.cos(float(f(rad))))'" | return_output: True]];
};

define Mathf_Tan[rad]
{
    return[terminal.command[f"python3 -c 'import math; print(math.tan(float(f(rad))))'" | return_output: True]];
};

define Mathf_Atan2[y_val, x_val]
{
    return[terminal.command[f"python3 -c 'import math; print(math.atan2(float(f(y_val)), float(f(x_val))))'" | return_output: True]];
};

// ==================================================
// 11. Math Structs: Vector2, Vector3, Color
// ==================================================

class Vector2[x, y, self]
{
    define _loadout_
    {
        self.x = x;
        self.y = y;
    };

    define Length[self]
    {
        return[[Mathf_Sqrt[self.x * self.x + self.y * self.y]]];
    };

    define DistanceTo[self, other_x, other_y]
    {
        var dx = [other_x - self.x];
        var dy = [other_y - self.y];
        return[[Mathf_Sqrt[dx * dx + dy * dy]]];
    };

    define Lerp[self, to_x, to_y, weight]
    {
        return[Vector2[[Mathf_Lerp[self.x, to_x, weight]], [Mathf_Lerp[self.y, to_y, weight]]]];
    };
};

class Vector3[x, y, z, self]
{
    define _loadout_
    {
        self.x = x;
        self.y = y;
        self.z = z;
    };

    define Length[self]
    {
        return[[Mathf_Sqrt[self.x * self.x + self.y * self.y + self.z * self.z]]];
    };

    define DistanceTo[self, ox, oy, oz]
    {
        var dx = [ox - self.x];
        var dy = [oy - self.y];
        var dz = [oz - self.z];
        return[[Mathf_Sqrt[dx * dx + dy * dy + dz * dz]]];
    };

    define Lerp[self, tx, ty, tz, weight]
    {
        return[Vector3[[Mathf_Lerp[self.x, tx, weight]], [Mathf_Lerp[self.y, ty, weight]], [Mathf_Lerp[self.z, tz, weight]]]];
    };
};

class Color[r, g, b, a, self]
{
    define _loadout_
    {
        self.r = r;
        self.g = g;
        self.b = b;
        self.a = a;
    };

    define SetRGBA[self, r_val, g_val, b_val, a_val]
    {
        self.r = r_val;
        self.g = g_val;
        self.b = b_val;
        self.a = a_val;
    };
};

// ==================================================
// 12. Physics Bodies & Areas (2D & 3D)
// ==================================================

class CharacterBody2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.position_x = 0.0;
        self.position_y = 0.0;
        self.velocity_x = 0.0;
        self.velocity_y = 0.0;
        self.floor_max_angle = 0.785398;
        self.on_floor = false;
        self.on_wall = false;
        self.on_ceiling = false;
    };

    define SetVelocity[self, vx, vy]
    {
        self.velocity_x = vx;
        self.velocity_y = vy;
    };

    define GetVelocity[self]
    {
        return[Vector2[self.velocity_x, self.velocity_y]];
    };

    define MoveAndSlide[self]
    {
        self.position_x = self.position_x + self.velocity_x;
        self.position_y = self.position_y + self.velocity_y;
        return[true];
    };

    define IsOnFloor[self]
    {
        return[self.on_floor];
    };

    define IsOnWall[self]
    {
        return[self.on_wall];
    };

    define IsOnCeiling[self]
    {
        return[self.on_ceiling];
    };

    define GetNode[self, node_path]
    {
        return[node_path];
    };
};

class CharacterBody3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.position_x = 0.0;
        self.position_y = 0.0;
        self.position_z = 0.0;
        self.velocity_x = 0.0;
        self.velocity_y = 0.0;
        self.velocity_z = 0.0;
        self.on_floor = false;
        self.on_wall = false;
        self.on_ceiling = false;
    };

    define SetVelocity[self, vx, vy, vz]
    {
        self.velocity_x = vx;
        self.velocity_y = vy;
        self.velocity_z = vz;
    };

    define GetVelocity[self]
    {
        return[Vector3[self.velocity_x, self.velocity_y, self.velocity_z]];
    };

    define MoveAndSlide[self]
    {
        self.position_x = self.position_x + self.velocity_x;
        self.position_y = self.position_y + self.velocity_y;
        self.position_z = self.position_z + self.velocity_z;
        return[true];
    };

    define IsOnFloor[self]
    {
        return[self.on_floor];
    };

    define IsOnWall[self]
    {
        return[self.on_wall];
    };

    define IsOnCeiling[self]
    {
        return[self.on_ceiling];
    };

    define GetNode[self, node_path]
    {
        return[node_path];
    };
};

class RigidBody2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.mass = 1.0;
        self.gravity_scale = 1.0;
        self.linear_velocity_x = 0.0;
        self.linear_velocity_y = 0.0;
        self.angular_velocity = 0.0;
        self.freeze = false;
    };

    define ApplyImpulse[self, ix, iy]
    {
        self.linear_velocity_x = self.linear_velocity_x + ix;
        self.linear_velocity_y = self.linear_velocity_y + iy;
    };

    define ApplyCentralForce[self, fx, fy]
    {
        GD_Print[f"RigidBody2D.ApplyCentralForce: f(self.name) (f(fx), f(fy))"];
    };
};

class RigidBody3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.mass = 1.0;
        self.gravity_scale = 1.0;
        self.linear_velocity_x = 0.0;
        self.linear_velocity_y = 0.0;
        self.linear_velocity_z = 0.0;
        self.freeze = false;
    };

    define ApplyImpulse[self, ix, iy, iz]
    {
        self.linear_velocity_x = self.linear_velocity_x + ix;
        self.linear_velocity_y = self.linear_velocity_y + iy;
        self.linear_velocity_z = self.linear_velocity_z + iz;
    };

    define ApplyCentralForce[self, fx, fy, fz]
    {
        GD_Print[f"RigidBody3D.ApplyCentralForce: f(self.name) (f(fx), f(fy), f(fz))"];
    };
};

class Area2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.monitoring = true;
        self.monitorable = true;
        self.overlapping_bodies = [];
    };

    define GetOverlappingBodies[self]
    {
        return[self.overlapping_bodies];
    };

    define HasOverlappingBodies[self]
    {
        return[false];
    };
};

class Area3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.monitoring = true;
        self.monitorable = true;
        self.overlapping_bodies = [];
    };

    define GetOverlappingBodies[self]
    {
        return[self.overlapping_bodies];
    };

    define HasOverlappingBodies[self]
    {
        return[false];
    };
};

// ==================================================
// 13. Cameras, Visuals & UI Controls
// ==================================================

class Camera2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.zoom_x = 1.0;
        self.zoom_y = 1.0;
        self.enabled = true;
    };

    define SetZoom[self, zx, zy]
    {
        self.zoom_x = zx;
        self.zoom_y = zy;
    };

    define MakeCurrent[self]
    {
        self.enabled = true;
    };
};

class Camera3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.fov = 75.0;
        self.near = 0.05;
        self.far = 4000.0;
        self.current = true;
    };

    define SetFov[self, new_fov]
    {
        self.fov = new_fov;
    };

    define MakeCurrent[self]
    {
        self.current = true;
    };
};

class Sprite2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.texture_path = "";
        self.flip_h = false;
        self.flip_v = false;
        self.visible = true;
    };

    define SetFlipH[self, val]
    {
        self.flip_h = val;
    };

    define SetFlipV[self, val]
    {
        self.flip_v = val;
    };
};

class AnimatedSprite2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.animation = "default";
        self.playing = false;
        self.frame = 0;
    };

    define Play[self, anim_name]
    {
        self.animation = anim_name;
        self.playing = true;
    };

    define Stop[self]
    {
        self.playing = false;
    };
};

class MeshInstance3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.mesh_name = "";
        self.visible = true;
    };

    define SetMesh[self, m_name]
    {
        self.mesh_name = m_name;
    };
};

class Control[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.visible = true;
        self.disabled = false;
    };

    define GrabFocus[self]
    {
        GD_Print[f"Control.GrabFocus: f(self.name)"];
    };

    define ReleaseFocus[self]
    {
        GD_Print[f"Control.ReleaseFocus: f(self.name)"];
    };
};

class Label[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.text = "";
        self.visible = true;
    };

    define SetText[self, new_text]
    {
        self.text = new_text;
    };

    define GetText[self]
    {
        return[self.text];
    };
};

class Button[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.text = "";
        self.disabled = false;
        self.pressed = false;
    };

    define SetText[self, new_text]
    {
        self.text = new_text;
    };

    define SetDisabled[self, is_disabled]
    {
        self.disabled = is_disabled;
    };

    define IsPressed[self]
    {
        return[self.pressed];
    };
};

// ==================================================
// 14. Timer, Audio, PackedScene, Tween & File/Dir Access
// ==================================================

class Timer[name, wait_time, self]
{
    define _loadout_
    {
        self.name = name;
        self.wait_time = wait_time;
        self.one_shot = false;
        self.autostart = false;
        self.time_left = wait_time;
        self.stopped = true;
    };

    define Start[self, custom_wait]
    {
        self.time_left = custom_wait;
        self.stopped = false;
        timer.set[name: self.name | set: custom_wait];
    };

    define Stop[self]
    {
        self.stopped = true;
        timer.clear[name: self.name];
    };

    define IsStopped[self]
    {
        return[self.stopped];
    };

    define GetTimeLeft[self]
    {
        return[<timer | self.name>];
    };
};

class AudioStreamPlayer[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.playing = false;
        self.volume_db = 0.0;
        self.pitch_scale = 1.0;
    };

    define Play[self, from_pos]
    {
        self.playing = true;
        GD_Print[f"AudioStreamPlayer.Play: f(self.name) from=f(from_pos)"];
    };

    define Stop[self]
    {
        self.playing = false;
        GD_Print[f"AudioStreamPlayer.Stop: f(self.name)"];
    };

    define IsPlaying[self]
    {
        return[self.playing];
    };
};

class PackedScene[scene_path, self]
{
    define _loadout_
    {
        self.scene_path = scene_path;
    };

    define Instantiate[self]
    {
        return[Node["Instance", self.scene_path]];
    };
};

class Tween[target_name, self]
{
    define _loadout_
    {
        self.target_name = target_name;
        self.running = false;
    };

    define TweenProperty[self, prop_name, final_val, duration]
    {
        self.running = true;
        GD_Print[f"Tween.TweenProperty: target=f(self.target_name) prop=f(prop_name) to=f(final_val) dur=f(duration)"];
    };

    define Stop[self]
    {
        self.running = false;
    };
};

define FileAccess_Open[path, mode]
{
    if[mode == "read"] then
    {
        return[terminal.file[mode: "read" | path: path]];
    };
    return[terminal.file[mode: "write" | path: path | w: ""]];
};

define FileAccess_WriteAllText[path, text_content]
{
    return[terminal.file[mode: "write" | path: path | w: cast[text_content, str]]];
};

define FileAccess_ReadAllText[path]
{
    return[terminal.file[mode: "read" | path: path]];
};

define DirAccess_ListFiles[dir_path]
{
    return[terminal.command[f"ls -la f(dir_path)" | return_output: True]];
};
"""

for target in TARGETS:
    target.parent.mkdir(parents=True, exist_ok=True)
    current = target.read_text(encoding="utf-8") if target.exists() else ""
    if "Expanded Mathf Functions" not in current:
        target.write_text(current + EXPANDED_APPEND, encoding="utf-8")
        print(f"[patched] {target}")
    else:
        print(f"[already patched] {target}")
