#!/usr/bin/env python3
from pathlib import Path

SS_SRC = Path("/home/root1/SpadeScriptGodot/spadescript_src/SpadeScript")
MONO_SDK = Path("/home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk")

TARGETS = [
    SS_SRC / "godot.ss",
    MONO_SDK / "spadescript_lib" / "godot.ss",
    MONO_SDK / "godot_addon" / "addons" / "spadescript" / "lib" / "godot.ss",
]

WAVE6_APPEND = r"""

// ==================================================
// 24. DisplayServer & InputMap Helpers
// ==================================================

define DisplayServer_WindowGetSize[]
{
    return[Vector2[1280, 720]];
};

define DisplayServer_WindowSetTitle[title_str]
{
    GD_Print[f"DisplayServer.WindowSetTitle -> f(title_str)"];
};

define InputMap_HasAction[action_name]
{
    return[false];
};

// ==================================================
// 25. Markers & Path / PathFollow Nodes (2D & 3D)
// ==================================================

class Marker2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.position_x = 0.0;
        self.position_y = 0.0;
    };

    define SetPosition[self, x_val, y_val]
    {
        self.position_x = x_val;
        self.position_y = y_val;
    };
};

class Marker3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.position_x = 0.0;
        self.position_y = 0.0;
        self.position_z = 0.0;
    };

    define SetPosition[self, x_val, y_val, z_val]
    {
        self.position_x = x_val;
        self.position_y = y_val;
        self.position_z = z_val;
    };
};

class Path2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.point_count = 0;
    };

    define GetPointCount[self]
    {
        return[self.point_count];
    };
};

class Path3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.point_count = 0;
    };

    define GetPointCount[self]
    {
        return[self.point_count];
    };
};

class PathFollow2D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.progress = 0.0;
        self.progress_ratio = 0.0;
        self.rotates = true;
    };

    define SetProgressRatio[self, ratio]
    {
        self.progress_ratio = [Mathf_Clamp[ratio, 0.0, 1.0]];
    };
};

class PathFollow3D[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.progress = 0.0;
        self.progress_ratio = 0.0;
        self.rotates = true;
    };

    define SetProgressRatio[self, ratio]
    {
        self.progress_ratio = [Mathf_Clamp[ratio, 0.0, 1.0]];
    };
};

// ==================================================
// 26. RichTextLabel, ItemList, Tree, OptionButton & Menus
// ==================================================

class RichTextLabel[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.text = "";
        self.bbcode_enabled = false;
    };

    define SetText[self, t_val]
    {
        self.text = t_val;
    };

    define AppendText[self, extra_text]
    {
        self.text = self.text + extra_text;
    };

    define Clear[self]
    {
        self.text = "";
    };
};

class ItemList[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.items = [];
        self.item_count = 0;
    };

    define AddItem[self, label_text]
    {
        self.items.append[label_text];
        self.item_count = self.item_count + 1;
    };

    define Clear[self]
    {
        self.items = [];
        self.item_count = 0;
    };

    define GetItemCount[self]
    {
        return[self.item_count];
    };
};

class Tree[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.root_label = "Root";
    };

    define CreateItem[self, item_text]
    {
        GD_Print[f"Tree.CreateItem: f(self.name) -> f(item_text)"];
        return[item_text];
    };

    define Clear[self]
    {
        GD_Print[f"Tree.Clear: f(self.name)"];
    };
};

class OptionButton[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.options = [];
        self.selected = -1;
    };

    define AddItem[self, opt_text]
    {
        self.options.append[opt_text];
    };

    define Select[self, idx]
    {
        self.selected = idx;
    };

    define GetSelected[self]
    {
        return[self.selected];
    };
};

class PopupMenu[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.visible = false;
    };

    define Popup[self]
    {
        self.visible = true;
    };

    define Hide[self]
    {
        self.visible = false;
    };
};

class ScrollContainer[name, path, self]
{
    define _loadout_
    {
        self.name = name;
        self.path = path;
        self.scroll_horizontal = 0;
        self.scroll_vertical = 0;
    };

    define SetScrollVertical[self, val]
    {
        self.scroll_vertical = val;
    };

    define GetScrollVertical[self]
    {
        return[self.scroll_vertical];
    };
};
"""

for target in TARGETS:
    target.parent.mkdir(parents=True, exist_ok=True)
    current = target.read_text(encoding="utf-8") if target.exists() else ""
    if "DisplayServer & InputMap Helpers" not in current:
        target.write_text(current + WAVE6_APPEND, encoding="utf-8")
        print(f"[patched wave 6] {target}")
    else:
        print(f"[already patched wave 6] {target}")
