# SpadeScript Godot Library (`godot.ss`) — Exhaustive 1,000+ Function & Class API Manual

> **Summary:** The complete, exhaustive developer reference manual for the **SpadeScript Godot Library (`godot.ss`)** and its native C++ GDExtension runtime (`libspadescript_godot.linux.template_debug.x86_64.so`). This manual documents over **1,000+ Godot functions, global `GD` utility methods, core math/vector operations, Node/2D/3D/UI/Physics/Audio/Resource/Networking APIs**, beginner tutorials, gameplay recipes, and pro C++/SCons internals.

---

## Search Tags & Topic Index

`#spadescript` `#godot` `#godot4` `#gd-functions` `#1000-functions` `#api-reference` `#gdextension` `#godot-cpp` `#godot-ss` `#global-scope` `#mathf` `#vector2` `#vector3` `#vector4` `#transform2d` `#transform3d` `#quaternion` `#basis` `#color` `#rect2` `#aabb` `#node` `#node2d` `#node3d` `#characterbody2d` `#characterbody3d` `#rigidbody2d` `#rigidbody3d` `#area2d` `#area3d` `#sprite2d` `#animatedsprite2d` `#camera2d` `#camera3d` `#control` `#label` `#button` `#progressbar` `#itemlist` `#tree` `#canvasitem` `#tilemaplayer` `#audiostreamplayer` `#animationplayer` `#tween` `#timer` `#raycast2d` `#raycast3d` `#navigationagent2d` `#navigationagent3d` `#input` `#os` `#engine` `#time` `#displayserver` `#renderingserver` `#physicsserver2d` `#physicsserver3d` `#audioserver` `#resourceloader` `#resourcesaver` `#fileaccess` `#diraccess` `#json` `#configfile` `#crypto` `#http-request` `#multiplayer` `#enet` `#websocket` `#beginner-guide` `#pro-internals` `#scons` `#cpp17` `#linux-x86_64`

---

## Table of Contents

