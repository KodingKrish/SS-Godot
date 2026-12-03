#!/usr/bin/env python3
from pathlib import Path

SS_SRC = Path("/home/root1/SpadeScriptGodot/spadescript_src/SpadeScript")
MONO_SDK = Path("/home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk")

TARGETS = [
    SS_SRC / "godot.ss",
    MONO_SDK / "spadescript_lib" / "godot.ss",
    MONO_SDK / "godot_addon" / "addons" / "spadescript" / "lib" / "godot.ss",
]

WAVES_11_TO_20 = [
    ("WAVE 11: PhysicsServers & 2D/3D Joints", r"""

// ==================================================
// WAVE 11: PhysicsServers & 2D/3D Joints
// ==================================================

define PhysicsServer2D_AreaSetSpace[area_rid, space_rid]
{
    GD_Print[f"PhysicsServer2D.AreaSetSpace: area=f(area_rid) space=f(space_rid)"];
};

define PhysicsServer3D_BodySetSpace[body_rid, space_rid]
{
    GD_Print[f"PhysicsServer3D.BodySetSpace: body=f(body_rid) space=f(space_rid)"];
};

class Joint2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.node_a = "";
        self.node_b = "";
        self.bias = 0.0;
    };
};

class Joint3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.node_a = "";
        self.node_b = "";
    };
};

class ConeTwistJoint3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.swing_span = 0.785398;
        self.twist_span = 0.785398;
    };
};

class HingeJoint3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.angular_limit_enabled = false;
    };
};

class SliderJoint3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.linear_limit_upper = 1.0;
        self.linear_limit_lower = -1.0;
    };
};

class Generic6DOFJoint3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.linear_limit_x_enabled = true;
    };
};"""),
    ("WAVE 12: Materials & Textures", r"""

// ==================================================
// WAVE 12: Materials & Textures
// ==================================================

class ShaderMaterial[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.shader_path = "";
    };

    define SetShaderParameter[self, param_name, val]
    {
        GD_Print[f"ShaderMaterial.SetShaderParameter: f(self.name).f(param_name) = f(val)"];
    };
};

class StandardMaterial3D[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.albedo_color = [Color[1.0, 1.0, 1.0, 1.0]];
        self.roughness = 1.0;
        self.metallic = 0.0;
    };

    define SetAlbedoColor[self, col_obj]
    {
        self.albedo_color = col_obj;
    };

    define SetRoughness[self, r_val]
    {
        self.roughness = r_val;
    };

    define SetMetallic[self, m_val]
    {
        self.metallic = m_val;
    };
};

class CanvasItemMaterial[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.blend_mode = 0;
        self.light_mode = 0;
    };
};

class Texture2D[path, self]
{
    define _loadout_
    {
        self.path = path;
        self.width = 0;
        self.height = 0;
    };

    define GetWidth[self]
    {
        return[self.width];
    };

    define GetHeight[self]
    {
        return[self.height];
    };
};

class ImageTexture[path, self]
{
    define _loadout_
    {
        self.path = path;
        self.width = 0;
        self.height = 0;
    };

    define SetSize[self, w_val, h_val]
    {
        self.width = w_val;
        self.height = h_val;
    };
};

class ViewportTexture[viewport_path, self]
{
    define _loadout_
    {
        self.viewport_path = viewport_path;
    };
};"""),
    ("WAVE 13: InputEvents & Shortcuts", r"""

// ==================================================
// WAVE 13: InputEvents & Shortcuts
// ==================================================

class InputEvent[device, self]
{
    define _loadout_
    {
        self.device = device;
    };

    define IsActionPressed[self, action_name]
    {
        return[<key | action_name, is_held>];
    };

    define IsActionJustPressed[self, action_name]
    {
        return[<key | action_name, was_pressed>];
    };
};

class InputEventKey[keycode, pressed, self]
{
    define _loadout_
    {
        self.keycode = keycode;
        self.pressed = pressed;
    };
};

class InputEventMouseButton[button_index, pressed, self]
{
    define _loadout_
    {
        self.button_index = button_index;
        self.pressed = pressed;
    };
};

class InputEventMouseMotion[rel_x, rel_y, self]
{
    define _loadout_
    {
        self.relative_x = rel_x;
        self.relative_y = rel_y;
    };
};

class InputEventJoypadButton[button_index, pressed, self]
{
    define _loadout_
    {
        self.button_index = button_index;
        self.pressed = pressed;
    };
};

class InputEventJoypadMotion[axis, axis_value, self]
{
    define _loadout_
    {
        self.axis = axis;
        self.axis_value = axis_value;
    };
};

class Shortcut[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.events = [];
    };
};"""),
    ("WAVE 14: AudioStreams, Polygons, Lines & Mesh Tools", r"""

// ==================================================
// WAVE 14: AudioStreams, Polygons, Lines & Mesh Tools
// ==================================================

class AudioStream[stream_path, self]
{
    define _loadout_
    {
        self.stream_path = stream_path;
        self.length = 0.0;
    };

    define GetLength[self]
    {
        return[self.length];
    };
};

class AudioBusLayout[bus_count, self]
{
    define _loadout_
    {
        self.bus_count = bus_count;
    };

    define GetBusCount[self]
    {
        return[self.bus_count];
    };
};

class Polygon2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.color = [Color[1.0, 1.0, 1.0, 1.0]];
        self.points = [];
    };

    define SetColor[self, col_obj]
    {
        self.color = col_obj;
    };
};

class Line2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.width = 10.0;
        self.points = [];
    };

    define AddPoint[self, px, py]
    {
        self.points.append[Vector2[px, py]];
    };

    define ClearPoints[self]
    {
        self.points = [];
    };
};

class SurfaceTool[primitive_type, self]
{
    define _loadout_
    {
        self.primitive_type = primitive_type;
    };

    define Begin[self, prim]
    {
        self.primitive_type = prim;
    };

    define AddVertex[self, vx, vy, vz]
    {
        GD_Print[f"SurfaceTool.AddVertex: (f(vx), f(vy), f(vz))"];
    };
};

class MeshDataTool[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.vertex_count = 0;
    };

    define GetVertexCount[self]
    {
        return[self.vertex_count];
    };
};

class ImmediateMesh[name, self]
{
    define _loadout_
    {
        self.name = name;
    };

    define ClearSurfaces[self]
    {
        GD_Print[f"ImmediateMesh.ClearSurfaces: f(self.name)"];
    };
};"""),
    ("WAVE 15: FlowContainers, AspectRatioContainer & Graph Nodes", r"""

// ==================================================
// WAVE 15: FlowContainers, AspectRatio & Graph Nodes
// ==================================================

class HFlowContainer[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.visible = true;
    };
};

class VFlowContainer[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.visible = true;
    };
};

class AspectRatioContainer[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.ratio = 1.0;
    };

    define SetRatio[self, r_val]
    {
        self.ratio = r_val;
    };
};

class GraphNode[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.title = name;
        self.selected = false;
    };

    define SetTitle[self, t_val]
    {
        self.title = t_val;
    };
};

class GraphEdit[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.zoom = 1.0;
    };

    define ConnectNode[self, from_node, from_port, to_node, to_port]
    {
        GD_Print[f"GraphEdit.ConnectNode: f(from_node):f(from_port) -> f(to_node):f(to_port)"];
    };
};"""),
    ("WAVE 16: MultiMesh, Occluders & NavigationRegions", r"""

// ==================================================
// WAVE 16: MultiMesh, Occluders & NavigationRegions
// ==================================================

class MultiMesh[instance_count, self]
{
    define _loadout_
    {
        self.instance_count = instance_count;
    };

    define SetInstanceCount[self, count_val]
    {
        self.instance_count = count_val;
    };
};

class MultiMeshInstance2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
    };
};

class MultiMeshInstance3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
    };
};

class LightOccluder2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.occluder_light_mask = 1;
    };
};

class OccluderInstance3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.bake_mask = 4294967295;
    };
};

class NavigationRegion2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.enabled = true;
    };

    define BakeNavigationPolygon[self]
    {
        GD_Print[f"NavigationRegion2D.BakeNavigationPolygon: f(self.name)"];
    };
};

class NavigationRegion3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.enabled = true;
    };

    define BakeNavigationMesh[self]
    {
        GD_Print[f"NavigationRegion3D.BakeNavigationMesh: f(self.name)"];
    };
};"""),
    ("WAVE 17: XR Nodes & CameraFeed", r"""

// ==================================================
// WAVE 17: XR Nodes & CameraFeed
// ==================================================

class XRNode3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.tracker_name = "";
    };

    define GetIsActive[self]
    {
        return[false];
    };
};

class XROrigin3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.world_scale = 1.0;
    };
};

class XRCamera3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.fov = 90.0;
    };
};

class XRController3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.tracker = "left_hand";
    };

    define IsButtonPressed[self, btn_name]
    {
        return[false];
    };
};

class CameraFeed[feed_name, self]
{
    define _loadout_
    {
        self.feed_name = feed_name;
        self.feed_is_active = false;
    };
};"""),
    ("WAVE 18: ConfigFile, RNG, Expression, RegEx, Crypto & TCP", r"""

// ==================================================
// WAVE 18: ConfigFile, RNG, Expression, RegEx & TCP
// ==================================================

class ConfigFile[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.filepath = "";
    };

    define Load[self, path]
    {
        self.filepath = path;
        return[0];
    };

    define Save[self, path]
    {
        self.filepath = path;
        return[0];
    };

    define SetValue[self, section, key, val]
    {
        GD_Print[f"ConfigFile.SetValue: [f(section)] f(key) = f(val)"];
    };

    define GetValue[self, section, key]
    {
        return[null];
    };
};

class RandomNumberGenerator[seed_val, self]
{
    define _loadout_
    {
        self.seed = seed_val;
    };

    define Randi[self]
    {
        return[<random[0, 2147483647]>];
    };

    define RandfRange[self, from_val, to_val]
    {
        return[<random[from_val, to_val]>];
    };
};

class Expression[expr_str, self]
{
    define _loadout_
    {
        self.expr_str = expr_str;
    };

    define Parse[self, source_str]
    {
        self.expr_str = source_str;
        return[0];
    };

    define Execute[self]
    {
        return[null];
    };
};

class RegEx[pattern_str, self]
{
    define _loadout_
    {
        self.pattern = pattern_str;
    };

    define Compile[self, pat]
    {
        self.pattern = pat;
        return[0];
    };
};

class CryptoKey[name, self]
{
    define _loadout_
    {
        self.name = name;
    };
};

class X509Certificate[name, self]
{
    define _loadout_
    {
        self.name = name;
    };
};

class StreamPeerTCP[host, port, self]
{
    define _loadout_
    {
        self.host = host;
        self.port = port;
        self.connected = false;
    };

    define ConnectToHost[self, h_str, p_num]
    {
        self.host = h_str;
        self.port = p_num;
        self.connected = true;
        return[0];
    };

    define DisconnectFromHost[self]
    {
        self.connected = false;
    };
};"""),
    ("WAVE 19: Rect2, Plane, AABB & Transform Helpers", r"""

// ==================================================
// WAVE 19: Rect2, Plane, AABB & Transform Helpers
// ==================================================

class Rect2[pos_x, pos_y, size_x, size_y, self]
{
    define _loadout_
    {
        self.x = pos_x;
        self.y = pos_y;
        self.width = size_x;
        self.height = size_y;
    };

    define HasPoint[self, px, py]
    {
        var in_x = [px >= self.x and px <= (self.x + self.width)];
        var in_y = [py >= self.y and py <= (self.y + self.height)];
        return[in_x and in_y];
    };
};

class Plane[normal_x, normal_y, normal_z, d_val, self]
{
    define _loadout_
    {
        self.normal_x = normal_x;
        self.normal_y = normal_y;
        self.normal_z = normal_z;
        self.d = d_val;
    };
};

class AABB[pos_x, pos_y, pos_z, size_x, size_y, size_z, self]
{
    define _loadout_
    {
        self.x = pos_x;
        self.y = pos_y;
        self.z = pos_z;
        self.size_x = size_x;
        self.size_y = size_y;
        self.size_z = size_z;
    };
};

define Transform2D_Identity[]
{
    return[{"origin_x": 0.0, "origin_y": 0.0, "rotation": 0.0, "scale_x": 1.0, "scale_y": 1.0}];
};

define Transform3D_Identity[]
{
    return[{"origin_x": 0.0, "origin_y": 0.0, "origin_z": 0.0, "basis_scale_x": 1.0, "basis_scale_y": 1.0, "basis_scale_z": 1.0}];
};"""),
    ("WAVE 20: EditorPlugin, EditorInterface, Script, Resource & Theme", r"""

// ==================================================
// WAVE 20: EditorPlugin, EditorInterface, Script, Resource & Theme
// ==================================================

class Resource[res_path, self]
{
    define _loadout_
    {
        self.path = res_path;
        self.resource_name = "";
    };

    define GetPath[self]
    {
        return[self.path];
    };
};

class Script[script_path, self]
{
    define _loadout_
    {
        self.path = script_path;
    };
};

class Theme[theme_name, self]
{
    define _loadout_
    {
        self.name = theme_name;
    };
};

class StyleBoxFlat[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.bg_color = [Color[0.2, 0.2, 0.2, 1.0]];
    };

    define SetBgColor[self, col_obj]
    {
        self.bg_color = col_obj;
    };
};

class EditorScript[name, self]
{
    define _loadout_
    {
        self.name = name;
    };

    define _Run[self]
    {
        GD_Print[f"EditorScript._Run: f(self.name)"];
    };
};

class EditorInterface[name, self]
{
    define _loadout_
    {
        self.name = name;
    };

    define GetEditedSceneRoot[self]
    {
        return[null];
    };

    define SaveScene[self]
    {
        GD_Print[f"EditorInterface.SaveScene: f(self.name)"];
    };
};

class EditorPlugin[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.enabled = true;
    };

    define _EnterTree[self]
    {
        GD_Print[f"EditorPlugin._EnterTree: f(self.name)"];
    };

    define _ExitTree[self]
    {
        GD_Print[f"EditorPlugin._ExitTree: f(self.name)"];
    };
};"""),
]

for target in TARGETS:
    target.parent.mkdir(parents=True, exist_ok=True)
    current = target.read_text(encoding="utf-8") if target.exists() else ""
    added_count = 0
    for marker, block in WAVES_11_TO_20:
        if marker not in current:
            current += block
            added_count += 1
    target.write_text(current, encoding="utf-8")
    print(f"[merged +{added_count} waves (11-20)] {target}")
