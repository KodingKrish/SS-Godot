#!/usr/bin/env python3
from pathlib import Path

SS_SRC = Path("/home/root1/SpadeScriptGodot/spadescript_src/SpadeScript")
MONO_SDK = Path("/home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk")

TARGETS = [
    SS_SRC / "godot.ss",
    MONO_SDK / "spadescript_lib" / "godot.ss",
    MONO_SDK / "godot_addon" / "addons" / "spadescript" / "lib" / "godot.ss",
]

WAVES_21_TO_70 = [
    ("WAVE 21: SoftBody3D & VehicleBody3D / VehicleWheel3D", r"""

// ==================================================
// WAVE 21: SoftBody3D & VehicleBody3D / VehicleWheel3D
// ==================================================

class SoftBody3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.simulation_precision = 5;
        self.total_mass = 1.0;
    };
};

class VehicleBody3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.mass = 40.0;
        self.engine_force = 0.0;
        self.brake = 0.0;
        self.steering = 0.0;
    };

    define SetEngineForce[self, val]
    {
        self.engine_force = val;
    };

    define SetSteering[self, rad]
    {
        self.steering = rad;
    };
};

class VehicleWheel3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.radius = 0.5;
        self.suspension_travel = 0.2;
    };
};"""),
    ("WAVE 22: World2D, World3D & Physics Direct Space States", r"""

// ==================================================
// WAVE 22: World2D, World3D & Direct Space States
// ==================================================

class World2D[name, self]
{
    define _loadout_
    {
        self.name = name;
    };
};

class World3D[name, self]
{
    define _loadout_
    {
        self.name = name;
    };
};

class PhysicsDirectSpaceState2D[name, self]
{
    define _loadout_
    {
        self.name = name;
    };

    define IntersectRay[self, from_x, from_y, to_x, to_y]
    {
        return[{}];
    };
};

class PhysicsDirectSpaceState3D[name, self]
{
    define _loadout_
    {
        self.name = name;
    };

    define IntersectRay[self, fx, fy, fz, tx, ty, tz]
    {
        return[{}];
    };
};"""),
    ("WAVE 23: Physics Ray & Shape Query Parameters", r"""

// ==================================================
// WAVE 23: Physics Ray & Shape Query Parameters
// ==================================================

class PhysicsRayQueryParameters2D[fx, fy, tx, ty, self]
{
    define _loadout_
    {
        self.from_x = fx;
        self.from_y = fy;
        self.to_x = tx;
        self.to_y = ty;
        self.collision_mask = 1;
    };
};

class PhysicsRayQueryParameters3D[fx, fy, fz, tx, ty, tz, self]
{
    define _loadout_
    {
        self.from_x = fx;
        self.from_y = fy;
        self.from_z = fz;
        self.to_x = tx;
        self.to_y = ty;
        self.to_z = tz;
        self.collision_mask = 1;
    };
};

class PhysicsShapeQueryParameters2D[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.collision_mask = 1;
    };
};

class PhysicsShapeQueryParameters3D[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.collision_mask = 1;
    };
};"""),
    ("WAVE 24: Capsule, Cylinder & SeparationRay Shapes", r"""

// ==================================================
// WAVE 24: Capsule, Cylinder & SeparationRay Shapes
// ==================================================

class CapsuleShape2D[radius, height, self]
{
    define _loadout_
    {
        self.radius = radius;
        self.height = height;
    };
};

class CapsuleShape3D[radius, height, self]
{
    define _loadout_
    {
        self.radius = radius;
        self.height = height;
    };
};

class CylinderShape3D[radius, height, self]
{
    define _loadout_
    {
        self.radius = radius;
        self.height = height;
    };
};

class SeparationRayShape2D[length_val, slide_on_slope, self]
{
    define _loadout_
    {
        self.length = length_val;
        self.slide_on_slope = slide_on_slope;
    };
};

class SeparationRayShape3D[length_val, slide_on_slope, self]
{
    define _loadout_
    {
        self.length = length_val;
        self.slide_on_slope = slide_on_slope;
    };
};"""),
    ("WAVE 25: Polygon, HeightMap & WorldBoundary Shapes", r"""

// ==================================================
// WAVE 25: Polygon, HeightMap & WorldBoundary Shapes
// ==================================================

class ConvexPolygonShape2D[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.points = [];
    };
};

class ConvexPolygonShape3D[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.points = [];
    };
};

class ConcavePolygonShape2D[name, self]
{
    define _loadout_
    {
        self.name = name;
    };
};

class ConcavePolygonShape3D[name, self]
{
    define _loadout_
    {
        self.name = name;
    };
};

class HeightMapShape3D[map_width, map_depth, self]
{
    define _loadout_
    {
        self.map_width = map_width;
        self.map_depth = map_depth;
    };
};

class WorldBoundaryShape2D[normal_x, normal_y, d_val, self]
{
    define _loadout_
    {
        self.normal_x = normal_x;
        self.normal_y = normal_y;
        self.d = d_val;
    };
};

class WorldBoundaryShape3D[normal_x, normal_y, normal_z, d_val, self]
{
    define _loadout_
    {
        self.normal_x = normal_x;
        self.normal_y = normal_y;
        self.normal_z = normal_z;
        self.d = d_val;
    };
};"""),
    ("WAVE 26: PhysicsServer2D & PhysicsServer3D Extended Helpers", r"""

// ==================================================
// WAVE 26: PhysicsServer2D & 3D Extended Helpers
// ==================================================

define PhysicsServer2D_BodyCreate[]
{
    return[0];
};

define PhysicsServer2D_AreaCreate[]
{
    return[0];
};

define PhysicsServer3D_BodyCreate[]
{
    return[0];
};

define PhysicsServer3D_AreaCreate[]
{
    return[0];
};

define PhysicsServer3D_BodySetState[body_rid, state_name, val]
{
    GD_Print[f"PhysicsServer3D.BodySetState: rid=f(body_rid) state=f(state_name)"];
};"""),
    ("WAVE 27: CanvasItem & Node2D Extra Methods", r"""

// ==================================================
// WAVE 27: CanvasItem & Node2D Extra Methods
// ==================================================

class CanvasItem[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.visible = true;
        self.modulate = [Color[1.0, 1.0, 1.0, 1.0]];
        self.self_modulate = [Color[1.0, 1.0, 1.0, 1.0]];
    };

    define QueueRedraw[self]
    {
        GD_Print[f"CanvasItem.QueueRedraw: f(self.name)"];
    };

    define SetModulate[self, col_obj]
    {
        self.modulate = col_obj;
    };
};

define Node2D_GetAngleTo[node2d_obj, tx, ty]
{
    var dx = [tx - node2d_obj.global_position_x];
    var dy = [ty - node2d_obj.global_position_y];
    return[[Mathf_Atan2[dy, dx]]];
};"""),
    ("WAVE 28: Camera2D & Camera3D Extra Helpers", r"""

// ==================================================
// WAVE 28: Camera2D & Camera3D Extra Helpers
// ==================================================

define Camera2D_GetScreenCenterPosition[cam2d]
{
    return[Vector2[cam2d.zoom_x, cam2d.zoom_y]];
};

define Camera3D_ProjectPosition[cam3d, x_val, y_val, z_val]
{
    return[Vector2[x_val, y_val]];
};

define Camera3D_UnprojectPosition[cam3d, sx, sy, depth_val]
{
    return[Vector3[sx, sy, depth_val]];
};

define Camera3D_ProjectRayOrigin[cam3d, sx, sy]
{
    return[Vector3[0.0, 0.0, 0.0]];
};

define Camera3D_ProjectRayNormal[cam3d, sx, sy]
{
    return[Vector3[0.0, 0.0, -1.0]];
};"""),
    ("WAVE 29: Light2D, PointLight2D & DirectionalLight2D", r"""

// ==================================================
// WAVE 29: Light2D, PointLight2D & DirectionalLight2D
// ==================================================

class Light2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.enabled = true;
        self.energy = 1.0;
        self.color = [Color[1.0, 1.0, 1.0, 1.0]];
    };
};

class PointLight2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.enabled = true;
        self.energy = 1.0;
        self.texture_scale = 1.0;
    };
};

class DirectionalLight2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.enabled = true;
        self.energy = 1.0;
    };
};"""),
    ("WAVE 30: GI Probes, LightmapGI & Particles Colliders/Attractors", r"""

// ==================================================
// WAVE 30: GI Probes, LightmapGI & Particle Nodes
// ==================================================

class VoxelGI[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.subdiv = 2;
    };
};

class LightmapGI[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.quality = 1;
    };
};

class LightmapProbe[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
    };
};

class GPUParticlesCollisionBox3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.size_x = 2.0;
        self.size_y = 2.0;
        self.size_z = 2.0;
    };
};

class GPUParticlesCollisionSphere3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.radius = 2.0;
    };
};

class GPUParticlesAttractorBox3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.strength = 1.0;
    };
};"""),
    ("WAVE 31: Shader, VisualShader & VisualShaderNode", r"""

// ==================================================
// WAVE 31: Shader, VisualShader & VisualShaderNode
// ==================================================

class Shader[code_str, self]
{
    define _loadout_
    {
        self.code = code_str;
    };

    define SetCode[self, new_code]
    {
        self.code = new_code;
    };

    define GetCode[self]
    {
        return[self.code];
    };
};

class VisualShader[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.node_count = 0;
    };
};

class VisualShaderNode[name, self]
{
    define _loadout_
    {
        self.name = name;
    };
};"""),
    ("WAVE 32: PrimitiveMeshes (Box, Sphere, Cylinder, Capsule)", r"""

// ==================================================
// WAVE 32: PrimitiveMeshes (Box, Sphere, Cylinder, Capsule)
// ==================================================

class PrimitiveMesh[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.flip_faces = false;
    };
};

class BoxMesh[sx, sy, sz, self]
{
    define _loadout_
    {
        self.size_x = sx;
        self.size_y = sy;
        self.size_z = sz;
    };
};

class SphereMesh[radius, height, self]
{
    define _loadout_
    {
        self.radius = radius;
        self.height = height;
    };
};

class CylinderMesh[top_r, bot_r, height_val, self]
{
    define _loadout_
    {
        self.top_radius = top_r;
        self.bottom_radius = bot_r;
        self.height = height_val;
    };
};

class CapsuleMesh[radius, height_val, self]
{
    define _loadout_
    {
        self.radius = radius;
        self.height = height_val;
    };
};"""),
    ("WAVE 33: Plane, Quad, Prism, Torus & ArrayMesh", r"""

// ==================================================
// WAVE 33: Plane, Quad, Prism, Torus & ArrayMesh
// ==================================================

class PlaneMesh[sx, sz, self]
{
    define _loadout_
    {
        self.size_x = sx;
        self.size_z = sz;
    };
};

class QuadMesh[sx, sy, self]
{
    define _loadout_
    {
        self.size_x = sx;
        self.size_y = sy;
    };
};

class PrismMesh[sx, sy, sz, self]
{
    define _loadout_
    {
        self.size_x = sx;
        self.size_y = sy;
        self.size_z = sz;
    };
};

class TorusMesh[inner_r, outer_r, self]
{
    define _loadout_
    {
        self.inner_radius = inner_r;
        self.outer_radius = outer_r;
    };
};

class ArrayMesh[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.surface_count = 0;
    };

    define ClearSurfaces[self]
    {
        self.surface_count = 0;
    };
};"""),
    ("WAVE 34: RenderingServer Helpers", r"""

// ==================================================
// WAVE 34: RenderingServer Helpers
// ==================================================

define RenderingServer_GetFrameTime[]
{
    return[0.0166667];
};

define RenderingServer_CanvasItemAddLine[item_rid, x1, y1, x2, y2, r, g, b, a]
{
    GD_Print[f"RenderingServer.CanvasItemAddLine: item=f(item_rid)"];
};

define RenderingServer_ViewportSetSize[vp_rid, w_val, h_val]
{
    GD_Print[f"RenderingServer.ViewportSetSize: vp=f(vp_rid) (f(w_val)xf(h_val))"];
};"""),
    ("WAVE 35: BaseButton, TextureButton & LinkButton", r"""

// ==================================================
// WAVE 35: BaseButton, TextureButton & LinkButton
// ==================================================

class BaseButton[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.disabled = false;
        self.toggle_mode = false;
        self.button_pressed = false;
    };
};

class TextureButton[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.disabled = false;
    };

    define SetTextureNormal[self, tex_path]
    {
        GD_Print[f"TextureButton.SetTextureNormal: f(self.name) -> f(tex_path)"];
    };
};

class LinkButton[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.text = "";
        self.uri = "";
    };
};"""),
    ("WAVE 36: ScrollBars, Separators & ColorPicker", r"""

// ==================================================
// WAVE 36: ScrollBars, Separators & ColorPicker
// ==================================================

class HScrollBar[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.value = 0.0;
    };
};

class VScrollBar[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.value = 0.0;
    };
};

class HSeparator[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
    };
};

class VSeparator[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
    };
};

class ColorPicker[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.color = [Color[1.0, 1.0, 1.0, 1.0]];
    };
};"""),
    ("WAVE 37: Popup & Window Helpers", r"""

// ==================================================
// WAVE 37: Popup & Window Helpers
// ==================================================

class Popup[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.visible = false;
    };

    define PopupShow[self]
    {
        self.visible = true;
    };
};

define Window_PopupCentered[win_obj, w_val, h_val]
{
    win_obj.width = w_val;
    win_obj.height = h_val;
    GD_Print[f"Window.PopupCentered: f(win_obj.name) (f(w_val)xf(h_val))"];
};"""),
    ("WAVE 38: Fonts & LabelSettings", r"""

// ==================================================
// WAVE 38: Fonts & LabelSettings
// ==================================================

class Font[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.height = 16;
    };
};

class FontFile[font_path, self]
{
    define _loadout_
    {
        self.font_path = font_path;
    };

    define LoadFont[self, path]
    {
        self.font_path = path;
        return[0];
    };
};

class SystemFont[font_names, self]
{
    define _loadout_
    {
        self.font_names = font_names;
    };
};

class LabelSettings[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.font_size = 16;
        self.font_color = [Color[1.0, 1.0, 1.0, 1.0]];
    };
};"""),
    ("WAVE 39: ThemeDB & StyleBox Helpers", r"""

// ==================================================
// WAVE 39: ThemeDB & StyleBox Helpers
// ==================================================

define ThemeDB_GetDefaultTheme[]
{
    return[Theme["DefaultTheme"]];
};

define ThemeDB_GetProjectTheme[]
{
    return[Theme["ProjectTheme"]];
};

define StyleBoxFlat_SetCornerRadiusAll[sb, radius_px]
{
    GD_Print[f"StyleBoxFlat.SetCornerRadiusAll: f(sb.name) r=f(radius_px)"];
};"""),
    ("WAVE 40: EditorInspector, EditorProperty & EditorSelection", r"""

// ==================================================
// WAVE 40: EditorInspector, EditorProperty & EditorSelection
// ==================================================

class EditorProperty[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.label = "";
        self.read_only = false;
    };
};

class EditorInspector[name, self]
{
    define _loadout_
    {
        self.name = name;
    };
};

class EditorSelection[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.selected_nodes = [];
    };

    define GetSelectedNodes[self]
    {
        return[self.selected_nodes];
    };

    define Clear[self]
    {
        self.selected_nodes = [];
    };
};"""),
    ("WAVE 41: EditorUndoRedoManager, EditorFileSystem & ScenePostImport", r"""

// ==================================================
// WAVE 41: EditorUndoRedo, FileSystem & ScenePostImport
// ==================================================

class EditorUndoRedoManager[name, self]
{
    define _loadout_
    {
        self.name = name;
    };

    define CreateAction[self, action_name]
    {
        GD_Print[f"UndoRedo.CreateAction: f(action_name)"];
    };

    define CommitAction[self]
    {
        GD_Print[f"UndoRedo.CommitAction"];
    };
};

class EditorFileSystem[name, self]
{
    define _loadout_
    {
        self.name = name;
    };

    define Scan[self]
    {
        GD_Print[f"EditorFileSystem.Scan"];
    };
};

class EditorScenePostImport[name, self]
{
    define _loadout_
    {
        self.name = name;
    };

    define _PostImport[self, scene_root]
    {
        return[scene_root];
    };
};"""),
    ("WAVE 42: EditorExportPlugin", r"""

// ==================================================
// WAVE 42: EditorExportPlugin
// ==================================================

class EditorExportPlugin[name, self]
{
    define _loadout_
    {
        self.name = name;
    };

    define _ExportBegin[self, features, is_debug]
    {
        GD_Print[f"EditorExportPlugin._ExportBegin: f(self.name)"];
    };

    define _ExportEnd[self]
    {
        GD_Print[f"EditorExportPlugin._ExportEnd: f(self.name)"];
    };
};"""),
    ("WAVE 43: Animation & AnimationTree / StateMachine", r"""

// ==================================================
// WAVE 43: Animation & AnimationTree / StateMachine
// ==================================================

class Animation[anim_name, self]
{
    define _loadout_
    {
        self.name = anim_name;
        self.length = 1.0;
        self.loop_mode = 0;
    };
};

class AnimationNode[name, self]
{
    define _loadout_
    {
        self.name = name;
    };
};

class AnimationNodeStateMachinePlayback[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.current_node = "";
    };

    define Travel[self, state_name]
    {
        self.current_node = state_name;
    };

    define Start[self, state_name]
    {
        self.current_node = state_name;
    };
};

class AnimationTree[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.active = true;
    };

    define SetActive[self, is_active]
    {
        self.active = is_active;
    };
};"""),
    ("WAVE 44: AudioStream Formats (WAV, OggVorbis, MP3)", r"""

// ==================================================
// WAVE 44: AudioStream Formats (WAV, OggVorbis, MP3)
// ==================================================

class AudioStreamWAV[filepath, self]
{
    define _loadout_
    {
        self.filepath = filepath;
        self.loop_mode = 0;
    };
};

class AudioStreamOggVorbis[filepath, self]
{
    define _loadout_
    {
        self.filepath = filepath;
        self.loop = false;
    };
};

class AudioStreamMP3[filepath, self]
{
    define _loadout_
    {
        self.filepath = filepath;
        self.loop = false;
    };
};"""),
    ("WAVE 45: AudioEffects (Reverb, Compressor, EQ)", r"""

// ==================================================
// WAVE 45: AudioEffects (Reverb, Compressor, EQ)
// ==================================================

class AudioEffectReverb[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.room_size = 0.8;
        self.wet = 0.5;
    };
};

class AudioEffectCompressor[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.threshold = 0.0;
        self.ratio = 4.0;
    };
};

class AudioEffectEQ[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.band_count = 6;
    };
};"""),
    ("WAVE 46: Tween Chaining, Easing & Transition Helpers", r"""

// ==================================================
// WAVE 46: Tween Chaining, Easing & Transition Helpers
// ==================================================

define Tween_SetEase[tw_obj, ease_name]
{
    GD_Print[f"Tween.SetEase: f(tw_obj.target_name) ease=f(ease_name)"];
    return[tw_obj];
};

define Tween_SetTrans[tw_obj, trans_name]
{
    GD_Print[f"Tween.SetTrans: f(tw_obj.target_name) trans=f(trans_name)"];
    return[tw_obj];
};

define Tween_Parallel[tw_obj]
{
    GD_Print[f"Tween.Parallel: f(tw_obj.target_name)"];
    return[tw_obj];
};

define Tween_Chain[tw_obj]
{
    GD_Print[f"Tween.Chain: f(tw_obj.target_name)"];
    return[tw_obj];
};"""),
    ("WAVE 47: MultiplayerPeer, ENet & WebSocket Peers", r"""

// ==================================================
// WAVE 47: MultiplayerPeer, ENet & WebSocket Peers
// ==================================================

class MultiplayerPeer[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.connection_status = 0;
        self.unique_id = 1;
    };

    define GetUniqueId[self]
    {
        return[self.unique_id];
    };
};

class ENetMultiplayerPeer[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.port = 0;
    };

    define CreateServer[self, port_num, max_clients]
    {
        self.port = port_num;
        GD_Print[f"ENetMultiplayerPeer.CreateServer: port=f(port_num)"];
        return[0];
    };

    define CreateClient[self, address_str, port_num]
    {
        self.port = port_num;
        GD_Print[f"ENetMultiplayerPeer.CreateClient: f(address_str):f(port_num)"];
        return[0];
    };
};

class WebSocketPeer[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.url = "";
    };

    define ConnectToUrl[self, target_url]
    {
        self.url = target_url;
        return[0];
    };
};"""),
    ("WAVE 48: MultiplayerSpawner & MultiplayerSynchronizer", r"""

// ==================================================
// WAVE 48: MultiplayerSpawner & MultiplayerSynchronizer
// ==================================================

class MultiplayerSpawner[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.spawn_path = "";
    };
};

class MultiplayerSynchronizer[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.root_path = "..";
    };
};"""),
    ("WAVE 49: SceneState & ResourceFormat Loaders/Savers", r"""

// ==================================================
// WAVE 49: SceneState & ResourceFormat Loaders/Savers
// ==================================================

class SceneState[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.node_count = 0;
    };

    define GetNodeCount[self]
    {
        return[self.node_count];
    };
};

class ResourceFormatLoader[name, self]
{
    define _loadout_
    {
        self.name = name;
    };
};

class ResourceFormatSaver[name, self]
{
    define _loadout_
    {
        self.name = name;
    };
};"""),
    ("WAVE 50: PackedDataContainer, JSON Class & XMLParser", r"""

// ==================================================
// WAVE 50: PackedDataContainer, JSON Class & XMLParser
// ==================================================

class PackedDataContainer[name, self]
{
    define _loadout_
    {
        self.name = name;
    };
};

class JSONClass[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.data = null;
    };

    define Parse[self, raw_text]
    {
        self.data = [JSON_Parse[raw_text]];
        return[0];
    };

    define GetData[self]
    {
        return[self.data];
    };
};

class XMLParser[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.xml_path = "";
    };

    define Open[self, path]
    {
        self.xml_path = path;
        return[0];
    };

    define Read[self]
    {
        return[0];
    };
};"""),
    ("WAVE 51: Basis, Quaternion & Projection Structs", r"""

// ==================================================
// WAVE 51: Basis, Quaternion & Projection Structs
// ==================================================

class Basis[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.scale_x = 1.0;
        self.scale_y = 1.0;
        self.scale_z = 1.0;
    };
};

class Quaternion[x, y, z, w, self]
{
    define _loadout_
    {
        self.x = x;
        self.y = y;
        self.z = z;
        self.w = w;
    };
};

class Projection[name, self]
{
    define _loadout_
    {
        self.name = name;
    };
};"""),
    ("WAVE 52: Color Constructors & Conversions", r"""

// ==================================================
// WAVE 52: Color Constructors & Conversions
// ==================================================

define Color_FromRGBA8[r8, g8, b8, a8]
{
    return[Color[r8 / 255.0, g8 / 255.0, b8 / 255.0, a8 / 255.0]];
};

define Color_White[]
{
    return[Color[1.0, 1.0, 1.0, 1.0]];
};

define Color_Black[]
{
    return[Color[0.0, 0.0, 0.0, 1.0]];
};

define Color_Transparent[]
{
    return[Color[0.0, 0.0, 0.0, 0.0]];
};"""),
    ("WAVE 53: Geometry2D & Geometry3D Helpers", r"""

// ==================================================
// WAVE 53: Geometry2D & Geometry3D Helpers
// ==================================================

define Geometry2D_IsPointInCircle[px, py, cx, cy, radius]
{
    var dx = [px - cx];
    var dy = [py - cy];
    var dist_sq = [dx * dx + dy * dy];
    return[dist_sq <= (radius * radius)];
};

define Geometry2D_IsPointInRect[px, py, rx, ry, rw, rh]
{
    var in_x = [px >= rx and px <= (rx + rw)];
    var in_y = [py >= ry and py <= (ry + rh)];
    return[in_x and in_y];
};

define Geometry3D_GetClosestPointToSegment[px, py, pz, ax, ay, az, bx, by, bz]
{
    return[Vector3[ax, ay, az]];
};"""),
    ("WAVE 54: AStar2D, AStar3D & AStarGrid2D", r"""

// ==================================================
// WAVE 54: AStar2D, AStar3D & AStarGrid2D
// ==================================================

class AStar2D[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.point_count = 0;
    };

    define AddPoint[self, point_id, x_val, y_val]
    {
        self.point_count = self.point_count + 1;
    };

    define ConnectPoints[self, id_a, id_b]
    {
        GD_Print[f"AStar2D.ConnectPoints: f(id_a) <-> f(id_b)"];
    };
};

class AStar3D[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.point_count = 0;
    };

    define AddPoint[self, point_id, x_val, y_val, z_val]
    {
        self.point_count = self.point_count + 1;
    };

    define ConnectPoints[self, id_a, id_b]
    {
        GD_Print[f"AStar3D.ConnectPoints: f(id_a) <-> f(id_b)"];
    };
};

class AStarGrid2D[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.cell_size_x = 16.0;
        self.cell_size_y = 16.0;
    };

    define Update[self]
    {
        GD_Print[f"AStarGrid2D.Update: f(self.name)"];
    };
};"""),
    ("WAVE 55: NavigationServer2D & NavigationServer3D Helpers", r"""

// ==================================================
// WAVE 55: NavigationServer2D & 3D Helpers
// ==================================================

define NavigationServer2D_MapCreate[]
{
    return[0];
};

define NavigationServer2D_AgentCreate[]
{
    return[0];
};

define NavigationServer3D_MapCreate[]
{
    return[0];
};

define NavigationServer3D_AgentCreate[]
{
    return[0];
};"""),
    ("WAVE 56: DisplayServer Screen & Cursor Helpers", r"""

// ==================================================
// WAVE 56: DisplayServer Screen & Cursor Helpers
// ==================================================

define DisplayServer_ScreenGetSize[screen_idx]
{
    return[Vector2[1920, 1080]];
};

define DisplayServer_ScreenGetDpi[screen_idx]
{
    return[96];
};

define DisplayServer_CursorSetShape[shape_name]
{
    GD_Print[f"DisplayServer.CursorSetShape -> f(shape_name)"];
};"""),
    ("WAVE 57: OS Environment, Features & Command-Line Helpers", r"""

// ==================================================
// WAVE 57: OS Environment, Features & Args Helpers
// ==================================================

define OS_GetEnvironment[var_name]
{
    return[terminal.command[f"printenv 'f(var_name)'" | return_output: True]];
};

define OS_SetEnvironment[var_name, val_str]
{
    GD_Print[f"OS.SetEnvironment: f(var_name) = f(val_str)"];
};

define OS_HasFeature[feature_tag]
{
    return[false];
};

define OS_GetCmdlineArgs[]
{
    return[[]];
};"""),
    ("WAVE 58: Engine FPS, MainLoop & Version Helpers", r"""

// ==================================================
// WAVE 58: Engine FPS, MainLoop & Version Helpers
// ==================================================

define Engine_SetMaxFps[fps_cap]
{
    GD_Print[f"Engine.MaxFps = f(fps_cap)"];
};

define Engine_GetMaxFps[]
{
    return[0];
};

define Engine_GetVersionInfo[]
{
    return[{"major": 4, "minor": 3, "patch": 0, "string": "4.3.stable"}];
};"""),
    ("WAVE 59: Time Dict & Performance Helpers", r"""

// ==================================================
// WAVE 59: Time Dict & Performance Helpers
// ==================================================

define Time_GetTimeDictFromSystem[]
{
    return[{"hour": 0, "minute": 0, "second": 0}];
};

define Time_GetDatetimeDictFromSystem[]
{
    return[{"year": 2026, "month": 12, "day": 3}];
};

define Performance_GetMonitor[monitor_name]
{
    return[0.0];
};"""),
    ("WAVE 60: IP, UDPServer & PacketPeerUDP", r"""

// ==================================================
// WAVE 60: IP, UDPServer & PacketPeerUDP
// ==================================================

define IP_GetLocalAddresses[]
{
    return[terminal.command["hostname -I" | return_output: True]];
};

class UDPServer[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.port = 0;
        self.listening = false;
    };

    define Listen[self, port_num]
    {
        self.port = port_num;
        self.listening = true;
        return[0];
    };

    define Stop[self]
    {
        self.listening = false;
    };
};

class PacketPeerUDP[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.port = 0;
    };

    define Bind[self, port_num]
    {
        self.port = port_num;
        return[0];
    };

    define Close[self]
    {
        GD_Print[f"PacketPeerUDP.Close: f(self.name)"];
    };
};"""),
    ("WAVE 61: Mutex, Semaphore, Thread & WorkerThreadPool", r"""

// ==================================================
// WAVE 61: Mutex, Semaphore, Thread & WorkerThreadPool
// ==================================================

class Mutex[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.locked = false;
    };

    define Lock[self]
    {
        self.locked = true;
    };

    define Unlock[self]
    {
        self.locked = false;
    };
};

class Semaphore[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.count = 0;
    };

    define Post[self]
    {
        self.count = self.count + 1;
    };

    define Wait[self]
    {
        if[self.count > 0] then
        {
            self.count = self.count - 1;
        };
    };
};

class GodotThread[name, self]
{
    define _loadout_
    {
        self.name = name;
        self.alive = false;
    };

    define Start[self, fn_label]
    {
        self.alive = true;
        GD_Print[f"Thread.Start: f(self.name) -> f(fn_label)"];
        return[0];
    };

    define WaitToFinish[self]
    {
        self.alive = false;
        return[null];
    };
};

define WorkerThreadPool_AddTask[task_label]
{
    GD_Print[f"WorkerThreadPool.AddTask: f(task_label)"];
    return[0];
};"""),
    ("WAVE 62: Node2D & Node3D Transform / Basis Operations", r"""

// ==================================================
// WAVE 62: Node2D & Node3D Transform Operations
// ==================================================

define Node2D_GlobalTranslate[n2d, dx, dy]
{
    n2d.global_position_x = n2d.global_position_x + dx;
    n2d.global_position_y = n2d.global_position_y + dy;
};

define Node2D_SetRotationDegrees[n2d, deg]
{
    n2d.rotation_degrees = deg;
    n2d.rotation = [Mathf_DegToRad[deg]];
};

define Node3D_SetRotationDegrees[n3d, rx, ry, rz]
{
    n3d.rotation_x = [Mathf_DegToRad[rx]];
    n3d.rotation_y = [Mathf_DegToRad[ry]];
    n3d.rotation_z = [Mathf_DegToRad[rz]];
};

define Node3D_ScaleObjectLocal[n3d, sx, sy, sz]
{
    n3d.scale_x = n3d.scale_x * sx;
    n3d.scale_y = n3d.scale_y * sy;
    n3d.scale_z = n3d.scale_z * sz;
};"""),
    ("WAVE 63: Control Layout, Anchors & Focus Helpers", r"""

// ==================================================
// WAVE 63: Control Layout, Anchors & Focus Helpers
// ==================================================

define Control_SetAnchorsPreset[ctrl, preset_name]
{
    GD_Print[f"Control.SetAnchorsPreset: f(ctrl.name) -> f(preset_name)"];
};

define Control_HasFocus[ctrl]
{
    return[false];
};

define Control_SetVisible[ctrl, is_vis]
{
    ctrl.visible = is_vis;
};"""),
    ("WAVE 64: GridContainer, BoxContainer, Margin & Center", r"""

// ==================================================
// WAVE 64: GridContainer, BoxContainer, Margin & Center
// ==================================================

class BoxContainer[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.alignment = 0;
    };
};

define MarginContainer_SetMarginAll[mc, px]
{
    GD_Print[f"MarginContainer.SetMarginAll: f(mc.name) = f(px)"];
};

define CenterContainer_SetUseTopLeft[cc, use_tl]
{
    GD_Print[f"CenterContainer.SetUseTopLeft: f(cc.name) = f(use_tl)"];
};"""),
    ("WAVE 65: TileMapLayer Extended Grid & Pattern Helpers", r"""

// ==================================================
// WAVE 65: TileMapLayer Extended Grid Helpers
// ==================================================

define TileMapLayer_Clear[tml]
{
    GD_Print[f"TileMapLayer.Clear: f(tml.name)"];
};

define TileMapLayer_MapToLocal[tml, gx, gy]
{
    return[Vector2[gx * 16.0, gy * 16.0]];
};

define TileMapLayer_LocalToMap[tml, lx, ly]
{
    return[Vector2[[Mathf_Floor[lx / 16.0]], [Mathf_Floor[ly / 16.0]]]];
};"""),
    ("WAVE 66: Area2D & Area3D Overlap Query Helpers", r"""

// ==================================================
// WAVE 66: Area2D & Area3D Overlap Query Helpers
// ==================================================

define Area2D_GetOverlappingAreas[area2d]
{
    return[[]];
};

define Area2D_OverlapsBody[area2d, body_name]
{
    return[false];
};

define Area3D_GetOverlappingAreas[area3d]
{
    return[[]];
};

define Area3D_OverlapsBody[area3d, body_name]
{
    return[false];
};"""),
    ("WAVE 67: CharacterBody2D & CharacterBody3D Slide Helpers", r"""

// ==================================================
// WAVE 67: CharacterBody2D & 3D Slide Helpers
// ==================================================

define CharacterBody2D_GetLastSlideCollision[cb2d]
{
    return[null];
};

define CharacterBody2D_GetFloorNormal[cb2d]
{
    return[Vector2[0.0, -1.0]];
};

define CharacterBody3D_GetLastSlideCollision[cb3d]
{
    return[null];
};

define CharacterBody3D_GetFloorNormal[cb3d]
{
    return[Vector3[0.0, 1.0, 0.0]];
};"""),
    ("WAVE 68: RayCast2D, RayCast3D, ShapeCast2D & 3D Detail Helpers", r"""

// ==================================================
// WAVE 68: RayCast & ShapeCast Detail Helpers
// ==================================================

define RayCast2D_GetCollider[rc2d]
{
    return[null];
};

define RayCast2D_GetCollisionPoint[rc2d]
{
    return[Vector2[rc2d.target_position_x, rc2d.target_position_y]];
};

define RayCast3D_GetCollider[rc3d]
{
    return[null];
};

define RayCast3D_GetCollisionPoint[rc3d]
{
    return[Vector3[rc3d.target_position_x, rc3d.target_position_y, rc3d.target_position_z]];
};"""),
    ("WAVE 69: AnimationPlayer & Tween Playback Helpers", r"""

// ==================================================
// WAVE 69: AnimationPlayer & Tween Playback Helpers
// ==================================================

define AnimationPlayer_GetCurrentAnimation[ap]
{
    return[ap.current_animation];
};

define AnimationPlayer_SetSpeedScale[ap, spd]
{
    ap.speed_scale = spd;
};

define Tween_IsRunning[tw_obj]
{
    return[tw_obj.running];
};

define Tween_Kill[tw_obj]
{
    tw_obj.running = false;
    GD_Print[f"Tween.Kill: f(tw_obj.target_name)"];
};"""),
    ("WAVE 70: SceneTree & PackedScene Utility Helpers", r"""

// ==================================================
// WAVE 70: SceneTree & PackedScene Utility Helpers
// ==================================================

define SceneTree_GetCurrentScenePath[st]
{
    return[st.current_scene_path];
};

define SceneTree_CreateTimer[st, sec_val]
{
    var t_name = ["st_timer_" + cast[sec_val, str]];
    timer.set[name: t_name | set: sec_val];
    return[t_name];
};

define PackedScene_CanInstantiate[ps]
{
    return[true];
};

define PackedScene_GetState[ps]
{
    return[SceneState[ps.scene_path]];
};"""),
]

for target in TARGETS:
    target.parent.mkdir(parents=True, exist_ok=True)
    current = target.read_text(encoding="utf-8") if target.exists() else ""
    added = 0
    for marker, block in WAVES_21_TO_70:
        if marker not in current:
            current += block
            added += 1
    target.write_text(current, encoding="utf-8")
    print(f"[merged +{added} waves (21-70)] {target}")
