#!/usr/bin/env python3
from pathlib import Path

SS_SRC = Path("/home/root1/SpadeScriptGodot/spadescript_src/SpadeScript")
MONO_SDK = Path("/home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk")

TARGETS = [
    SS_SRC / "godot.ss",
    MONO_SDK / "spadescript_lib" / "godot.ss",
    MONO_SDK / "godot_addon" / "addons" / "spadescript" / "lib" / "godot.ss",
]

WAVES_71_TO_120 = [
    ("WAVE 71: PhysicalBone3D & 3D Joint Helpers", r"""

// ==================================================
// WAVE 71: PhysicalBone3D & 3D Joint Helpers
// ==================================================

class PhysicalBone3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.mass = 1.0;
        self.simulate_physics = false;
    };
};

define HingeJoint3D_SetAngularLimitEnabled[hj, enabled_val]
{
    hj.angular_limit_enabled = enabled_val;
};

define SliderJoint3D_SetLinearLimits[sj, lower_val, upper_val]
{
    sj.linear_limit_lower = lower_val;
    sj.linear_limit_upper = upper_val;
};"""),
    ("WAVE 72: ShapeCast2D & ShapeCast3D Helpers", r"""

// ==================================================
// WAVE 72: ShapeCast2D & ShapeCast3D Helpers
// ==================================================

define ShapeCast2D_GetCollider[sc2d]
{
    return[null];
};

define ShapeCast2D_GetCollisionPoint[sc2d]
{
    return[Vector2[sc2d.target_position_x, sc2d.target_position_y]];
};

define ShapeCast3D_GetCollider[sc3d]
{
    return[null];
};

define ShapeCast3D_GetCollisionPoint[sc3d]
{
    return[Vector3[sc3d.target_position_x, sc3d.target_position_y, sc3d.target_position_z]];
};"""),
    ("WAVE 73: NavigationAgent2D & 3D Velocity Helpers", r"""

// ==================================================
// WAVE 73: NavigationAgent2D & 3D Velocity Helpers
// ==================================================

define NavigationAgent2D_SetVelocity[na2d, vx, vy]
{
    GD_Print[f"NavigationAgent2D.SetVelocity: f(na2d.name) (f(vx), f(vy))"];
};

define NavigationAgent2D_GetTargetPosition[na2d]
{
    return[Vector2[na2d.target_x, na2d.target_y]];
};

define NavigationAgent3D_SetVelocity[na3d, vx, vy, vz]
{
    GD_Print[f"NavigationAgent3D.SetVelocity: f(na3d.name) (f(vx), f(vy), f(vz))"];
};

define NavigationAgent3D_GetTargetPosition[na3d]
{
    return[Vector3[na3d.target_x, na3d.target_y, na3d.target_z]];
};"""),
    ("WAVE 74: RigidBody2D & RigidBody3D Velocity/Freeze Helpers", r"""

// ==================================================
// WAVE 74: RigidBody2D & 3D Velocity/Freeze Helpers
// ==================================================

define RigidBody2D_SetFreeze[rb2d, is_frozen]
{
    rb2d.freeze = is_frozen;
};

define RigidBody2D_GetLinearVelocity[rb2d]
{
    return[Vector2[rb2d.linear_velocity_x, rb2d.linear_velocity_y]];
};

define RigidBody3D_SetFreeze[rb3d, is_frozen]
{
    rb3d.freeze = is_frozen;
};

define RigidBody3D_GetLinearVelocity[rb3d]
{
    return[Vector3[rb3d.linear_velocity_x, rb3d.linear_velocity_y, rb3d.linear_velocity_z]];
};"""),
    ("WAVE 75: StaticBody2D & StaticBody3D Helpers", r"""

// ==================================================
// WAVE 75: StaticBody2D & StaticBody3D Helpers
// ==================================================

define StaticBody2D_GetConstantLinearVelocity[sb2d]
{
    return[Vector2[sb2d.constant_linear_velocity_x, sb2d.constant_linear_velocity_y]];
};

define StaticBody3D_GetConstantLinearVelocity[sb3d]
{
    return[Vector3[sb3d.constant_linear_velocity_x, sb3d.constant_linear_velocity_y, sb3d.constant_linear_velocity_z]];
};"""),
    ("WAVE 76: AnimatableBody2D & 3D Sync Helpers", r"""

// ==================================================
// WAVE 76: AnimatableBody2D & 3D Sync Helpers
// ==================================================

define AnimatableBody2D_SetSyncToPhysics[ab2d, sync_val]
{
    ab2d.sync_to_physics = sync_val;
};

define AnimatableBody3D_SetSyncToPhysics[ab3d, sync_val]
{
    ab3d.sync_to_physics = sync_val;
};"""),
    ("WAVE 77: PinJoint2D & DampedSpringJoint2D Helpers", r"""

// ==================================================
// WAVE 77: PinJoint2D & DampedSpringJoint2D Helpers
// ==================================================

define PinJoint2D_GetSoftness[pj2d]
{
    return[pj2d.softness];
};

define DampedSpringJoint2D_SetStiffness[dsj2d, stiff_val]
{
    dsj2d.stiffness = stiff_val;
};

define DampedSpringJoint2D_GetLength[dsj2d]
{
    return[dsj2d.length];
};"""),
    ("WAVE 78: SpringArm3D Helpers", r"""

// ==================================================
// WAVE 78: SpringArm3D Helpers
// ==================================================

define SpringArm3D_SetMargin[sa3d, margin_val]
{
    sa3d.margin = margin_val;
};

define SpringArm3D_GetSpringLength[sa3d]
{
    return[sa3d.spring_length];
};"""),
    ("WAVE 79: CollisionShape2D & 3D Helpers", r"""

// ==================================================
// WAVE 79: CollisionShape2D & 3D Helpers
// ==================================================

define CollisionShape2D_IsDisabled[cs2d]
{
    return[cs2d.disabled];
};

define CollisionShape3D_IsDisabled[cs3d]
{
    return[cs3d.disabled];
};"""),
    ("WAVE 80: VehicleBody3D & VehicleWheel3D Helpers", r"""

// ==================================================
// WAVE 80: VehicleBody3D & VehicleWheel3D Helpers
// ==================================================

define VehicleBody3D_SetBrake[vb3d, brake_val]
{
    vb3d.brake = brake_val;
};

define VehicleWheel3D_SetRadius[vw3d, r_val]
{
    vw3d.radius = r_val;
};"""),
    ("WAVE 81: 3D Lights Helpers (Directional, Omni, Spot)", r"""

// ==================================================
// WAVE 81: 3D Lights Helpers
// ==================================================

define DirectionalLight3D_SetShadowEnabled[dl3d, enabled_val]
{
    dl3d.shadow_enabled = enabled_val;
};

define OmniLight3D_SetEnergy[ol3d, val]
{
    ol3d.energy = val;
};

define SpotLight3D_SetEnergy[sl3d, val]
{
    sl3d.energy = val;
};"""),
    ("WAVE 82: 2D Lights Helpers (Light2D, Point, Directional)", r"""

// ==================================================
// WAVE 82: 2D Lights Helpers
// ==================================================

define Light2D_SetEnergy[l2d, val]
{
    l2d.energy = val;
};

define PointLight2D_SetTextureScale[pl2d, scale_val]
{
    pl2d.texture_scale = scale_val;
};

define DirectionalLight2D_SetEnergy[dl2d, val]
{
    dl2d.energy = val;
};"""),
    ("WAVE 83: VoxelGI & LightmapGI Helpers", r"""

// ==================================================
// WAVE 83: VoxelGI & LightmapGI Helpers
// ==================================================

define VoxelGI_Bake[vgi]
{
    GD_Print[f"VoxelGI.Bake: f(vgi.name)"];
};

define LightmapGI_SetQuality[lmgi, q_val]
{
    lmgi.quality = q_val;
};"""),
    ("WAVE 84: Particle Colliders & Attractors Helpers", r"""

// ==================================================
// WAVE 84: Particle Colliders & Attractors Helpers
// ==================================================

define GPUParticlesCollisionSphere3D_SetRadius[pcs3d, r_val]
{
    pcs3d.radius = r_val;
};

define GPUParticlesAttractorBox3D_SetStrength[pab3d, s_val]
{
    pab3d.strength = s_val;
};"""),
    ("WAVE 85: ShaderMaterial & StandardMaterial3D Helpers", r"""

// ==================================================
// WAVE 85: ShaderMaterial & StandardMaterial3D Helpers
// ==================================================

define ShaderMaterial_SetShaderPath[sm, s_path]
{
    sm.shader_path = s_path;
};

define StandardMaterial3D_GetAlbedoColor[mat3d]
{
    return[mat3d.albedo_color];
};"""),
    ("WAVE 86: CanvasItemMaterial & ViewportTexture Helpers", r"""

// ==================================================
// WAVE 86: CanvasItemMaterial & ViewportTexture Helpers
// ==================================================

define CanvasItemMaterial_SetBlendMode[cim, mode_val]
{
    cim.blend_mode = mode_val;
};

define ViewportTexture_GetViewportPath[vt]
{
    return[vt.viewport_path];
};"""),
    ("WAVE 87: MeshInstance3D & PrimitiveMesh Helpers", r"""

// ==================================================
// WAVE 87: MeshInstance3D & PrimitiveMesh Helpers
// ==================================================

define MeshInstance3D_SetVisible[mi3d, is_vis]
{
    mi3d.visible = is_vis;
};

define PrimitiveMesh_SetFlipFaces[pm, flip_val]
{
    pm.flip_faces = flip_val;
};"""),
    ("WAVE 88: ArrayMesh, SurfaceTool & ImmediateMesh Helpers", r"""

// ==================================================
// WAVE 88: ArrayMesh, SurfaceTool & ImmediateMesh Helpers
// ==================================================

define ArrayMesh_GetSurfaceCount[am]
{
    return[am.surface_count];
};

define SurfaceTool_Commit[st]
{
    return[ArrayMesh["CommittedMesh"]];
};

define ImmediateMesh_Clear[im]
{
    GD_Print[f"ImmediateMesh.Clear: f(im.name)"];
};"""),
    ("WAVE 89: Sprite2D & AnimatedSprite2D Helpers", r"""

// ==================================================
// WAVE 89: Sprite2D & AnimatedSprite2D Helpers
// ==================================================

define Sprite2D_SetTexturePath[sp2d, tex_p]
{
    sp2d.texture_path = tex_p;
};

define AnimatedSprite2D_SetFrame[asp2d, frame_idx]
{
    asp2d.frame = frame_idx;
};

define AnimatedSprite2D_GetAnimation[asp2d]
{
    return[asp2d.animation];
};"""),
    ("WAVE 90: Texture2D & ImageTexture Helpers", r"""

// ==================================================
// WAVE 90: Texture2D & ImageTexture Helpers
// ==================================================

define Texture2D_GetPath[t2d]
{
    return[t2d.path];
};

define ImageTexture_GetSize[it]
{
    return[Vector2[it.width, it.height]];
};"""),
    ("WAVE 91: Label, RichTextLabel & LineEdit Helpers", r"""

// ==================================================
// WAVE 91: Label, RichTextLabel & LineEdit Helpers
// ==================================================

define Label_SetVisible[lbl, is_vis]
{
    lbl.visible = is_vis;
};

define RichTextLabel_GetText[rtl]
{
    return[rtl.text];
};

define LineEdit_SetPlaceholderText[le, ph_text]
{
    le.placeholder_text = ph_text;
};"""),
    ("WAVE 92: TextEdit & CodeEdit Helpers", r"""

// ==================================================
// WAVE 92: TextEdit & CodeEdit Helpers
// ==================================================

define TextEdit_SetEditable[te, is_edit]
{
    te.editable = is_edit;
};

define CodeEdit_SetLineNumbers[ce, enabled_val]
{
    ce.gutters_draw_line_numbers = enabled_val;
};"""),
    ("WAVE 93: Button, CheckBox, CheckButton & OptionButton Helpers", r"""

// ==================================================
// WAVE 93: Button, CheckBox, CheckButton & OptionButton Helpers
// ==================================================

define CheckBox_GetText[cb]
{
    return[cb.text];
};

define CheckButton_GetText[cbtn]
{
    return[cbtn.text];
};

define OptionButton_Clear[ob]
{
    ob.options = [];
    ob.selected = -1;
};"""),
    ("WAVE 94: MenuButton & ColorPickerButton Helpers", r"""

// ==================================================
// WAVE 94: MenuButton & ColorPickerButton Helpers
// ==================================================

define MenuButton_SetDisabled[mb, is_dis]
{
    mb.disabled = is_dis;
};

define ColorPickerButton_SetColorRGBA[cpb, r, g, b, a]
{
    cpb.color = [Color[r, g, b, a]];
};"""),
    ("WAVE 95: Sliders, SpinBox & ProgressBar Helpers", r"""

// ==================================================
// WAVE 95: Sliders, SpinBox & ProgressBar Helpers
// ==================================================

define HSlider_GetValue[hs]
{
    return[hs.value];
};

define VSlider_GetValue[vs]
{
    return[vs.value];
};

define SpinBox_GetValue[sb]
{
    return[sb.value];
};

define ProgressBar_SetRange[pb, min_v, max_v]
{
    pb.min_value = min_v;
    pb.max_value = max_v;
};"""),
    ("WAVE 96: TabContainer, TabBar & ScrollContainer Helpers", r"""

// ==================================================
// WAVE 96: TabContainer, TabBar & ScrollContainer Helpers
// ==================================================

define TabContainer_GetTabCount[tc]
{
    return[0];
};

define TabBar_GetTabCount[tb]
{
    return[tb.tab_count];
};

define ScrollContainer_GetScrollHorizontal[sc]
{
    return[sc.scroll_horizontal];
};"""),
    ("WAVE 97: HSplitContainer & VSplitContainer Helpers", r"""

// ==================================================
// WAVE 97: HSplitContainer & VSplitContainer Helpers
// ==================================================

define HSplitContainer_GetSplitOffset[hsc]
{
    return[hsc.split_offset];
};

define VSplitContainer_GetSplitOffset[vsc]
{
    return[vsc.split_offset];
};"""),
    ("WAVE 98: Dialogs & Popups Helpers", r"""

// ==================================================
// WAVE 98: Dialogs & Popups Helpers
// ==================================================

define AcceptDialog_SetText[ad, txt]
{
    ad.dialog_text = txt;
};

define ConfirmationDialog_SetText[cd, txt]
{
    cd.dialog_text = txt;
};

define FileDialog_GetCurrentDir[fd]
{
    return[fd.current_dir];
};

define PopupMenu_IsVisible[pm]
{
    return[pm.visible];
};"""),
    ("WAVE 99: Fonts, LabelSettings & Theme Helpers", r"""

// ==================================================
// WAVE 99: Fonts, LabelSettings & Theme Helpers
// ==================================================

define Font_GetHeight[fnt]
{
    return[fnt.height];
};

define LabelSettings_SetFontSize[ls, sz]
{
    ls.font_size = sz;
};

define Theme_GetName[thm]
{
    return[thm.name];
};"""),
    ("WAVE 100: EditorPlugin, EditorInterface & EditorScript Helpers", r"""

// ==================================================
// WAVE 100: EditorPlugin, EditorInterface & EditorScript Helpers
// ==================================================

define EditorPlugin_SetEnabled[ep, is_en]
{
    ep.enabled = is_en;
};

define EditorInterface_GetSelectedNodes[ei]
{
    return[[]];
};

define EditorScript_RunScript[es]
{
    es._Run[];
};"""),
    ("WAVE 101: Animation & AnimationTree Helpers", r"""

// ==================================================
// WAVE 101: Animation & AnimationTree Helpers
// ==================================================

define Animation_SetLength[anim, len_sec]
{
    anim.length = len_sec;
};

define AnimationTree_IsActive[atree]
{
    return[atree.active];
};

define AnimationNodeStateMachinePlayback_GetCurrentNode[sm_pb]
{
    return[sm_pb.current_node];
};"""),
    ("WAVE 102: AudioStreamPlayer & Audio Format Helpers", r"""

// ==================================================
// WAVE 102: AudioStreamPlayer & Audio Format Helpers
// ==================================================

define AudioStreamPlayer_SetVolumeDb[asp, db_val]
{
    asp.volume_db = db_val;
};

define AudioStreamPlayer2D_IsPlaying[asp2d]
{
    return[asp2d.playing];
};

define AudioStreamPlayer3D_IsPlaying[asp3d]
{
    return[asp3d.playing];
};"""),
    ("WAVE 103: AudioEffects Helpers", r"""

// ==================================================
// WAVE 103: AudioEffects Helpers
// ==================================================

define AudioEffectReverb_SetRoomSize[aer, sz]
{
    aer.room_size = sz;
};

define AudioEffectCompressor_SetThreshold[aec, th]
{
    aec.threshold = th;
};

define AudioEffectEQ_GetBandCount[aeq]
{
    return[aeq.band_count];
};"""),
    ("WAVE 104: Tween Interval & Callback Helpers", r"""

// ==================================================
// WAVE 104: Tween Interval & Callback Helpers
// ==================================================

define Tween_TweenInterval[tw_obj, sec_val]
{
    GD_Print[f"Tween.TweenInterval: f(tw_obj.target_name) dur=f(sec_val)"];
    return[tw_obj];
};

define Tween_TweenCallback[tw_obj, cb_label]
{
    GD_Print[f"Tween.TweenCallback: f(tw_obj.target_name) -> f(cb_label)"];
    return[tw_obj];
};"""),
    ("WAVE 105: MultiplayerPeer, ENet & WebSocket Helpers", r"""

// ==================================================
// WAVE 105: MultiplayerPeer, ENet & WebSocket Helpers
// ==================================================

define MultiplayerPeer_SetUniqueId[mp, uid]
{
    mp.unique_id = uid;
};

define ENetMultiplayerPeer_Close[enet_peer]
{
    GD_Print[f"ENetMultiplayerPeer.Close: f(enet_peer.name)"];
};

define WebSocketPeer_GetUrl[ws_peer]
{
    return[ws_peer.url];
};"""),
    ("WAVE 106: MultiplayerSpawner & Synchronizer Helpers", r"""

// ==================================================
// WAVE 106: MultiplayerSpawner & Synchronizer Helpers
// ==================================================

define MultiplayerSpawner_SetSpawnPath[ms, s_path]
{
    ms.spawn_path = s_path;
};

define MultiplayerSynchronizer_SetRootPath[msync, r_path]
{
    msync.root_path = r_path;
};"""),
    ("WAVE 107: ConfigFile, JSONClass & XMLParser Helpers", r"""

// ==================================================
// WAVE 107: ConfigFile, JSONClass & XMLParser Helpers
// ==================================================

define ConfigFile_GetFilepath[cf]
{
    return[cf.filepath];
};

define JSONClass_StringifyData[jc]
{
    return[JSON_Stringify[jc.data]];
};

define XMLParser_GetPath[xp]
{
    return[xp.xml_path];
};"""),
    ("WAVE 108: Resource, Script & SceneState Helpers", r"""

// ==================================================
// WAVE 108: Resource, Script & SceneState Helpers
// ==================================================

define Resource_SetName[res_obj, r_name]
{
    res_obj.resource_name = r_name;
};

define Script_GetPath[scr_obj]
{
    return[scr_obj.path];
};

define SceneState_GetName[ss_obj]
{
    return[ss_obj.name];
};"""),
    ("WAVE 109: Particles (CPU & GPU 2D/3D) Helpers", r"""

// ==================================================
// WAVE 109: Particles (CPU & GPU 2D/3D) Helpers
// ==================================================

define CPUParticles2D_IsEmitting[cp2d]
{
    return[cp2d.emitting];
};

define CPUParticles3D_IsEmitting[cp3d]
{
    return[cp3d.emitting];
};

define GPUParticles2D_IsEmitting[gp2d]
{
    return[gp2d.emitting];
};

define GPUParticles3D_IsEmitting[gp3d]
{
    return[gp3d.emitting];
};"""),
    ("WAVE 110: WorldEnvironment, Environment & ReflectionProbe Helpers", r"""

// ==================================================
// WAVE 110: WorldEnvironment, Environment & Probe Helpers
// ==================================================

define WorldEnvironment_GetAmbientEnergy[we]
{
    return[we.ambient_light_energy];
};

define Environment_GetAmbientLightEnergy[env]
{
    return[env.ambient_light_energy];
};

define ReflectionProbe_GetIntensity[rp]
{
    return[rp.intensity];
};"""),
    ("WAVE 111: Vector2, Vector3 & Color Helpers", r"""

// ==================================================
// WAVE 111: Vector2, Vector3 & Color Helpers
// ==================================================

define Vector2_Zero[]
{
    return[Vector2[0.0, 0.0]];
};

define Vector2_One[]
{
    return[Vector2[1.0, 1.0]];
};

define Vector3_Zero[]
{
    return[Vector3[0.0, 0.0, 0.0]];
};

define Vector3_One[]
{
    return[Vector3[1.0, 1.0, 1.0]];
};"""),
    ("WAVE 112: Rect2, Plane & AABB Helpers", r"""

// ==================================================
// WAVE 112: Rect2, Plane & AABB Helpers
// ==================================================

define Rect2_GetArea[r2]
{
    return[r2.width * r2.height];
};

define Plane_DistanceTo[pln, px, py, pz]
{
    return[(pln.normal_x * px + pln.normal_y * py + pln.normal_z * pz) - pln.d];
};

define AABB_GetVolume[aabb_obj]
{
    return[aabb_obj.size_x * aabb_obj.size_y * aabb_obj.size_z];
};"""),
    ("WAVE 113: Basis, Quaternion & Projection Helpers", r"""

// ==================================================
// WAVE 113: Basis, Quaternion & Projection Helpers
// ==================================================

define Basis_Identity[]
{
    return[Basis["Identity"]];
};

define Quaternion_Identity[]
{
    return[Quaternion[0.0, 0.0, 0.0, 1.0]];
};

define Projection_Identity[]
{
    return[Projection["Identity"]];
};"""),
    ("WAVE 114: AStar2D, AStar3D & AStarGrid2D Helpers", r"""

// ==================================================
// WAVE 114: AStar2D, AStar3D & AStarGrid2D Helpers
// ==================================================

define AStar2D_GetPointCount[as2d]
{
    return[as2d.point_count];
};

define AStar3D_GetPointCount[as3d]
{
    return[as3d.point_count];
};

define AStarGrid2D_SetCellSize[asg2d, cx, cy]
{
    asg2d.cell_size_x = cx;
    asg2d.cell_size_y = cy;
};"""),
    ("WAVE 115: InputEvent Classes Helpers", r"""

// ==================================================
// WAVE 115: InputEvent Classes Helpers
// ==================================================

define InputEventKey_IsPressed[ie_key]
{
    return[ie_key.pressed];
};

define InputEventMouseButton_IsPressed[ie_mb]
{
    return[ie_mb.pressed];
};

define InputEventMouseMotion_GetRelative[ie_mm]
{
    return[Vector2[ie_mm.relative_x, ie_mm.relative_y]];
};"""),
    ("WAVE 116: Viewport, SubViewport, Window & CanvasLayer Helpers", r"""

// ==================================================
// WAVE 116: Viewport, SubViewport, Window & CanvasLayer Helpers
// ==================================================

define Viewport_GetSize[vp]
{
    return[Vector2[vp.width, vp.height]];
};

define SubViewport_IsSizeSet[svp]
{
    return[svp.width > 0 and svp.height > 0];
};

define Window_SetSize[win, w_val, h_val]
{
    win.width = w_val;
    win.height = h_val;
};

define CanvasLayer_GetLayer[cl]
{
    return[cl.layer];
};"""),
    ("WAVE 117: Marker2D, Marker3D, Path2D, Path3D & PathFollow Helpers", r"""

// ==================================================
// WAVE 117: Marker, Path & PathFollow Helpers
// ==================================================

define Marker2D_GetPosition[m2d]
{
    return[Vector2[m2d.position_x, m2d.position_y]];
};

define Marker3D_GetPosition[m3d]
{
    return[Vector3[m3d.position_x, m3d.position_y, m3d.position_z]];
};

define PathFollow2D_GetProgressRatio[pf2d]
{
    return[pf2d.progress_ratio];
};

define PathFollow3D_GetProgressRatio[pf3d]
{
    return[pf3d.progress_ratio];
};"""),
    ("WAVE 118: Skeleton3D, BoneAttachment3D & RemoteTransform Helpers", r"""

// ==================================================
// WAVE 118: Skeleton3D, BoneAttachment & RemoteTransform Helpers
// ==================================================

define Skeleton3D_SetBoneCount[sk3d, count_val]
{
    sk3d.bone_count = count_val;
};

define BoneAttachment3D_GetBoneName[ba3d]
{
    return[ba3d.bone_name];
};

define RemoteTransform2D_GetRemotePath[rt2d]
{
    return[rt2d.remote_path];
};

define RemoteTransform3D_GetRemotePath[rt3d]
{
    return[rt3d.remote_path];
};"""),
    ("WAVE 119: UDPServer, PacketPeerUDP & StreamPeerTCP Helpers", r"""

// ==================================================
// WAVE 119: UDPServer, PacketPeerUDP & StreamPeerTCP Helpers
// ==================================================

define UDPServer_IsListening[udp_srv]
{
    return[udp_srv.listening];
};

define PacketPeerUDP_GetPort[pp_udp]
{
    return[pp_udp.port];
};

define StreamPeerTCP_IsConnected[sp_tcp]
{
    return[sp_tcp.connected];
};"""),
    ("WAVE 120: Mutex, Semaphore & Thread Helpers", r"""

// ==================================================
// WAVE 120: Mutex, Semaphore & Thread Helpers
// ==================================================

define Mutex_IsLocked[mtx]
{
    return[mtx.locked];
};

define Semaphore_GetCount[sem]
{
    return[sem.count];
};

define GodotThread_IsAlive[thr]
{
    return[thr.alive];
};"""),
]

for target in TARGETS:
    target.parent.mkdir(parents=True, exist_ok=True)
    current = target.read_text(encoding="utf-8") if target.exists() else ""
    added = 0
    for marker, block in WAVES_71_TO_120:
        if marker not in current:
            current += block
            added += 1
    target.write_text(current, encoding="utf-8")
    print(f"[merged +{added} waves (71-120)] {target}")
