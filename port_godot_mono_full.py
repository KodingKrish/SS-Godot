#!/usr/bin/env python3
from pathlib import Path

SS_SRC = Path("/home/root1/SpadeScriptGodot/spadescript_src/SpadeScript")
MONO_SDK = Path("/home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk")

TARGETS = [
    SS_SRC / "godot.ss",
    MONO_SDK / "spadescript_lib" / "godot.ss",
    MONO_SDK / "godot_addon" / "addons" / "spadescript" / "lib" / "godot.ss",
]

FULL_MONO_GODOT_SS = r"""// SpadeScript Port of Godot C# (Mono) API Conventions

// ==================================================
// 1. GD Static Class Helpers (Print / Error / Random)
// ==================================================

define GD_Print[msg]
{
    write["[GD.Print] " + cast[msg, str]];
};

define GD_PrintS[a, b]
{
    write["[GD.PrintS] " + cast[a, str] + " " + cast[b, str]];
};

define GD_PrintT[a, b]
{
    write["[GD.PrintT] " + cast[a, str] + "\t" + cast[b, str]];
};

define GD_PrintErr[msg]
{
    write["\x1b[1;31m[GD.PrintErr] " + cast[msg, str] + "\x1b[0m"];
};

define GD_PrintRich[bbcode_msg]
{
    write["[GD.PrintRich] " + cast[bbcode_msg, str]];
};

define GD_PushWarning[msg]
{
    write["\x1b[1;33m[GD.PushWarning] " + cast[msg, str] + "\x1b[0m"];
};

define GD_PushError[msg]
{
    write["\x1b[1;31m[GD.PushError] " + cast[msg, str] + "\x1b[0m"];
};

define GD_Randi[]
{
    return[<random[0, 2147483647]>];
};

define GD_RandRange[from_val, to_val]
{
    return[<random[from_val, to_val]>];
};

// ==================================================
// 2. Mathf Helpers
// ==================================================

define Mathf_Clamp[val, min_val, max_val]
{
    if[val < min_val] then
    {
        return[min_val];
    };
    if[val > max_val] then
    {
        return[max_val];
    };
    return[val];
};

define Mathf_Lerp[a, b, weight]
{
    return[a + (b - a) * weight];
};

define Mathf_DegToRad[deg]
{
    return[deg * 0.017453292519943295];
};

define Mathf_RadToDeg[rad]
{
    return[rad * 57.29577951308232];
};

define Mathf_Abs[val]
{
    if[val < 0] then
    {
        return[0 - val];
    };
    return[val];
};

// ==================================================
// 3. Input Singleton Helpers
// ==================================================

define Input_IsActionPressed[action_name]
{
    return[<key | action_name, is_held>];
};

define Input_IsActionJustPressed[action_name]
{
    return[<key | action_name, was_pressed>];
};

define Input_IsKeyPressed[key_name]
{
    return[<key | key_name, is_held>];
};

define Input_GetAxis[negative_action, positive_action]
{
    var neg = [0];
    var pos = [0];
    if[<key | negative_action, is_held>] then
    {
        neg = [1];
    };
    if[<key | positive_action, is_held>] then
    {
        pos = [1];
    };
    return[pos - neg];
};

define Input_GetVector[neg_x, pos_x, neg_y, pos_y]
{
    var vx = [Input_GetAxis[neg_x, pos_x]];
    var vy = [Input_GetAxis[neg_y, pos_y]];
    return[{"x": vx, "y": vy}];
};

define Input_GetMousePosition[]
{
    return[{"x": <Mouse | x>, "y": <Mouse | y>}];
};

define Input_SetMouseMode[mode_name]
{
    GD_Print[f"Input.MouseMode = f(mode_name)"];
};

define Input_GetMouseMode[]
{
    return["Visible"];
};

// ==================================================
// 4. OS & ResourceLoader / ResourceSaver
// ==================================================

define OS_GetTicksMsec[]
{
    return[terminal.command["date +%s%3N" | return_output: True]];
};

define OS_GetName[]
{
    return[terminal.command["uname -s" | return_output: True]];
};

define OS_Execute[path, args_str]
{
    return[terminal.command[path + " " + args_str | return_output: True]];
};

define ResourceLoader_Load[path]
{
    return[terminal.file[mode: "read" | path: path]];
};

define ResourceLoader_Exists[path]
{
    return[terminal.file[mode: "read" | path: path]];
};

define ResourceSaver_Save[resource_data, path]
{
    return[terminal.file[mode: "write" | path: path | w: cast[resource_data, str]]];
};

// ==================================================
// 5. SceneTree Class
// ==================================================

class SceneTree[current_scene_path, self]
{
    define _loadout_
    {
        self.current_scene_path = current_scene_path;
        self.paused = false;
        self.root_name = "root";
    };

    define GetRoot[self]
    {
        return[self.root_name];
    };

    define ChangeSceneToFile[self, filepath]
    {
        self.current_scene_path = filepath;
        GD_Print[f"SceneTree.ChangeSceneToFile -> f(filepath)"];
        return[0];
    };

    define ReloadCurrentScene[self]
    {
        GD_Print[f"SceneTree.ReloadCurrentScene -> f(self.current_scene_path)"];
        return[0];
    };

    define Quit[self, exit_code]
    {
        GD_Print[f"SceneTree.Quit(f(exit_code))"];
        return[exit_code];
    };

    define SetPaused[self, is_paused]
    {
        self.paused = is_paused;
    };

    define IsPaused[self]
    {
        return[self.paused];
    };
};

// ==================================================
// 6. Node Class (Godot C# Node API Port)
// ==================================================

class Node[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.parent_path = "";
        self.owner_path = "";
        self.children = [];
        self.groups = [];
        self.inside_tree = true;
        self.node_ready = false;
        self.process_enabled = true;
        self.physics_process_enabled = true;
        self.process_input_enabled = true;
        self.process_unhandled_input_enabled = true;
    };

    define _EnterTree[self]
    {
        self.inside_tree = true;
    };

    define _Ready[self]
    {
        self.node_ready = true;
    };

    define _Process[self, delta]
    {
        return[delta];
    };

    define _PhysicsProcess[self, delta]
    {
        return[delta];
    };

    define _Input[self, event_info]
    {
        return[event_info];
    };

    define _UnhandledInput[self, event_info]
    {
        return[event_info];
    };

    define _ExitTree[self]
    {
        self.inside_tree = false;
    };

    define GetNode[self, node_path]
    {
        GD_Print[f"Node.GetNode: owner=f(self.name) path=f(node_path)"];
        return[node_path];
    };

    define GetNodeOrNull[self, node_path]
    {
        GD_Print[f"Node.GetNodeOrNull: owner=f(self.name) path=f(node_path)"];
        return[node_path];
    };

    define HasNode[self, node_path]
    {
        return[false];
    };

    define GetParent[self]
    {
        return[self.parent_path];
    };

    define SetParentPath[self, p_path]
    {
        self.parent_path = p_path;
    };

    define GetPath[self]
    {
        return[self.path];
    };

    define GetChild[self, idx]
    {
        return[self.children];
    };

    define GetChildCount[self]
    {
        return[0];
    };

    define GetChildren[self]
    {
        return[self.children];
    };

    define FindChild[self, pattern]
    {
        return[pattern];
    };

    define FindParent[self, pattern]
    {
        return[pattern];
    };

    define AddChild[self, child_node]
    {
        self.children.append[child_node];
        GD_Print[f"Node.AddChild: f(self.name) + f(child_node)"];
    };

    define AddSibling[self, sibling_node]
    {
        GD_Print[f"Node.AddSibling: f(self.name) ~ f(sibling_node)"];
    };

    define RemoveChild[self, child_node]
    {
        GD_Print[f"Node.RemoveChild: f(self.name) - f(child_node)"];
    };

    define Reparent[self, new_parent_path]
    {
        self.parent_path = new_parent_path;
        GD_Print[f"Node.Reparent: f(self.name) -> f(new_parent_path)"];
    };

    define QueueFree[self]
    {
        self.process_enabled = false;
        self.physics_process_enabled = false;
        self.inside_tree = false;
        GD_Print[f"Node.QueueFree: f(self.name)"];
    };

    define Duplicate[self]
    {
        return[self.name + "_Copy"];
    };

    define AddToGroup[self, group_name]
    {
        self.groups.append[group_name];
    };

    define RemoveFromGroup[self, group_name]
    {
        GD_Print[f"Node.RemoveFromGroup: f(group_name)"];
    };

    define IsInGroup[self, group_name]
    {
        return[false];
    };

    define GetGroups[self]
    {
        return[self.groups];
    };

    define IsInsideTree[self]
    {
        return[self.inside_tree];
    };

    define IsNodeReady[self]
    {
        return[self.node_ready];
    };

    define SetProcess[self, enabled]
    {
        self.process_enabled = enabled;
    };

    define IsProcessing[self]
    {
        return[self.process_enabled];
    };

    define SetPhysicsProcess[self, enabled]
    {
        self.physics_process_enabled = enabled;
    };

    define IsPhysicsProcessing[self]
    {
        return[self.physics_process_enabled];
    };

    define SetProcessInput[self, enabled]
    {
        self.process_input_enabled = enabled;
    };

    define SetProcessUnhandledInput[self, enabled]
    {
        self.process_unhandled_input_enabled = enabled;
    };

    define GetProcessDeltaTime[self]
    {
        return[0.0166667];
    };

    define GetPhysicsProcessDeltaTime[self]
    {
        return[0.0166667];
    };

    define GetTree[self]
    {
        return[SceneTree[self.path]];
    };

    define EmitSignal[self, signal_name, arg1]
    {
        GD_Print[f"Node.EmitSignal: f(self.name)::f(signal_name)(f(arg1))"];
    };

    define CallDeferred[self, method_name, arg1]
    {
        GD_Print[f"Node.CallDeferred: f(self.name).f(method_name)(f(arg1))"];
    };
};

// ==================================================
// 7. Node2D Class (Godot C# Node2D API Port)
// ==================================================

class Node2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.position_x = 0.0;
        self.position_y = 0.0;
        self.global_position_x = 0.0;
        self.global_position_y = 0.0;
        self.rotation = 0.0;
        self.rotation_degrees = 0.0;
        self.scale_x = 1.0;
        self.scale_y = 1.0;
        self.skew = 0.0;
        self.visible = true;
        self.z_index = 0;
    };

    define _Ready[self]
    {
        GD_Print[f"Node2D._Ready: f(self.name)"];
    };

    define _Process[self, delta]
    {
        return[delta];
    };

    define _PhysicsProcess[self, delta]
    {
        return[delta];
    };

    define GetNode[self, node_path]
    {
        return[node_path];
    };

    define GetPosition[self]
    {
        return[{"x": self.position_x, "y": self.position_y}];
    };

    define SetPosition[self, x_val, y_val]
    {
        self.position_x = x_val;
        self.position_y = y_val;
        self.global_position_x = x_val;
        self.global_position_y = y_val;
    };

    define GetGlobalPosition[self]
    {
        return[{"x": self.global_position_x, "y": self.global_position_y}];
    };

    define SetGlobalPosition[self, x_val, y_val]
    {
        self.global_position_x = x_val;
        self.global_position_y = y_val;
        self.position_x = x_val;
        self.position_y = y_val;
    };

    define Translate[self, dx, dy]
    {
        self.position_x = self.position_x + dx;
        self.position_y = self.position_y + dy;
        self.global_position_x = self.global_position_x + dx;
        self.global_position_y = self.global_position_y + dy;
    };

    define Rotate[self, radians]
    {
        self.rotation = self.rotation + radians;
        self.rotation_degrees = [Mathf_RadToDeg[self.rotation]];
    };

    define MoveLocalX[self, delta_x]
    {
        self.position_x = self.position_x + delta_x;
    };

    define MoveLocalY[self, delta_y]
    {
        self.position_y = self.position_y + delta_y;
    };

    define LookAt[self, target_x, target_y]
    {
        GD_Print[f"Node2D.LookAt: f(self.name) -> (f(target_x), f(target_y))"];
    };

    define Show[self]
    {
        self.visible = true;
    };

    define Hide[self]
    {
        self.visible = false;
    };

    define IsVisibleInTree[self]
    {
        return[self.visible];
    };

    define QueueFree[self]
    {
        self.visible = false;
        GD_Print[f"Node2D.QueueFree: f(self.name)"];
    };
};

// ==================================================
// 8. Node3D Class (Godot C# Node3D API Port)
// ==================================================

class Node3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.position_x = 0.0;
        self.position_y = 0.0;
        self.position_z = 0.0;
        self.global_position_x = 0.0;
        self.global_position_y = 0.0;
        self.global_position_z = 0.0;
        self.rotation_x = 0.0;
        self.rotation_y = 0.0;
        self.rotation_z = 0.0;
        self.scale_x = 1.0;
        self.scale_y = 1.0;
        self.scale_z = 1.0;
        self.visible = true;
    };

    define _Ready[self]
    {
        GD_Print[f"Node3D._Ready: f(self.name)"];
    };

    define _Process[self, delta]
    {
        return[delta];
    };

    define _PhysicsProcess[self, delta]
    {
        return[delta];
    };

    define GetNode[self, node_path]
    {
        return[node_path];
    };

    define GetPosition[self]
    {
        return[{"x": self.position_x, "y": self.position_y, "z": self.position_z}];
    };

    define SetPosition[self, x_val, y_val, z_val]
    {
        self.position_x = x_val;
        self.position_y = y_val;
        self.position_z = z_val;
        self.global_position_x = x_val;
        self.global_position_y = y_val;
        self.global_position_z = z_val;
    };

    define GetGlobalPosition[self]
    {
        return[{"x": self.global_position_x, "y": self.global_position_y, "z": self.global_position_z}];
    };

    define SetGlobalPosition[self, x_val, y_val, z_val]
    {
        self.global_position_x = x_val;
        self.global_position_y = y_val;
        self.global_position_z = z_val;
        self.position_x = x_val;
        self.position_y = y_val;
        self.position_z = z_val;
    };

    define Translate[self, dx, dy, dz]
    {
        self.position_x = self.position_x + dx;
        self.position_y = self.position_y + dy;
        self.position_z = self.position_z + dz;
        self.global_position_x = self.global_position_x + dx;
        self.global_position_y = self.global_position_y + dy;
        self.global_position_z = self.global_position_z + dz;
    };

    define GlobalTranslate[self, dx, dy, dz]
    {
        self.global_position_x = self.global_position_x + dx;
        self.global_position_y = self.global_position_y + dy;
        self.global_position_z = self.global_position_z + dz;
    };

    define RotateX[self, radians]
    {
        self.rotation_x = self.rotation_x + radians;
    };

    define RotateY[self, radians]
    {
        self.rotation_y = self.rotation_y + radians;
    };

    define RotateZ[self, radians]
    {
        self.rotation_z = self.rotation_z + radians;
    };

    define LookAt[self, target_x, target_y, target_z]
    {
        GD_Print[f"Node3D.LookAt: f(self.name) -> (f(target_x), f(target_y), f(target_z))"];
    };

    define Show[self]
    {
        self.visible = true;
    };

    define Hide[self]
    {
        self.visible = false;
    };

    define IsVisibleInTree[self]
    {
        return[self.visible];
    };

    define QueueFree[self]
    {
        self.visible = false;
        GD_Print[f"Node3D.QueueFree: f(self.name)"];
    };
};

// ==================================================
// 9. Timers & Events
// ==================================================

define GodotTimer_Start[timer_name, duration]
{
    timer.set[name: timer_name | set: duration];
};

define GodotTimer_Read[timer_name]
{
    return[<timer | timer_name>];
};

define GodotTimer_Stop[timer_name]
{
    timer.clear[name: timer_name];
};

event ["ready"];
event ["process"];
event ["physics_process"];
event ["input"];
event ["unhandled_input"];
""".lstrip("\n")

for target in TARGETS:
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(FULL_MONO_GODOT_SS, encoding="utf-8")
    print(f"[wrote] {target}")
