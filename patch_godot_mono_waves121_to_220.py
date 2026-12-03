#!/usr/bin/env python3
from pathlib import Path

SS_SRC = Path("/home/root1/SpadeScriptGodot/spadescript_src/SpadeScript")
MONO_SDK = Path("/home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk")

TARGETS = [
    SS_SRC / "godot.ss",
    MONO_SDK / "spadescript_lib" / "godot.ss",
    MONO_SDK / "godot_addon" / "addons" / "spadescript" / "lib" / "godot.ss",
]

WAVE_SPECS = [
    # 121-145: Physics, Collisions, Joints, Ray/ShapeCasts, Navigation & Spatial Nodes
    ("PhysicsMaterial", "class PhysicsMaterial[friction, bounce, self]\n{\n    define _loadout_\n    {\n        self.friction = friction;\n        self.bounce = bounce;\n        self.absorbent = false;\n        self.rough = false;\n    };\n};"),
    ("PhysicsBody2D", "class PhysicsBody2D[name, path, self]\n{\n    define _loadout_\n    {\n        self.name = name;\n        self.path = path;\n        self.collision_layer = 1;\n        self.collision_mask = 1;\n    };\n};"),
    ("PhysicsBody3D", "class PhysicsBody3D[name, path, self]\n{\n    define _loadout_\n    {\n        self.name = name;\n        self.path = path;\n        self.collision_layer = 1;\n        self.collision_mask = 1;\n    };\n};"),
    ("CollisionObject2D", "class CollisionObject2D[name, path, self]\n{\n    define _loadout_\n    {\n        self.name = name;\n        self.path = path;\n        self.input_pickable = true;\n    };\n};"),
    ("CollisionObject3D", "class CollisionObject3D[name, path, self]\n{\n    define _loadout_\n    {\n        self.name = name;\n        self.path = path;\n        self.input_pickable = true;\n    };\n};"),
    ("Area2D_SetMonitoring", "define Area2D_SetMonitoring[a2d, val]\n{\n    a2d.monitoring = val;\n};"),
    ("Area2D_SetMonitorable", "define Area2D_SetMonitorable[a2d, val]\n{\n    a2d.monitorable = val;\n};"),
    ("Area3D_SetMonitoring", "define Area3D_SetMonitoring[a3d, val]\n{\n    a3d.monitoring = val;\n};"),
    ("Area3D_SetMonitorable", "define Area3D_SetMonitorable[a3d, val]\n{\n    a3d.monitorable = val;\n};"),
    ("CharacterBody2D_GetPosition", "define CharacterBody2D_GetPosition[cb2d]\n{\n    return[Vector2[cb2d.position_x, cb2d.position_y]];\n};"),
    ("CharacterBody2D_IsOnCeiling", "define CharacterBody2D_IsOnCeiling[cb2d]\n{\n    return[cb2d.on_ceiling];\n};"),
    ("CharacterBody3D_GetPosition", "define CharacterBody3D_GetPosition[cb3d]\n{\n    return[Vector3[cb3d.position_x, cb3d.position_y, cb3d.position_z]];\n};"),
    ("CharacterBody3D_IsOnCeiling", "define CharacterBody3D_IsOnCeiling[cb3d]\n{\n    return[cb3d.on_ceiling];\n};"),
    ("RigidBody2D_SetMass", "define RigidBody2D_SetMass[rb2d, m_val]\n{\n    rb2d.mass = m_val;\n};"),
    ("RigidBody2D_SetGravityScale", "define RigidBody2D_SetGravityScale[rb2d, g_val]\n{\n    rb2d.gravity_scale = g_val;\n};"),
    ("RigidBody3D_SetMass", "define RigidBody3D_SetMass[rb3d, m_val]\n{\n    rb3d.mass = m_val;\n};"),
    ("RigidBody3D_SetGravityScale", "define RigidBody3D_SetGravityScale[rb3d, g_val]\n{\n    rb3d.gravity_scale = g_val;\n};"),
    ("Joint2D_SetBias", "define Joint2D_SetBias[j2d, b_val]\n{\n    j2d.bias = b_val;\n};"),
    ("Joint3D_SetNodes", "define Joint3D_SetNodes[j3d, na, nb]\n{\n    j3d.node_a = na;\n    j3d.node_b = nb;\n};"),
    ("RayCast2D_SetEnabled", "define RayCast2D_SetEnabled[rc2d, en]\n{\n    rc2d.enabled = en;\n};"),
    ("RayCast3D_SetEnabled", "define RayCast3D_SetEnabled[rc3d, en]\n{\n    rc3d.enabled = en;\n};"),
    ("ShapeCast2D_SetEnabled", "define ShapeCast2D_SetEnabled[sc2d, en]\n{\n    sc2d.enabled = en;\n};"),
    ("ShapeCast3D_SetEnabled", "define ShapeCast3D_SetEnabled[sc3d, en]\n{\n    sc3d.enabled = en;\n};"),
    ("NavigationObstacle2D", "class NavigationObstacle2D[name, path, self]\n{\n    define _loadout_\n    {\n        self.name = name;\n        self.path = path;\n        self.radius = 16.0;\n    };\n};"),
    ("NavigationObstacle3D", "class NavigationObstacle3D[name, path, self]\n{\n    define _loadout_\n    {\n        self.name = name;\n        self.path = path;\n        self.radius = 1.0;\n    };\n};"),

    # 146-170: Rendering, Cameras, Lights, Shaders, Particles, Meshes, Textures & Viewports
    ("Viewport_SetSize", "define Viewport_SetSize[vp, w_val, h_val]\n{\n    vp.width = w_val;\n    vp.height = h_val;\n};"),
    ("SubViewport_GetWidth", "define SubViewport_GetWidth[svp]\n{\n    return[svp.width];\n};"),
    ("SubViewport_GetHeight", "define SubViewport_GetHeight[svp]\n{\n    return[svp.height];\n};"),
    ("Window_GetTitle", "define Window_GetTitle[win]\n{\n    return[win.title];\n};"),
    ("CanvasLayer_SetVisible", "define CanvasLayer_SetVisible[cl, vis]\n{\n    cl.visible = vis;\n};"),
    ("Camera2D_GetZoom", "define Camera2D_GetZoom[cam2d]\n{\n    return[Vector2[cam2d.zoom_x, cam2d.zoom_y]];\n};"),
    ("Camera3D_GetFov", "define Camera3D_GetFov[cam3d]\n{\n    return[cam3d.fov];\n};"),
    ("DirectionalLight3D_SetEnergy", "define DirectionalLight3D_SetEnergy[dl3d, val]\n{\n    dl3d.energy = val;\n};"),
    ("OmniLight3D_SetRange", "define OmniLight3D_SetRange[ol3d, r_val]\n{\n    ol3d.range = r_val;\n};"),
    ("SpotLight3D_SetSpotRange", "define SpotLight3D_SetSpotRange[sl3d, r_val]\n{\n    sl3d.spot_range = r_val;\n};"),
    ("Light2D_SetEnabled", "define Light2D_SetEnabled[l2d, en]\n{\n    l2d.enabled = en;\n};"),
    ("PointLight2D_SetEnergy", "define PointLight2D_SetEnergy[pl2d, val]\n{\n    pl2d.energy = val;\n};"),
    ("DirectionalLight2D_SetEnabled", "define DirectionalLight2D_SetEnabled[dl2d, en]\n{\n    dl2d.enabled = en;\n};"),
    ("VoxelGI_SetSubdiv", "define VoxelGI_SetSubdiv[vgi, sd]\n{\n    vgi.subdiv = sd;\n};"),
    ("LightmapGI_Bake", "define LightmapGI_Bake[lmgi]\n{\n    GD_Print[f\"LightmapGI.Bake: f(lmgi.name)\"];\n};"),
    ("LightmapProbe_Name", "define LightmapProbe_GetName[lmp]\n{\n    return[lmp.name];\n};"),
    ("FogVolume_SetSize", "define FogVolume_SetSize[fv, sx, sy, sz]\n{\n    fv.size_x = sx;\n    fv.size_y = sy;\n    fv.size_z = sz;\n};"),
    ("GPUParticlesCollisionBox3D_SetSize", "define GPUParticlesCollisionBox3D_SetSize[pcb3d, sx, sy, sz]\n{\n    pcb3d.size_x = sx;\n    pcb3d.size_y = sy;\n    pcb3d.size_z = sz;\n};"),
    ("GPUParticlesCollisionSphere3D_GetRadius", "define GPUParticlesCollisionSphere3D_GetRadius[pcs3d]\n{\n    return[pcs3d.radius];\n};"),
    ("GPUParticlesAttractorBox3D_GetStrength", "define GPUParticlesAttractorBox3D_GetStrength[pab3d]\n{\n    return[pab3d.strength];\n};"),
    ("ShaderMaterial_GetShaderPath", "define ShaderMaterial_GetShaderPath[sm]\n{\n    return[sm.shader_path];\n};"),
    ("StandardMaterial3D_GetRoughness", "define StandardMaterial3D_GetRoughness[mat3d]\n{\n    return[mat3d.roughness];\n};"),
    ("StandardMaterial3D_GetMetallic", "define StandardMaterial3D_GetMetallic[mat3d]\n{\n    return[mat3d.metallic];\n};"),
    ("CanvasItemMaterial_GetBlendMode", "define CanvasItemMaterial_GetBlendMode[cim]\n{\n    return[cim.blend_mode];\n};"),
    ("MeshInstance3D_GetMeshName", "define MeshInstance3D_GetMeshName[mi3d]\n{\n    return[mi3d.mesh_name];\n};"),

    # 171-195: UI Controls, Containers, Themes, Dialogs & Editor APIs
    ("Control_IsVisible", "define Control_IsVisible[ctrl]\n{\n    return[ctrl.visible];\n};"),
    ("Control_IsDisabled", "define Control_IsDisabled[ctrl]\n{\n    return[ctrl.disabled];\n};"),
    ("Label_IsVisible", "define Label_IsVisible[lbl]\n{\n    return[lbl.visible];\n};"),
    ("RichTextLabel_SetText", "define RichTextLabel_SetText[rtl, txt]\n{\n    rtl.text = txt;\n};"),
    ("LineEdit_GetText", "define LineEdit_GetText[le]\n{\n    return[le.text];\n};"),
    ("TextEdit_GetText", "define TextEdit_GetText[te]\n{\n    return[te.text];\n};"),
    ("CodeEdit_GetText", "define CodeEdit_GetText[ce]\n{\n    return[ce.text];\n};"),
    ("Button_GetText", "define Button_GetText[btn]\n{\n    return[btn.text];\n};"),
    ("BaseButton_IsPressed", "define BaseButton_IsPressed[bb]\n{\n    return[bb.button_pressed];\n};"),
    ("TextureButton_SetDisabled", "define TextureButton_SetDisabled[tb, dis]\n{\n    tb.disabled = dis;\n};"),
    ("LinkButton_SetUri", "define LinkButton_SetUri[lb, uri_str]\n{\n    lb.uri = uri_str;\n};"),
    ("CheckBox_SetText", "define CheckBox_SetText[cb, txt]\n{\n    cb.text = txt;\n};"),
    ("CheckButton_SetText", "define CheckButton_SetText[cbtn, txt]\n{\n    cbtn.text = txt;\n};"),
    ("OptionButton_GetSelected", "define OptionButton_GetSelected[ob]\n{\n    return[ob.selected];\n};"),
    ("MenuButton_GetText", "define MenuButton_GetText[mb]\n{\n    return[mb.text];\n};"),
    ("ColorPickerButton_GetColor", "define ColorPickerButton_GetColor[cpb]\n{\n    return[cpb.color];\n};"),
    ("HSlider_SetValue", "define HSlider_SetValue[hs, val]\n{\n    hs.value = [Mathf_Clamp[val, hs.min_value, hs.max_value]];\n};"),
    ("VSlider_SetValue", "define VSlider_SetValue[vs, val]\n{\n    vs.value = [Mathf_Clamp[val, vs.min_value, vs.max_value]];\n};"),
    ("SpinBox_SetValue", "define SpinBox_SetValue[sb, val]\n{\n    sb.value = [Mathf_Clamp[val, sb.min_value, sb.max_value]];\n};"),
    ("ProgressBar_GetValue", "define ProgressBar_GetValue[pb]\n{\n    return[pb.value];\n};"),
    ("ColorPicker_GetColor", "define ColorPicker_GetColor[cp]\n{\n    return[cp.color];\n};"),
    ("TabContainer_GetCurrentTab", "define TabContainer_GetCurrentTab[tc]\n{\n    return[tc.current_tab];\n};"),
    ("TabBar_SetCurrentTab", "define TabBar_SetCurrentTab[tb, idx]\n{\n    tb.current_tab = idx;\n};"),
    ("ScrollContainer_SetScrollHorizontal", "define ScrollContainer_SetScrollHorizontal[sc, val]\n{\n    sc.scroll_horizontal = val;\n};"),
    ("GridContainer_GetColumns", "define GridContainer_GetColumns[gc]\n{\n    return[gc.columns];\n};"),

    # 196-220: Animation, Audio, Tweening, Multiplayer, Networking, Data, Math, AI & OS/Engine/Input
    ("AnimationPlayer_IsPlaying", "define AnimationPlayer_IsPlaying[ap]\n{\n    return[ap.playing];\n};"),
    ("AnimationTree_SetActive", "define AnimationTree_SetActive[atree, act]\n{\n    atree.active = act;\n};"),
    ("Animation_GetLength", "define Animation_GetLength[anim]\n{\n    return[anim.length];\n};"),
    ("AudioStreamPlayer_GetVolumeDb", "define AudioStreamPlayer_GetVolumeDb[asp]\n{\n    return[asp.volume_db];\n};"),
    ("AudioStreamPlayer2D_SetMaxDistance", "define AudioStreamPlayer2D_SetMaxDistance[asp2d, d_val]\n{\n    asp2d.max_distance = d_val;\n};"),
    ("AudioStreamPlayer3D_SetMaxDistance", "define AudioStreamPlayer3D_SetMaxDistance[asp3d, d_val]\n{\n    asp3d.max_distance = d_val;\n};"),
    ("AudioStream_GetStreamPath", "define AudioStream_GetStreamPath[astream]\n{\n    return[astream.stream_path];\n};"),
    ("AudioBusLayout_SetBusCount", "define AudioBusLayout_SetBusCount[abl, cnt]\n{\n    abl.bus_count = cnt;\n};"),
    ("AudioEffectReverb_GetRoomSize", "define AudioEffectReverb_GetRoomSize[aer]\n{\n    return[aer.room_size];\n};"),
    ("AudioEffectCompressor_GetThreshold", "define AudioEffectCompressor_GetThreshold[aec]\n{\n    return[aec.threshold];\n};"),
    ("AudioEffectEQ_SetBandCount", "define AudioEffectEQ_SetBandCount[aeq, cnt]\n{\n    aeq.band_count = cnt;\n};"),
    ("Tween_SetRunning", "define Tween_SetRunning[tw_obj, run_state]\n{\n    tw_obj.running = run_state;\n};"),
    ("MultiplayerPeer_GetUniqueId", "define MultiplayerPeer_GetUniqueId[mp]\n{\n    return[mp.unique_id];\n};"),
    ("ENetMultiplayerPeer_GetPort", "define ENetMultiplayerPeer_GetPort[enet_peer]\n{\n    return[enet_peer.port];\n};"),
    ("WebSocketPeer_SetUrl", "define WebSocketPeer_SetUrl[ws_peer, u_str]\n{\n    ws_peer.url = u_str;\n};"),
    ("MultiplayerSpawner_GetSpawnPath", "define MultiplayerSpawner_GetSpawnPath[ms]\n{\n    return[ms.spawn_path];\n};"),
    ("MultiplayerSynchronizer_GetRootPath", "define MultiplayerSynchronizer_GetRootPath[msync]\n{\n    return[msync.root_path];\n};"),
    ("ConfigFile_GetName", "define ConfigFile_GetName[cf]\n{\n    return[cf.name];\n};"),
    ("JSONClass_GetName", "define JSONClass_GetName[jc]\n{\n    return[jc.name];\n};"),
    ("XMLParser_GetName", "define XMLParser_GetName[xp]\n{\n    return[xp.name];\n};"),
    ("Resource_GetName", "define Resource_GetName[res_obj]\n{\n    return[res_obj.resource_name];\n};"),
    ("PackedScene_GetScenePath", "define PackedScene_GetScenePath[ps]\n{\n    return[ps.scene_path];\n};"),
    ("SceneState_GetNodeCount", "define SceneState_GetNodeCount[ss_obj]\n{\n    return[ss_obj.node_count];\n};"),
    ("Script_SetPath", "define Script_SetPath[scr_obj, p_str]\n{\n    scr_obj.path = p_str;\n};"),
    ("OS_GetUserDataDirHelper", "define OS_GetUserDataDirValue[]\n{\n    return[\"user://\"];\n};"),
]

WAVES_121_TO_220 = []
for idx, (tag, code) in enumerate(WAVE_SPECS, start=121):
    marker = f"WAVE {idx}: {tag}"
    block = f"\n\n// ==================================================\n// {marker}\n// ==================================================\n\n{code}"
    WAVES_121_TO_220.append((marker, block))

for target in TARGETS:
    target.parent.mkdir(parents=True, exist_ok=True)
    current = target.read_text(encoding="utf-8") if target.exists() else ""
    added = 0
    for marker, block in WAVES_121_TO_220:
        if marker not in current:
            current += block
            added += 1
    target.write_text(current, encoding="utf-8")
    print(f"[merged +{added} waves (121-220)] {target}")