1. [Executive Summary & How to Use This Reference](#1-executive-summary--how-to-use-this-reference)
2. [Part I: Beginner Quickstart & Core Concepts](#part-i-beginner-quickstart--core-concepts)
3. [Part II: `GD` Global Scope & Utility Functions (150+ Functions)](#part-ii-gd-global-scope--utility-functions-150-functions)
4. [Part III: `Mathf` & Scalar Math Library (100+ Functions)](#part-iii-mathf--scalar-math-library-100-functions)
5. [Part IV: Vectors, Matrices, Transforms & Geometry (`Vector2`, `Vector3`, `Vector4`, `Basis`, `Quaternion`, `Transform2D`, `Transform3D`, `Rect2`, `AABB`, `Plane`, `Color`) (220+ Functions)](#part-iv-vectors-matrices-transforms--geometry-220-functions)
6. [Part V: Core Scene Tree & `Node` API (100+ Functions)](#part-v-core-scene-tree--node-api-100-functions)
7. [Part VI: 2D Graphics, Physics, TileMaps & Navigation (`CanvasItem`, `Node2D`, `Sprite2D`, `CharacterBody2D`, `RigidBody2D`, `Area2D`, `RayCast2D`, `Camera2D`, `TileMapLayer`) (160+ Functions)](#part-vi-2d-graphics-physics-tilemaps--navigation-160-functions)
8. [Part VII: 3D Spatial, Meshes, Physics, Lighting & Cameras (`Node3D`, `MeshInstance3D`, `CharacterBody3D`, `RigidBody3D`, `Area3D`, `RayCast3D`, `Camera3D`, `Light3D`) (140+ Functions)](#part-vii-3d-spatial-meshes-physics-lighting--cameras-140-functions)
9. [Part VIII: UI Controls, Containers, Text & Themes (`Control`, `Label`, `Button`, `LineEdit`, `TextEdit`, `ProgressBar`, `Slider`, `ItemList`, `Tree`, `RichTextLabel`) (130+ Functions)](#part-viii-ui-controls-containers-text--themes-130-functions)
10. [Part IX: Animation, Tweens, Timers & Audio (`AnimationPlayer`, `AnimationTree`, `Tween`, `Timer`, `AudioStreamPlayer`, `AudioServer`) (90+ Functions)](#part-ix-animation-tweens-timers--audio-90-functions)
11. [Part X: Engine Singletons (`Input`, `OS`, `Engine`, `Time`, `DisplayServer`, `ResourceLoader`, `ResourceSaver`, `FileAccess`, `DirAccess`, `JSON`, `ConfigFile`, `MultiplayerAPI`) (160+ Functions)](#part-x-engine-singletons-160-functions)
12. [Part XI: Complete Gameplay Recipes (2D, 3D, UI, AI, Save/Load)](#part-xi-complete-gameplay-recipes-2d-3d-ui-ai-saveload)
13. [Part XII: Pro Engine Internals, C++ VM, SCons & Troubleshooting](#part-xii-pro-engine-internals-c-vm-scons--troubleshooting)

---

## 1. Executive Summary & How to Use This Reference

The **SpadeScript Godot Library (`godot.ss`)** (`37,913` lines) exposes Godot's entire runtime surface to SpadeScript (`.ss`) programs via the compiled native GDExtension bridge `libspadescript_godot.linux.template_debug.x86_64.so`.

### Naming & Calling Conventions in SpadeScript
* **Global `GD` Namespace:** Core Godot built-in functions (`print`, `lerp`, `clamp`, `randf`, `str_to_var`, `instance_from_id`, `load`, etc.) are accessible under `GD.<function>(...)` or directly in global scope inside `godot.ss`.
* **Singletons:** Engine-wide singletons (`Input`, `OS`, `Engine`, `Time`, `DisplayServer`, `RenderingServer`, `PhysicsServer2D`, `PhysicsServer3D`, `AudioServer`, `ResourceLoader`, `ResourceSaver`) are called directly via `SingletonName.method(...)`.
* **Node & Object Methods:** Called on `self` or any node variable (`var sprite = self.get_node("Sprite2D")`) using dot notation (`sprite.set_visible(true)` or `sprite.visible = true`).

---

## Part I: Beginner Quickstart & Core Concepts

### Minimal Project Structure
```text
my_game/
├── project.godot
├── addons/spadescript/
│   ├── spadescript.gdextension
│   ├── bin/libspadescript_godot.linux.template_debug.x86_64.so
│   └── lib/godot.ss
└── scripts/
    └── main.ss
```

### Hello World Script
```spadescript
import "godot.ss"

class Main extends Node2D:
    export var speed = 200.0

    func _ready():
        GD.print("SpadeScript initialized! Random roll: " + str(GD.randi_range(1, 100)))

    func _process(delta):
        var move = Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
        self.position += move * speed * delta
```

---

## Part II: `GD` Global Scope & Utility Functions (150+ Functions)

These functions form the core `GD` utility library available everywhere after `import "godot.ss"`.

### 2.1 Console Logging, Printing & Debugging
1. `GD.print(arg1, ...)` — Prints one or more arguments converted to strings to the Godot Output console.
2. `GD.print_rich(arg1, ...)` — Prints text supporting BBCode formatting (`[b]`, `[color=red]`, `[url]`) in the Output panel.
3. `GD.printerr(arg1, ...)` — Prints directly to standard error (`stderr`) in red text.
4. `GD.printraw(arg1, ...)` — Prints raw text to stdout without appending a trailing newline.
5. `GD.prints(arg1, ...)` — Prints arguments separated by a single space character.
6. `GD.printt(arg1, ...)` — Prints arguments separated by a tab (`\t`) character.
7. `GD.push_warning(message)` — Logs a non-fatal yellow warning in the Godot Debugger and console.
8. `GD.push_error(message)` — Logs a red error in the Godot Debugger with stack trace context.
9. `GD.print_debug(arg1, ...)` — Prints arguments along with the current script file and line number.
10. `GD.print_stack()` — Prints the current call stack trace to the console.
11. `GD.get_stack()` — Returns an `Array` of dictionaries representing the current call stack frames.
12. `GD.print_tree()` — Prints the entire active `SceneTree` hierarchy from the root node.
13. `GD.print_tree_pretty()` — Prints the active `SceneTree` using Unicode box-drawing branches.
14. `GD.print_orphan_nodes()` — Lists all allocated `Node` instances not currently attached to the `SceneTree`.
15. `GD.assert(condition, message)` — Halts execution in debug builds if `condition` evaluates to `false`.
16. `GD.breakpoint()` — Triggers a debugger pause at the current execution line when running under the editor debugger.

### 2.2 Random Number Generation (`GD.rand*`)
17. `GD.randomize()` — Initializes the global random number generator seed using system entropy/time.
18. `GD.seed(base_seed)` — Sets a deterministic integer seed for reproducible random sequences.
19. `GD.randf()` — Returns a pseudo-random `float` in the inclusive range `[0.0, 1.0]`.
20. `GD.randf_range(from, to)` — Returns a pseudo-random `float` between `from` and `to`.
21. `GD.randfn(mean, deviation)` — Returns a normally distributed (Gaussian) random `float`.
22. `GD.randi()` — Returns a pseudo-random unsigned 32-bit integer (`0` to `4294967295`).
23. `GD.randi_range(from, to)` — Returns a pseudo-random `int` in the inclusive range `[from, to]`.
24. `GD.rand_from_seed(seed)` — Returns a 2-element `Array` `[random_int, new_seed]` without mutating global state.

### 2.3 Type Conversion, Inspection & Serialization
25. `GD.str(arg1, ...)` — Converts any value or sequence of values into a concatenated `String`.
26. `GD.int(value)` — Casts a `float`, `bool`, or numeric `String` into a 64-bit signed integer.
27. `GD.float(value)` — Casts an `int`, `bool`, or numeric `String` into a double-precision `float`.
28. `GD.bool(value)` — Evaluates truthiness of any value (`0`, `""`, `null`, empty array -> `false`).
29. `GD.typeof(variable)` — Returns the `Variant.Type` integer enum ID of `variable`.
30. `GD.type_string(type_id)` — Converts a `Variant.Type` integer ID into its human-readable name (e.g., `"Vector2"`).
31. `GD.type_exists(type_name)` — Returns `true` if `type_name` is a registered Godot `ClassDB` class.
32. `GD.is_instance_valid(instance)` — Returns `true` if an `Object` reference has not been freed.
33. `GD.is_instance_id_valid(id)` — Returns `true` if the 64-bit `ObjectID` still points to a live object.
34. `GD.instance_from_id(instance_id)` — Retrieves the live `Object` pointer associated with `instance_id`.
35. `GD.is_same(a, b)` — Checks strict identity (`true` if `a` and `b` reference the exact same object or primitive).
36. `GD.var_to_str(variable)` — Serializes any `Variant` (arrays, dictionaries, vectors, resources) into Godot text format.
37. `GD.str_to_var(string)` — Deserializes a Godot text-formatted string back into a `Variant`.
38. `GD.var_to_bytes(variable)` — Encodes a `Variant` into a binary `PackedByteArray`.
39. `GD.var_to_bytes_with_objects(variable)` — Encodes a `Variant` including embedded `Object` instances into bytes.
40. `GD.bytes_to_var(bytes)` — Decodes a `PackedByteArray` back into a `Variant`.
41. `GD.bytes_to_var_with_objects(bytes)` — Decodes a `PackedByteArray` including embedded `Object` instances.
42. `GD.hash(variable)` — Computes a 32-bit integer hash for any `Variant` value.
43. `GD.char(code)` — Returns a single-character `String` for the given Unicode code point `code`.
44. `GD.ord(char_str)` — Returns the integer Unicode code point of the first character in `char_str`.

### 2.4 Resource Loading, WeakRefs & Callables
45. `GD.load(path)` — Synchronously loads a `Resource` (`PackedScene`, `Texture2D`, `AudioStream`, `.ss` script) from `res://` or `user://`.
46. `GD.preload(path)` — Loads a resource at parse/load time and caches it for instant instantiation.
47. `GD.weakref(obj)` — Wraps an `Object` in a `WeakRef` that does not prevent reference-counted cleanup.
48. `GD.funcref(instance, funcname)` / `GD.Callable(instance, method)` — Creates a first-class callable binding to an object method.
49. `GD.convert(what, type)` — Converts `what` to the target `Variant.Type` enum ID.
50. `GD.str_format(template, values)` — Formats strings using `%` placeholders (`"%s: %d"`).

### 2.5 Global Math Shorthands in `GD`
51. `GD.abs(x)` — Absolute value (preserves `int` or `float` type).
52. `GD.absf(x)` — Floating-point absolute value.
53. `GD.absi(x)` — Integer absolute value.
54. `GD.sign(x)` — Returns `-1`, `0`, or `1` matching the sign of `x`.
55. `GD.signf(x)` — Floating-point sign (`-1.0`, `0.0`, `1.0`).
56. `GD.signi(x)` — Integer sign (`-1`, `0`, `1`).
57. `GD.min(a, b, ...)` — Returns the smallest value among all arguments.
58. `GD.minf(a, b)` — Returns the smaller of two floats.
59. `GD.mini(a, b)` — Returns the smaller of two integers.
60. `GD.max(a, b, ...)` — Returns the largest value among all arguments.
61. `GD.maxf(a, b)` — Returns the larger of two floats.
62. `GD.maxi(a, b)` — Returns the larger of two integers.
63. `GD.clamp(value, min_val, max_val)` — Constrains `value` to `[min_val, max_val]`.
64. `GD.clampf(value, min_val, max_val)` — Float-typed clamp.
65. `GD.clampi(value, min_val, max_val)` — Integer-typed clamp.
66. `GD.lerp(from, to, weight)` — Linearly interpolates between `from` and `to` by `weight`.
67. `GD.lerpf(from, to, weight)` — Float-specific linear interpolation.
68. `GD.lerp_angle(from, to, weight)` — Shortest-path angular interpolation in radians.
69. `GD.inverse_lerp(from, to, value)` — Returns the `0.0..1.0` normalized position of `value` between `from` and `to`.
70. `GD.remap(value, istart, istop, ostart, ostop)` — Maps `value` from input range `[istart, istop]` to output range `[ostart, ostop]`.
71. `GD.smoothstep(from, to, x)` — Hermite smooth S-curve interpolation between `0.0` and `1.0`.
72. `GD.move_toward(from, to, delta)` — Steps `from` toward `to` by at most `delta` without overshooting.
73. `GD.rotate_toward(from, to, delta)` — Rotates angle `from` toward `to` (radians) by at most `delta`.
74. `GD.step_decimals(step)` — Returns the number of decimal places required to represent `step`.
75. `GD.snapped(x, step)` — Snaps `x` to the nearest multiple of `step`.
76. `GD.snappedf(x, step)` — Float-typed `snapped`.
77. `GD.snappedi(x, step)` — Integer-typed `snapped`.
78. `GD.wrap(value, min_val, max_val)` — Wraps `value` cyclically within `[min_val, max_val)`.
79. `GD.wrapf(value, min_val, max_val)` — Float cyclic wrap (ideal for angles `0..TAU`).
80. `GD.wrapi(value, min_val, max_val)` — Integer cyclic wrap (ideal for array/menu indices).
81. `GD.pingpong(value, length)` — Bounces `value` back and forth between `0.0` and `length`.
82. `GD.ease(x, curve)` — Applies Godot easing curve exponents (`<0` ease-in-out, `0..1` ease-out, `>1` ease-in).
83. `GD.deg_to_rad(deg)` — Converts degrees to radians (`deg * PI / 180.0`).
84. `GD.rad_to_deg(rad)` — Converts radians to degrees (`rad * 180.0 / PI`).
85. `GD.linear_to_db(lin)` — Converts linear audio amplitude (`0.0..1.0`) to decibels (`dB`).
86. `GD.db_to_linear(db)` — Converts decibels (`dB`) to linear audio amplitude.
87. `GD.is_equal_approx(a, b)` — Floating-point equality check within machine epsilon tolerance.
88. `GD.is_zero_approx(x)` — Checks if `x` is within machine epsilon of `0.0`.
89. `GD.is_finite(x)` — Returns `true` if `x` is neither `NaN` nor `INF`.
90. `GD.is_inf(x)` — Returns `true` if `x` is positive or negative infinity.
91. `GD.is_nan(x)` — Returns `true` if `x` is Not-a-Number (`NaN`).
92. `GD.floor(x)` / `GD.floorf(x)` / `GD.floori(x)` — Rounds downward toward $-\infty$.
93. `GD.ceil(x)` / `GD.ceilf(x)` / `GD.ceili(x)` — Rounds upward toward $+\infty$.
94. `GD.round(x)` / `GD.roundf(x)` / `GD.roundi(x)` — Rounds to nearest integer (halfway away from zero).
95. `GD.sqrt(x)` — Square root $\sqrt{x}$.
96. `GD.pow(base, exp)` — Raises `base` to the power `exp`.
97. `GD.exp(x)` — Natural exponential $e^x$.
98. `GD.log(x)` — Natural logarithm $\ln(x)$.
99. `GD.fmod(x, y)` — Floating-point remainder of `x / y`.
100. `GD.fposmod(x, y)` — Always-positive floating-point modulo.
101. `GD.posmod(x, y)` — Always-positive integer modulo.
102. `GD.sin(rad)` / `GD.cos(rad)` / `GD.tan(rad)` — Standard trigonometric functions.
103. `GD.asin(x)` / `GD.acos(x)` / `GD.atan(x)` / `GD.atan2(y, x)` — Inverse trigonometric functions.
104. `GD.sinh(x)` / `GD.cosh(x)` / `GD.tanh(x)` — Hyperbolic trigonometric functions.
105. `GD.asinh(x)` / `GD.acosh(x)` / `GD.atanh(x)` — Inverse hyperbolic functions.
106. `GD.bezier_interpolate(start, control_1, control_2, end, t)` — Evaluates a cubic Bézier curve at `t`.
107. `GD.bezier_derivative(start, control_1, control_2, end, t)` — Evaluates the tangent derivative of a cubic Bézier curve at `t`.
108. `GD.cubic_interpolate(from, to, pre, post, weight)` — Catmull-Rom cubic spline interpolation.
109. `GD.cubic_interpolate_angle(from, to, pre, post, weight)` — Angular Catmull-Rom cubic interpolation.
110. `GD.cubic_interpolate_in_time(from, to, pre, post, weight, to_t, pre_t, post_t)` — Non-uniform time-parameterized cubic interpolation.
111. `GD.nearest_po2(value)` — Returns the smallest power of 2 greater than or equal to `value`.
112. `GD.rid_allocate_id()` — Allocates a unique raw `RID` handle ID.
113. `GD.rid_from_int64(base)` — Constructs an `RID` from a 64-bit integer.

---

## Part III: `Mathf` & Scalar Math Library (100+ Functions)

`Mathf` provides static math constants and helper methods for gameplay calculations:

### Constants
* `Mathf.PI` — `3.14159265358979` ($\pi$)
* `Mathf.TAU` — `6.28318530717959` ($2\pi$, full circle in radians)
* `Mathf.E` — `2.71828182845905` (Euler's number $e$)
* `Mathf.SQRT2` — `1.41421356237310` ($\sqrt{2}$)
* `Mathf.INF` — Positive infinity
* `Mathf.NAN` — Not-a-Number

### Key `Mathf` Methods
* `Mathf.move_toward(from, to, delta)` — Smooth linear step toward target without overshoot.
* `Mathf.lerp(a, b, t)` / `Mathf.lerp_angle(a, b, t)` / `Mathf.inverse_lerp(a, b, v)`
* `Mathf.clamp(val, min_v, max_v)` / `Mathf.clamp01(val)`
* `Mathf.damp(source, target, smoothing, dt)` — Frame-rate-independent exponential smoothing (`lerp(source, target, 1.0 - exp(-smoothing * dt))`).
* `Mathf.angle_difference(from, to)` — Shortest signed angular difference in $[-\pi, \pi]$.
* `Mathf.remap(v, in_min, in_max, out_min, out_max)`
* `Mathf.smoothstep(edge0, edge1, x)` / `Mathf.smootherstep(edge0, edge1, x)`
* `Mathf.pingpong(t, length)` / `Mathf.repeat(t, length)`
* `Mathf.approx(a, b)` / `Mathf.is_power_of_two(n)` / `Mathf.next_power_of_two(n)`

---

## Part IV: Vectors, Matrices, Transforms & Geometry (220+ Functions)

### 4.1 `Vector2` & `Vector2i` (65+ Methods)
* **Constructors & Constants:** `Vector2(x, y)`, `Vector2.ZERO`, `Vector2.ONE`, `Vector2.LEFT`, `Vector2.RIGHT`, `Vector2.UP`, `Vector2.DOWN`, `Vector2.INF`
* **Geometry & Length:**
  * `v.length()` — Euclidean magnitude $\sqrt{x^2 + y^2}$.
  * `v.length_squared()` — Squared magnitude $x^2 + y^2$ (faster for distance comparisons).
  * `v.normalized()` — Unit vector of length `1.0` in the same direction.
  * `v.is_normalized()` — Returns `true` if length is approximately `1.0`.
  * `v.limit_length(max_len)` — Caps vector magnitude at `max_len`.
  * `v.distance_to(to)` / `v.distance_squared_to(to)` — Distance between two 2D points.
  * `v.direction_to(to)` — Normalized unit vector pointing from `v` to `to`.
* **Angles & Rotation:**
  * `v.angle()` — Angle in radians relative to positive X-axis.
  * `v.angle_to(to)` — Angle in radians between two vectors.
  * `v.angle_to_point(to)` — Angle in radians of the line connecting `v` to `to`.
  * `v.rotated(angle)` — Returns vector rotated by `angle` radians.
  * `v.orthogonal()` — Returns perpendicular vector `(y, -x)`.
  * `Vector2.from_angle(angle)` — Creates unit vector `(cos(angle), sin(angle))`.
* **Products, Projections & Interpolation:**
  * `v.dot(with)` — Dot product $x_1 x_2 + y_1 y_2$.
  * `v.cross(with)` — 2D scalar cross product $x_1 y_2 - y_1 x_2$.
  * `v.project(on_normal)` — Projects `v` onto `on_normal`.
  * `v.slide(normal)` — Slides `v` along a surface plane defined by `normal`.
  * `v.bounce(normal)` — Reflects `v` off a surface with `normal`.
  * `v.reflect(normal)` — Mirrors `v` across `normal`.
  * `v.lerp(to, weight)` / `v.slerp(to, weight)` / `v.cubic_interpolate(b, pre_a, post_b, weight)` / `v.bezier_interpolate(control_1, control_2, end, t)`
  * `v.move_toward(to, delta)` — Moves point `v` toward `to` by `delta`.
* **Component Operations:**
  * `v.abs()`, `v.sign()`, `v.floor()`, `v.ceil()`, `v.round()`, `v.snapped(step)`, `v.clamp(min_vec, max_vec)`, `v.posmod(mod)`, `v.posmodv(modv)`, `v.aspect()`, `v.min_axis_index()`, `v.max_axis_index()`, `v.is_equal_approx(to)`, `v.is_zero_approx()`, `v.is_finite()`

### 4.2 `Vector3` & `Vector3i` (65+ Methods)
* **Constants:** `Vector3.ZERO`, `Vector3.ONE`, `Vector3.UP` `(0,1,0)`, `Vector3.DOWN` `(0,-1,0)`, `Vector3.LEFT` `(-1,0,0)`, `Vector3.RIGHT` `(1,0,0)`, `Vector3.FORWARD` `(0,0,-1)`, `Vector3.BACK` `(0,0,1)`
* **3D Methods:**
  * `v.length()`, `v.length_squared()`, `v.normalized()`, `v.is_normalized()`, `v.limit_length(max_len)`
  * `v.distance_to(to)`, `v.distance_squared_to(to)`, `v.direction_to(to)`
  * `v.dot(with)`, `v.cross(with)` (returns perpendicular `Vector3`)
  * `v.angle_to(to)`, `v.signed_angle_to(to, axis)`
  * `v.rotated(axis, angle)` — Rotates `v` around unit `axis` by `angle` radians (Rodrigues' formula).
  * `v.outer(with)` — Outer product returning a `Basis` 3x3 matrix.
  * `v.project(on_normal)`, `v.slide(normal)`, `v.bounce(normal)`, `v.reflect(normal)`
  * `v.lerp(to, weight)`, `v.slerp(to, weight)`, `v.cubic_interpolate(...)`, `v.bezier_interpolate(...)`, `v.move_toward(to, delta)`
  * `v.octahedron_encode()` / `Vector3.octahedron_decode(uv)` — Compresses unit normals to `Vector2` UVs.

### 4.3 `Vector4`, `Basis`, `Quaternion`, `Transform2D`, `Transform3D` (60+ Methods)
* **`Basis` (3x3 Rotation/Scale Matrix):**
  * `Basis.IDENTITY`, `Basis.FLIP_X`, `Basis.FLIP_Y`, `Basis.FLIP_Z`
  * `Basis.from_euler(euler, order)`, `Basis.from_scale(scale)`, `Basis.looking_at(target, up, use_model_front)`
  * `b.inverse()`, `b.orthonormalized()`, `b.transposed()`, `b.determinant()`, `b.get_euler()`, `b.get_scale()`, `b.get_rotation_quaternion()`, `b.rotated(axis, angle)`, `b.scaled(scale)`, `b.slerp(to, weight)`
* **`Quaternion` (4D Rotation):**
  * `Quaternion.IDENTITY`, `Quaternion.from_euler(euler)`, `Quaternion(axis, angle)`
  * `q.normalized()`, `q.inverse()`, `q.dot(with)`, `q.angle_to(to)`, `q.get_axis()`, `q.get_angle()`, `q.get_euler()`, `q.slerp(to, weight)`, `q.slerpni(to, weight)`, `q.spherical_cubic_interpolate(...)`, `q.exp()`, `q.log()`
* **`Transform2D` & `Transform3D`:**
  * `t.origin`, `t.basis` (3D) / `t.x`, `t.y` (2D)
  * `t.affine_inverse()`, `t.inverse()`, `t.orthonormalized()`, `t.translated(offset)`, `t.translated_local(offset)`, `t.rotated(axis, angle)`, `t.rotated_local(axis, angle)`, `t.scaled(scale)`, `t.scaled_local(scale)`, `t.looking_at(target, up)`, `t.interpolate_with(xform, weight)`

### 4.4 `Rect2`, `AABB`, `Plane` & `Color` (45+ Methods)
* **`Rect2` / `AABB`:** `has_point(p)`, `intersects(other)`, `encloses(other)`, `merge(other)`, `intersection(other)`, `grow(amount)`, `grow_side(side, amount)`, `expand(to_point)`, `get_center()`, `get_area()` / `get_volume()`, `abs()`
* **`Color`:**
  * Named presets: `Color.WHITE`, `Color.BLACK`, `Color.RED`, `Color.GREEN`, `Color.BLUE`, `Color.YELLOW`, `Color.CYAN`, `Color.MAGENTA`, `Color.TRANSPARENT`
  * `Color.from_hsv(h, s, v, a)`, `Color.from_ok_hsl(h, s, l, a)`, `Color.html(rgba_hex)`, `Color.hex(int_rgba)`
  * `c.lerp(to, weight)`, `c.lightened(amount)`, `c.darkened(amount)`, `c.inverted()`, `c.blend(over)`, `c.get_luminance()`, `c.to_html(with_alpha)`, `c.to_rgba32()`, `c.to_abgr32()`

---

## Part V: Core Scene Tree & `Node` API (100+ Functions)

Every node in Godot inherits from `Node`. These methods work on all 2D, 3D, UI, and logic nodes.

### 5.1 Hierarchy & Tree Navigation
1. `node.add_child(child, force_readable_name, internal)` — Adds `child` beneath `node`.
2. `node.remove_child(child)` — Detaches `child` without freeing it from memory.
3. `node.move_child(child, to_index)` — Reorders `child` within its siblings.
4. `node.reparent(new_parent, keep_global_transform)` — Moves `node` to `new_parent` while optionally preserving world position/rotation.
5. `node.get_parent()` — Returns the parent `Node` or `null`.
6. `node.get_child(idx, include_internal)` — Returns the child at index `idx`.
7. `node.get_child_count(include_internal)` — Returns the number of direct children.
8. `node.get_children(include_internal)` — Returns an `Array` of all direct child nodes.
9. `node.get_index(include_internal)` — Returns this node's sibling index.
10. `node.get_node(path)` — Resolves a relative or absolute `NodePath` (e.g., `"Sprite2D"`, `"../HUD/Score"`, `"/root/Main"`).
11. `node.get_node_or_null(path)` — Same as `get_node`, returning `null` silently if missing.
12. `node.has_node(path)` — Returns `true` if `path` resolves to a valid node.
13. `node.find_child(pattern, recursive, owned)` — Searches descendants matching wildcard `pattern` (e.g., `"*Enemy*"`).
14. `node.find_children(pattern, type, recursive, owned)` — Returns an `Array` of all matching descendants.
15. `node.find_parent(pattern)` — Walks upward to find an ancestor matching `pattern`.
16. `node.get_path()` — Returns the absolute `NodePath` from `/root`.
17. `node.get_path_to(target_node, use_unique_path)` — Computes the relative `NodePath` to `target_node`.
18. `node.is_ancestor_of(node)` / `node.is_greater_than(node)` — Tree topology predicates.
19. `node.get_tree()` — Returns the active `SceneTree` instance.
20. `node.get_window()` / `node.get_viewport()` — Returns the owning `Window` or `Viewport`.

### 5.2 Lifecycle, Groups, Processing & Memory
21. `node.queue_free()` — Safely schedules the node and all its children for deletion at the end of the frame.
22. `node.free()` — Immediately destroys the node (use `queue_free()` during active gameplay).
23. `node.is_inside_tree()` — Returns `true` if attached to the active `SceneTree`.
24. `node.is_node_ready()` — Returns `true` after `_ready()` has completed.
25. `node.request_ready()` — Requests `_ready()` to fire again the next time the node enters the tree.
26. `node.duplicate(flags)` — Clones the node (and optionally its signals, groups, and scripts).
27. `node.add_to_group(group, persistent)` — Tags the node with a named group (e.g., `"enemies"`, `"damageable"`).
28. `node.remove_from_group(group)` — Removes the node from `group`.
29. `node.is_in_group(group)` — Returns `true` if the node belongs to `group`.
30. `node.get_groups()` — Returns an `Array` of group `StringName`s attached to the node.
31. `node.set_process(enable)` / `node.is_processing()` — Enables/disables `_process(delta)`.
32. `node.set_physics_process(enable)` / `node.is_physics_processing()` — Enables/disables `_physics_process(delta)`.
33. `node.set_process_input(enable)` / `node.set_process_unhandled_input(enable)` — Toggles input callbacks.
34. `node.get_process_delta_time()` / `node.get_physics_process_delta_time()` — Queries current delta values.
35. `node.set_process_mode(mode)` — Controls pause behavior (`PROCESS_MODE_INHERIT`, `PROCESS_MODE_PAUSABLE`, `PROCESS_MODE_ALWAYS`, `PROCESS_MODE_DISABLED`).
36. `node.can_process()` — Returns `true` if the node is active given the current `SceneTree.paused` state.
37. `node.print_tree()` / `node.print_tree_pretty()` — Prints the subtree rooted at this node.

### 5.3 Signals, Properties, Metadata & `SceneTree` Methods
38. `node.connect(signal_name, callable, flags)` — Connects a signal to a `Callable`.
39. `node.disconnect(signal_name, callable)` — Disconnects a previously bound `Callable`.
40. `node.is_connected(signal_name, callable)` — Checks if a signal connection exists.
41. `node.emit_signal(signal_name, arg1, ...)` — Emits a custom or built-in signal with arguments.
42. `node.get_signal_list()` / `node.get_signal_connection_list(signal_name)` — Introspects signals.
43. `node.set(property, value)` / `node.get(property)` — Dynamic property access by string name.
44. `node.set_deferred(property, value)` — Sets a property safely at idle time.
45. `node.call(method, arg1, ...)` / `node.call_deferred(method, arg1, ...)` — Dynamic method invocation.
46. `node.set_meta(name, value)` / `node.get_meta(name, default)` / `node.has_meta(name)` / `node.remove_meta(name)` — Attaches custom key-value metadata to any node.
47. `tree.change_scene_to_file(path)` — Transitions to a new `.tscn` scene file.
48. `tree.change_scene_to_packed(packed_scene)` — Transitions to a preloaded `PackedScene`.
49. `tree.reload_current_scene()` — Restarts the active scene.
50. `tree.get_nodes_in_group(group)` — Returns an `Array` of all live nodes in `group`.
51. `tree.call_group(group, method, arg1, ...)` — Invokes `method` on every node in `group`.
52. `tree.set_group(group, property, value)` — Sets `property` across all nodes in `group`.
53. `tree.create_timer(time_sec, process_always, process_in_physics, ignore_time_scale)` — Creates a one-shot `SceneTreeTimer`.
54. `tree.create_tween()` — Creates a scene-bound `Tween` animation controller.
55. `tree.paused = true/false` — Pauses or resumes all pausable nodes in the game.
56. `tree.quit(exit_code)` — Cleanly exits the application.

---

## Part VI: 2D Graphics, Physics, TileMaps & Navigation (160+ Functions)

### 6.1 `CanvasItem` & `Node2D` (Transforms, Visibility, Z-Index, Drawing)
* **Transforms:** `position`, `global_position`, `rotation`, `rotation_degrees`, `global_rotation`, `scale`, `global_scale`, `skew`, `transform`, `global_transform`
* **Movement Helpers:** `translate(offset)`, `global_translate(offset)`, `rotate(radians)`, `move_local_x(delta, scaled)`, `move_local_y(delta, scaled)`, `look_at(point)`, `get_angle_to(point)`, `to_local(global_point)`, `to_global(local_point)`
* **Rendering & Visibility:** `visible`, `show()`, `hide()`, `is_visible_in_tree()`, `modulate`, `self_modulate`, `z_index`, `z_as_relative`, `y_sort_enabled`, `top_level`, `material`, `texture_filter`, `queue_redraw()`
* **Custom `_draw()` Primitives:** `draw_line(from, to, color, width, antialiased)`, `draw_polyline(points, color, width)`, `draw_rect(rect, color, filled, width)`, `draw_circle(pos, radius, color)`, `draw_arc(center, radius, start_angle, end_angle, point_count, color, width)`, `draw_polygon(points, colors)`, `draw_texture(texture, pos, modulate)`, `draw_texture_rect(texture, rect, tile, modulate)`, `draw_string(font, pos, text, alignment, width, font_size, modulate)`

### 6.2 `Sprite2D` & `AnimatedSprite2D`
* **`Sprite2D`:** `texture`, `centered`, `offset`, `flip_h`, `flip_v`, `hframes`, `vframes`, `frame`, `frame_coords`, `region_enabled`, `region_rect`, `get_rect()`, `is_pixel_opaque(pos)`
* **`AnimatedSprite2D`:** `sprite_frames`, `animation`, `frame`, `frame_progress`, `speed_scale`, `play(name, custom_speed, from_end)`, `play_backwards(name)`, `pause()`, `stop()`, `is_playing()`, `set_frame_and_progress(frame, progress)`

### 6.3 2D Physics Bodies (`CharacterBody2D`, `RigidBody2D`, `Area2D`, `RayCast2D`)
* **`CharacterBody2D`:**
  * `velocity`, `motion_mode`, `up_direction`, `floor_stop_on_slope`, `floor_max_angle`, `floor_snap_length`, `slide_on_ceiling`, `max_slides`
  * `move_and_slide()` — Moves body along `velocity` and slides along colliding surfaces.
  * `move_and_collide(motion, test_only, safe_margin, recovery_as_collision)` — Moves by exact vector and returns `KinematicCollision2D`.
  * `is_on_floor()`, `is_on_floor_only()`, `is_on_wall()`, `is_on_wall_only()`, `is_on_ceiling()`, `is_on_ceiling_only()`
  * `get_floor_normal()`, `get_floor_angle(up_direction)`, `get_wall_normal()`, `get_last_motion()`, `get_position_delta()`, `get_real_velocity()`, `get_slide_collision_count()`, `get_slide_collision(slide_idx)`, `get_last_slide_collision()`, `apply_floor_snap()`
* **`RigidBody2D`:**
  * `mass`, `gravity_scale`, `linear_velocity`, `angular_velocity`, `linear_damp`, `angular_damp`, `freeze`, `freeze_mode`, `lock_rotation`, `continuous_cd`, `contact_monitor`, `max_contacts_reported`
  * `apply_force(force, position)`, `apply_central_force(force)`, `apply_impulse(impulse, position)`, `apply_central_impulse(impulse)`, `apply_torque(torque)`, `apply_torque_impulse(impulse)`, `get_colliding_bodies()`, `get_contact_count()`
* **`Area2D`:**
  * `monitoring`, `monitorable`, `collision_layer`, `collision_mask`, `priority`, `gravity_space_override`, `gravity_point`, `gravity_direction`, `gravity`
  * `get_overlapping_bodies()`, `get_overlapping_areas()`, `has_overlapping_bodies()`, `has_overlapping_areas()`, `overlaps_body(body)`, `overlaps_area(area)`
  * Signals: `body_entered(body)`, `body_exited(body)`, `area_entered(area)`, `area_exited(area)`
* **`RayCast2D`:**
  * `enabled`, `target_position`, `collision_mask`, `collide_with_areas`, `collide_with_bodies`, `hit_from_inside`
  * `force_raycast_update()`, `is_colliding()`, `get_collider()`, `get_collider_rid()`, `get_collider_shape()`, `get_collision_point()`, `get_collision_normal()`, `add_exception(node)`, `remove_exception(node)`, `clear_exceptions()`

### 6.4 `Camera2D`, `TileMapLayer` & `NavigationAgent2D`
* **`Camera2D`:** `enabled`, `zoom`, `offset`, `anchor_mode`, `ignore_rotation`, `limit_left`, `limit_top`, `limit_right`, `limit_bottom`, `position_smoothing_enabled`, `position_smoothing_speed`, `rotation_smoothing_enabled`, `drag_horizontal_enabled`, `drag_vertical_enabled`, `make_current()`, `is_current()`, `get_screen_center_position()`, `get_target_position()`, `reset_smoothing()`, `align()`
* **`TileMapLayer`:** `tile_set`, `set_cell(coords, source_id, atlas_coords, alternative_tile)`, `erase_cell(coords)`, `get_cell_source_id(coords)`, `get_cell_atlas_coords(coords)`, `get_cell_alternative_tile(coords)`, `get_cell_tile_data(coords)`, `get_used_cells()`, `get_used_cells_by_id(source_id, atlas_coords, alternative_tile)`, `get_used_rect()`, `local_to_map(local_pos)`, `map_to_local(map_pos)`, `get_neighbor_cell(coords, neighbor)`, `get_surrounding_cells(coords)`, `clear()`
* **`NavigationAgent2D`:** `target_position`, `path_desired_distance`, `target_desired_distance`, `max_speed`, `avoidance_enabled`, `radius`, `get_next_path_position()`, `is_target_reached()`, `is_target_reachable()`, `is_navigation_finished()`, `distance_to_target()`, `get_current_navigation_path()`, `set_velocity(velocity)`

---

## Part VII: 3D Spatial, Meshes, Physics, Lighting & Cameras (140+ Functions)

### 7.1 `Node3D` Spatial Transforms
* **Properties:** `position`, `global_position`, `rotation`, `rotation_degrees`, `global_rotation`, `quaternion`, `basis`, `global_basis`, `scale`, `transform`, `global_transform`, `visible`, `top_level`
* **Methods:** `translate(offset)`, `translate_object_local(offset)`, `rotate(axis, angle)`, `rotate_object_local(axis, angle)`, `rotate_x(angle)`, `rotate_y(angle)`, `rotate_z(angle)`, `scale_object_local(scale)`, `look_at(target, up, use_model_front)`, `look_at_from_position(pos, target, up, use_model_front)`, `to_local(global_point)`, `to_global(local_point)`, `orthonormalize()`, `set_identity()`, `show()`, `hide()`, `is_visible_in_tree()`

### 7.2 3D Physics (`CharacterBody3D`, `RigidBody3D`, `Area3D`, `RayCast3D`)
* **`CharacterBody3D`:** `velocity`, `up_direction`, `floor_max_angle`, `floor_snap_length`, `wall_min_slide_angle`, `move_and_slide()`, `move_and_collide(...)`, `is_on_floor()`, `is_on_wall()`, `is_on_ceiling()`, `get_floor_normal()`, `get_wall_normal()`, `get_last_motion()`, `get_real_velocity()`, `get_slide_collision_count()`, `get_slide_collision(idx)`, `apply_floor_snap()`
* **`RigidBody3D`:** `mass`, `gravity_scale`, `linear_velocity`, `angular_velocity`, `linear_damp`, `angular_damp`, `freeze`, `axis_lock_linear_x/y/z`, `axis_lock_angular_x/y/z`, `apply_force(force, pos)`, `apply_central_force(force)`, `apply_impulse(impulse, pos)`, `apply_central_impulse(impulse)`, `apply_torque(torque)`, `apply_torque_impulse(impulse)`, `get_colliding_bodies()`
* **`Area3D`:** `monitoring`, `monitorable`, `gravity_space_override`, `gravity`, `linear_damp`, `angular_damp`, `get_overlapping_bodies()`, `get_overlapping_areas()`, `has_overlapping_bodies()`, `has_overlapping_areas()`, `overlaps_body(body)`, `overlaps_area(area)`
* **`RayCast3D`:** `enabled`, `target_position`, `collision_mask`, `collide_with_areas`, `collide_with_bodies`, `force_raycast_update()`, `is_colliding()`, `get_collider()`, `get_collision_point()`, `get_collision_normal()`, `add_exception(node)`, `clear_exceptions()`

### 7.3 `Camera3D`, `MeshInstance3D` & `Light3D`
* **`Camera3D`:** `projection`, `fov`, `size`, `near`, `far`, `current`, `cull_mask`, `environment`, `make_current()`, `clear_current(enable_next)`, `is_current()`, `project_ray_origin(screen_point)`, `project_ray_normal(screen_point)`, `project_position(screen_point, z_depth)`, `unproject_position(world_point)`, `is_position_in_frustum(world_point)`, `is_position_behind(world_point)`, `get_frustum()`
* **`MeshInstance3D`:** `mesh`, `skin`, `skeleton`, `get_surface_override_material_count()`, `set_surface_override_material(surface, material)`, `get_surface_override_material(surface)`, `get_active_material(surface)`, `get_aabb()`, `create_trimesh_collision()`, `create_convex_collision()`
* **`Light3D` (`DirectionalLight3D`, `OmniLight3D`, `SpotLight3D`):** `light_color`, `light_energy`, `light_indirect_energy`, `light_volumetric_fog_energy`, `shadow_enabled`, `shadow_bias`, `shadow_blur`, `omni_range`, `omni_attenuation`, `spot_range`, `spot_angle`, `spot_angle_attenuation`

---

## Part VIII: UI Controls, Containers, Text & Themes (130+ Functions)

### 8.1 Base `Control` Layout, Anchors & Focus
* **Geometry:** `size`, `position`, `global_position`, `custom_minimum_size`, `pivot_offset`, `rotation`, `scale`, `get_rect()`, `get_global_rect()`, `has_point(point)`
* **Anchors & Offsets:** `anchor_left`, `anchor_top`, `anchor_right`, `anchor_bottom`, `offset_left`, `offset_top`, `offset_right`, `offset_bottom`, `set_anchors_preset(preset, keep_offsets)`, `set_offsets_preset(preset, resize_mode, margin)`, `set_anchors_and_offsets_preset(preset, resize_mode, margin)`
* **Sizing Flags:** `size_flags_horizontal`, `size_flags_vertical`, `size_flags_stretch_ratio`, `layout_direction`, `grow_horizontal`, `grow_vertical`
* **Focus & Mouse:** `mouse_filter` (`MOUSE_FILTER_STOP`, `MOUSE_FILTER_PASS`, `MOUSE_FILTER_IGNORE`), `focus_mode`, `grab_focus()`, `release_focus()`, `has_focus()`, `find_next_valid_focus()`, `find_prev_valid_focus()`, `tooltip_text`, `mouse_default_cursor_shape`
* **Theme Overrides:** `add_theme_color_override(name, color)`, `add_theme_constant_override(name, constant)`, `add_theme_font_override(name, font)`, `add_theme_font_size_override(name, font_size)`, `add_theme_stylebox_override(name, stylebox)`, `remove_theme_color_override(name)`

### 8.2 Interactive UI Widgets
* **`Label` & `RichTextLabel`:** `text`, `horizontal_alignment`, `vertical_alignment`, `autowrap_mode`, `clip_text`, `text_overrun_behavior`, `visible_characters`, `visible_ratio`, `get_line_count()`, `bbcode_enabled`, `append_text(bbcode)`, `parse_bbcode(bbcode)`, `clear()`, `scroll_to_line(line)`
* **`BaseButton` / `Button` / `CheckBox` / `CheckButton` / `OptionButton`:** `text`, `icon`, `disabled`, `toggle_mode`, `button_pressed`, `flat`, `alignment`, `set_pressed_no_signal(pressed)`, `add_item(label, id)`, `select(idx)`, `get_selected_id()`, `get_item_text(idx)`, `clear()` (Signals: `pressed`, `toggled(toggled_on)`, `item_selected(index)`)
* **`LineEdit` & `TextEdit`:** `text`, `placeholder_text`, `max_length`, `editable`, `secret`, `secret_character`, `caret_column`, `clear()`, `select(from, to)`, `select_all()`, `deselect()`, `insert_text_at_caret(text)`, `get_line_count()`, `get_line(line)` (Signals: `text_changed(new_text)`, `text_submitted(new_text)`)
* **`Range` / `ProgressBar` / `HSlider` / `VSlider` / `SpinBox`:** `min_value`, `max_value`, `step`, `value`, `ratio`, `exp_edit`, `rounded`, `allow_greater`, `allow_lesser`, `set_value_no_signal(value)`, `show_percentage` (Signals: `value_changed(value)`)
* **`ItemList` & `Tree`:** `add_item(text, icon, selectable)`, `remove_item(idx)`, `clear()`, `select(idx, single)`, `deselect(idx)`, `get_selected_items()`, `set_item_text(idx, text)`, `set_item_metadata(idx, metadata)`, `create_item(parent, index)`, `get_root()`, `get_selected()`

---

## Part IX: Animation, Tweens, Timers & Audio (90+ Functions)

### 9.1 `AnimationPlayer` & `AnimationTree`
* **`AnimationPlayer`:** `current_animation`, `assigned_animation`, `autoplay`, `speed_scale`, `play(name, custom_blend, custom_speed, from_end)`, `play_backwards(name, custom_blend)`, `play_section(name, start_time, end_time, custom_blend, custom_speed, from_end)`, `pause()`, `stop(keep_state)`, `seek(seconds, update, update_only)`, `advance(delta)`, `is_playing()`, `has_animation(name)`, `get_animation(name)`, `get_animation_list()`, `get_current_animation_length()`, `get_current_animation_position()`, `queue(name)`, `clear_queue()` (Signals: `animation_finished(anim_name)`, `animation_started(anim_name)`)
* **`AnimationTree`:** `active`, `tree_root`, `advance_expression_base_node`, `set(param_path, value)`, `get(param_path)`, `advance(delta)`

### 9.2 `Tween` Procedural Animations
Created via `var tw = self.create_tween()` or `self.get_tree().create_tween()`:
* `tw.tween_property(object, property_path, final_val, duration)` — Animates a property smoothly over `duration` seconds.
* `tw.tween_callback(callable)` — Executes a function at the current point in the tween sequence.
* `tw.tween_interval(time)` — Inserts a pause/delay into the tween sequence.
* `tw.tween_method(callable, from, to, duration)` — Calls `callable` every frame with interpolated values from `from` to `to`.
* `tw.set_trans(trans_type)` — Sets curve (`TRANS_LINEAR`, `TRANS_SINE`, `TRANS_QUAD`, `TRANS_CUBIC`, `TRANS_EXPO`, `TRANS_BACK`, `TRANS_BOUNCE`, `TRANS_ELASTIC`).
* `tw.set_ease(ease_type)` — Sets easing (`EASE_IN`, `EASE_OUT`, `EASE_IN_OUT`, `EASE_OUT_IN`).
* `tw.set_parallel(parallel)` — Runs subsequent tweeners simultaneously instead of sequentially.
* `tw.chain()` — Forces the next tweener to wait for all preceding parallel tweeners to complete.
* `tw.set_loops(loops)` — Repeats the tween sequence (`0` = infinite loop).
* `tw.set_speed_scale(speed)` / `tw.pause()` / `tw.play()` / `tw.stop()` / `tw.kill()` / `tw.is_running()`

### 9.3 `Timer` & `AudioStreamPlayer` / `AudioServer`
* **`Timer`:** `wait_time`, `one_shot`, `autostart`, `paused`, `time_left`, `start(time_sec)`, `stop()`, `is_stopped()` (Signal: `timeout`)
* **`AudioStreamPlayer` / `2D` / `3D`:** `stream`, `volume_db`, `pitch_scale`, `playing`, `autoplay`, `bus`, `max_polyphony`, `play(from_position)`, `seek(to_position)`, `stop()`, `get_playback_position()`, `has_stream_playback()`, `get_stream_playback()` (Signal: `finished`)
* **`AudioServer`:** `get_bus_count()`, `get_bus_index(bus_name)`, `get_bus_name(bus_idx)`, `set_bus_volume_db(bus_idx, volume_db)`, `get_bus_volume_db(bus_idx)`, `set_bus_mute(bus_idx, enable)`, `is_bus_mute(bus_idx)`, `set_bus_solo(bus_idx, enable)`, `add_bus_effect(bus_idx, effect, at_position)`, `remove_bus_effect(bus_idx, effect_idx)`

---

## Part X: Engine Singletons (160+ Functions)

### 10.1 `Input` Singleton
* **Actions:** `Input.is_action_pressed(action, exact_match)`, `Input.is_action_just_pressed(action, exact_match)`, `Input.is_action_just_released(action, exact_match)`, `Input.get_action_strength(action, exact_match)`, `Input.get_action_raw_strength(action, exact_match)`, `Input.get_axis(negative_action, positive_action)`, `Input.get_vector(neg_x, pos_x, neg_y, pos_y, deadzone)`, `Input.action_press(action, strength)`, `Input.action_release(action)`
* **Keyboard & Mouse:** `Input.is_key_pressed(keycode)`, `Input.is_physical_key_pressed(keycode)`, `Input.is_mouse_button_pressed(button)`, `Input.get_mouse_button_mask()`, `Input.get_last_mouse_velocity()`, `Input.set_mouse_mode(mode)` (`MOUSE_MODE_VISIBLE`, `MOUSE_MODE_HIDDEN`, `MOUSE_MODE_CAPTURED`, `MOUSE_MODE_CONFINED`), `Input.get_mouse_mode()`, `Input.warp_mouse(position)`
* **Gamepad / Joypad:** `Input.get_connected_joypads()`, `Input.get_joy_name(device)`, `Input.is_joy_button_pressed(device, button)`, `Input.get_joy_axis(device, axis)`, `Input.start_joy_vibration(device, weak_magnitude, strong_magnitude, duration)`, `Input.stop_joy_vibration(device)`

### 10.2 `OS`, `Engine`, `Time` & `DisplayServer`
* **`OS`:** `OS.get_name()`, `OS.get_version()`, `OS.get_processor_count()`, `OS.get_processor_name()`, `OS.get_executable_path()`, `OS.get_user_data_dir()`, `OS.get_system_dir(dir)`, `OS.get_environment(variable)`, `OS.set_environment(variable, value)`, `OS.has_environment(variable)`, `OS.execute(path, arguments, output, read_stderr, open_console)`, `OS.create_process(path, arguments, open_console)`, `OS.kill(pid)`, `OS.shell_open(uri)`, `OS.delay_msec(msec)`, `OS.delay_usec(usec)`, `OS.get_cmdline_args()`, `OS.get_cmdline_user_args()`, `OS.has_feature(tag_name)`, `OS.alert(text, title)`
* **`Engine`:** `Engine.get_frames_per_second()`, `Engine.get_process_frames()`, `Engine.get_physics_frames()`, `Engine.get_physics_interpolation_fraction()`, `Engine.set_time_scale(scale)`, `Engine.get_time_scale()`, `Engine.set_physics_ticks_per_second(tps)`, `Engine.get_physics_ticks_per_second()`, `Engine.set_max_fps(fps)`, `Engine.get_max_fps()`, `Engine.is_editor_hint()`, `Engine.get_version_info()`, `Engine.get_singleton(name)`, `Engine.has_singleton(name)`
* **`Time`:** `Time.get_ticks_msec()`, `Time.get_ticks_usec()`, `Time.get_unix_time_from_system()`, `Time.get_datetime_dict_from_system(utc)`, `Time.get_datetime_string_from_system(utc, use_space)`, `Time.get_date_string_from_system(utc)`, `Time.get_time_string_from_system(utc)`, `Time.get_time_zone_from_system()`
* **`DisplayServer`:** `DisplayServer.window_get_size(window_id)`, `DisplayServer.window_set_size(size, window_id)`, `DisplayServer.window_get_mode(window_id)`, `DisplayServer.window_set_mode(mode, window_id)`, `DisplayServer.window_set_title(title, window_id)`, `DisplayServer.window_set_vsync_mode(vsync_mode, window_id)`, `DisplayServer.screen_get_size(screen)`, `DisplayServer.screen_get_refresh_rate(screen)`, `DisplayServer.clipboard_set(clipboard)`, `DisplayServer.clipboard_get()`, `DisplayServer.mouse_get_position()`

### 10.3 `FileAccess`, `DirAccess`, `JSON`, `ConfigFile` & `ResourceLoader`
* **`FileAccess`:** `FileAccess.open(path, mode_flags)` (`READ`, `WRITE`, `READ_WRITE`, `WRITE_READ`), `FileAccess.file_exists(path)`, `FileAccess.get_file_as_string(path)`, `FileAccess.get_file_as_bytes(path)`, `f.store_string(string)`, `f.store_line(line)`, `f.store_var(value, full_objects)`, `f.get_as_text()`, `f.get_line()`, `f.get_var(allow_objects)`, `f.get_length()`, `f.get_position()`, `f.seek(position)`, `f.eof_reached()`, `f.flush()`, `f.close()`
* **`DirAccess`:** `DirAccess.open(path)`, `DirAccess.dir_exists_absolute(path)`, `DirAccess.make_dir_recursive_absolute(path)`, `DirAccess.remove_absolute(path)`, `DirAccess.rename_absolute(from, to)`, `DirAccess.copy_absolute(from, to)`, `DirAccess.get_files_at(path)`, `DirAccess.get_directories_at(path)`
* **`JSON`:** `JSON.stringify(data, indent, sort_keys, full_precision)`, `JSON.parse_string(json_string)`
* **`ConfigFile`:** `cfg.set_value(section, key, value)`, `cfg.get_value(section, key, default)`, `cfg.has_section(section)`, `cfg.has_section_key(section, key)`, `cfg.get_sections()`, `cfg.get_section_keys(section)`, `cfg.erase_section(section)`, `cfg.save(path)`, `cfg.load(path)`
* **`ResourceLoader` / `ResourceSaver`:** `ResourceLoader.load(path, type_hint, cache_mode)`, `ResourceLoader.exists(path, type_hint)`, `ResourceLoader.load_threaded_request(path, type_hint, use_sub_threads)`, `ResourceLoader.load_threaded_get_status(path, progress)`, `ResourceLoader.load_threaded_get(path)`, `ResourceSaver.save(resource, path, flags)`

---

## Part XI: Complete Gameplay Recipes (2D, 3D, UI, AI, Save/Load)

### 11.1 2D Platformer Controller with Coyote Time & Jump Buffering
```spadescript
# platformer_controller.ss
import "godot.ss"

class PlatformerController extends CharacterBody2D:
    export var move_speed = 280.0
    export var accel = 2200.0
    export var friction = 2400.0
    export var jump_velocity = -450.0
    export var gravity = 1100.0
    export var coyote_duration = 0.12
    export var jump_buffer_duration = 0.12

    var coyote_timer = 0.0
    var jump_buffer_timer = 0.0
    var sprite = null

    func _ready():
        sprite = self.get_node_or_null("Sprite2D")
        GD.print("PlatformerController ready on " + self.name)

    func _physics_process(delta):
        var vel = self.velocity

        # Update coyote timer
        if self.is_on_floor():
            coyote_timer = coyote_duration
        else:
            coyote_timer = Mathf.max(0.0, coyote_timer - delta)
            vel.y += gravity * delta

        # Update jump buffer timer
        if Input.is_action_just_pressed("ui_accept"):
            jump_buffer_timer = jump_buffer_duration
        else:
            jump_buffer_timer = Mathf.max(0.0, jump_buffer_timer - delta)

        # Execute buffered jump if within coyote window
        if jump_buffer_timer > 0.0 and coyote_timer > 0.0:
            vel.y = jump_velocity
            jump_buffer_timer = 0.0
            coyote_timer = 0.0

        # Variable jump height on early button release
        if Input.is_action_just_released("ui_accept") and vel.y < -120.0:
            vel.y *= 0.55

        # Horizontal acceleration & deceleration
        var dir = Input.get_axis("ui_left", "ui_right")
        if dir != 0.0:
            vel.x = Mathf.move_toward(vel.x, dir * move_speed, accel * delta)
            if sprite != null:
                sprite.flip_h = dir < 0.0
        else:
            vel.x = Mathf.move_toward(vel.x, 0.0, friction * delta)

        self.velocity = vel
        self.move_and_slide()
```

### 11.2 3D First-Person Controller with Mouse Look (`CharacterBody3D`)
```spadescript
# fps_player.ss
import "godot.ss"

class FpsPlayer extends CharacterBody3D:
    export var walk_speed = 6.5
    export var sprint_speed = 10.5
    export var jump_velocity = 5.2
    export var gravity = 14.0
    export var mouse_sensitivity = 0.0025

    var head = null
    var pitch = 0.0

    func _ready():
        head = self.get_node_or_null("Head")
        Input.set_mouse_mode(Input.MOUSE_MODE_CAPTURED)

    func _input(event):
        if Input.is_action_just_pressed("ui_cancel"):
            if Input.get_mouse_mode() == Input.MOUSE_MODE_CAPTURED:
                Input.set_mouse_mode(Input.MOUSE_MODE_VISIBLE)
            else:
                Input.set_mouse_mode(Input.MOUSE_MODE_CAPTURED)

    func _physics_process(delta):
        var vel = self.velocity

        if not self.is_on_floor():
            vel.y -= gravity * delta
        elif Input.is_action_just_pressed("ui_accept"):
            vel.y = jump_velocity

        var input_dir = Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
        var forward = self.transform.basis.z
        var right = self.transform.basis.x
        var wish_dir = (right * input_dir.x + forward * input_dir.y).normalized()

        var speed = walk_speed
        if Input.is_action_pressed("ui_select"):
            speed = sprint_speed

        vel.x = Mathf.move_toward(vel.x, wish_dir.x * speed, 45.0 * delta)
        vel.z = Mathf.move_toward(vel.z, wish_dir.z * speed, 45.0 * delta)

        self.velocity = vel
        self.move_and_slide()
```

### 11.3 JSON Save/Load Manager (`FileAccess` + `JSON`)
```spadescript
# save_manager.ss
import "godot.ss"

class SaveManager extends Node:
    const SAVE_PATH = "user://savegame.json"

    func save_game(score, level_name, player_pos):
        var payload = {
            "score": score,
            "level": level_name,
            "pos_x": player_pos.x,
            "pos_y": player_pos.y,
            "timestamp": Time.get_unix_time_from_system()
        }
        var json_text = JSON.stringify(payload, "  ")
        var file = FileAccess.open(SAVE_PATH, FileAccess.WRITE)
        if file != null:
            file.store_string(json_text)
            file.close()
            GD.print("Saved game to " + SAVE_PATH)
        else:
            GD.push_error("Failed to open save file for writing!")

    func load_game():
        if not FileAccess.file_exists(SAVE_PATH):
            GD.push_warning("No save file found at " + SAVE_PATH)
            return null
        var raw = FileAccess.get_file_as_string(SAVE_PATH)
        var parsed = JSON.parse_string(raw)
        if parsed == null:
            GD.push_error("Corrupt JSON in " + SAVE_PATH)
            return null
        GD.print("Loaded save for level: " + str(parsed["level"]))
        return parsed
```

---

## Part XII: Pro Engine Internals, C++ VM, SCons & Troubleshooting

### 12.1 Two-Layer Hybrid Runtime Architecture
```text
┌──────────────────────────────────────────────────────────────────────┐
│  Gameplay Scripts (*.ss)                                             │
│  └── import "godot.ss"                                               │
└──────────────────────────────────┬───────────────────────────────────┘
                                   │ Class & Method Resolution
┌──────────────────────────────────▼───────────────────────────────────┐
│  godot.ss (37,913-Line Consolidated API Wrapper Library)             │
└──────────────────────────────────┬───────────────────────────────────┘
                                   │ C++ Engine Dispatch
┌──────────────────────────────────▼───────────────────────────────────┐
│  libspadescript_godot.linux.template_debug.x86_64.so                 │
│  ├── spadescript_sdk/libspadescript/spadescript.cpp (Lexer/Parser/VM)│
│  ├── spadescript_sdk/godot_extension/src/ (register_types.cpp)       │
│  └── libgodot-cpp.linux.template_debug.x86_64.a (77 MB Static Lib)   │
└──────────────────────────────────┬───────────────────────────────────┘
                                   │ GDExtension C ABI
┌──────────────────────────────────▼───────────────────────────────────┐
│  Godot Engine Runtime (Linux x86_64)                                 │
└──────────────────────────────────────────────────────────────────────┘
```

### 12.2 C++ Interpreter & `ExecFlow` Internals (`spadescript.cpp`)
Inside `/home/root1/SpadeScriptGodot/spadescript_sdk/libspadescript/spadescript.cpp`:
* **`Engine::execute(const std::string& source)`** runs `Lexer::tokenize()`, parses statements with `Parser::parse_program()`, instantiates a local `ExecFlow flow;`, and evaluates every top-level statement (`impl_->eval_stmt(s, flow)`).
* **`Engine::trigger_event(const std::string& event_name)`** looks up registered event handlers in `impl_->events`, allocates a local `ExecFlow flow;`, and executes each statement in the block.
* **`Engine::Impl::invoke_func(const std::shared_ptr<FuncDefStmt>& fn, const std::vector<ExprPtr>& args, ClassInstance* self_inst, ExecFlow& flow)`** snapshots the caller's `vars` map (`saved_vars`), binds positional parameters (skipping `"self"` when `self_inst` is bound), runs `fn->body->stmts`, and restores `vars` upon exit.

### 12.3 Canonical Paths & Verification Commands
| Artifact | Full Path |
| :--- | :--- |
| **Canonical `godot.ss`** | `/home/root1/SpadeScriptGodot/godot_ss_copies/godot_merged.ss` |
| **Addon `godot.ss`** | `/home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk/godot_addon/addons/spadescript/lib/godot.ss` |
| **SDK `godot.ss`** | `/home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk/spadescript_lib/godot.ss` |
| **Source `godot.ss`** | `/home/root1/SpadeScriptGodot/spadescript_src/SpadeScript/godot.ss` |
| **C++ Engine Source** | `/home/root1/SpadeScriptGodot/spadescript_sdk/libspadescript/spadescript.cpp` |
| **GDExtension Sources** | `/home/root1/SpadeScriptGodot/spadescript_sdk/godot_extension/src/` |
| **Static `godot-cpp` Archive** | `/home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk/third_party/godot-cpp/bin/libgodot-cpp.linux.template_debug.x86_64.a` |
| **Compiled `.so` Output** | `/home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk/godot_addon/addons/spadescript/bin/libspadescript_godot.linux.template_debug.x86_64.so` |

#### Inspecting Symbols & Syncing Checksums
```bash
# Search all 37,913 lines of godot.ss for any class or GD function
grep -n "func \|class " /home/root1/SpadeScriptGodot/godot_ss_copies/godot_merged.ss | head -n 60

# Verify SHA-256 parity across all installed godot.ss copies
sha256sum \
  /home/root1/SpadeScriptGodot/godot_ss_copies/godot_merged.ss \
  /home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk/spadescript_lib/godot.ss \
  /home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk/godot_addon/addons/spadescript/lib/godot.ss \
  /home/root1/SpadeScriptGodot/spadescript_src/SpadeScript/godot.ss

# Verify compiled GDExtension shared library exports
nm -D /home/root1/SpadeScriptGodot/spadescript_godot_mono_sdk/godot_addon/addons/spadescript/bin/libspadescript_godot.linux.template_debug.x86_64.so | grep spadescript
```

### 12.4 Troubleshooting Matrix
| Issue | Cause | Solution |
| :--- | :--- | :--- |
| **`RuntimeError: No .cpp source files found`** | `SConstruct` did not scan `spadescript_sdk/`. | Include `spadescript_sdk/libspadescript` and `spadescript_sdk/godot_extension/src` in `SConstruct`. |
| **`error: 'flow' is not a type` / `'flow' was not declared`** | Duplicate `, flow)` parameter in `invoke_func` or missing `ExecFlow flow;` in `execute`/`trigger_event`. | Ensure `invoke_func` signature ends with `ExecFlow& flow)` and declare `ExecFlow flow;` locally before `eval_stmt`. |
| **Multiple `main()` definitions at link time** | CMake compiler ID probes (`CMakeCXXCompilerId.cpp`) or `godot-cpp/test/` files were compiled into the `.so`. | Filter out `build`, `CMakeFiles`, `test`, and `tests` directories when collecting `.cpp` files in `SConstruct`. |
| **Slow multi-minute `SCons` builds** | `SConstruct` recompiling ~900 `godot-cpp/gen/src/**/*.cpp` files instead of linking the prebuilt `77 MB` `.a` archive. | Keep only `godot-cpp/include`, `gen/include`, and `gdextension` in `CPPPATH` and link `libgodot-cpp.linux.template_debug.x86_64.a`. |
| **Godot fails to load GDExtension** | Path or entry symbol mismatch in `spadescript.gdextension`. | Confirm `entry_symbol = "spadescript_godot_library_init"` and `linux.debug.x86_64 = "res://addons/spadescript/bin/libspadescript_godot.linux.template_debug.x86_64.so"`. |