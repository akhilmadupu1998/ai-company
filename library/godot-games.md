---
name: godot-games
roles: developer, designer
use-when: games in Godot
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

Versions move: check the project's version and its docs (Context7) before using a setting named here. Follow the project's own style first.
## GDScript Typing and Structure
- Annotate every parameter and return type (including `-> void`), use `:=` when the right-hand side makes the type obvious, and use `as` casts followed by a `null` check.
- Use typed arrays (`Array[Enemy]`), typed dictionaries on Godot 4.4+, and `StringName` literals (`&"player"`) for frequently compared IDs or keys.
- Order each script as: `class_name`, `extends`, doc comment, signals, enums, constants, `@export` vars, public vars, private vars, `@onready` vars, built-in callbacks (`_init`, `_ready`, `_process`), then custom methods.
- Keep game rules in plain `RefCounted` or `Resource` classes so they can run headlessly without a renderer, leaving Nodes for drawing and forwarding input.
- Name files/folders/functions/variables in `snake_case`, classes in `PascalCase`, constants/enums in `CONSTANT_CASE`, private members with leading `_`, and signals in past-tense `snake_case`.
## Scene Tree, Signals, and Data
- Call down, signal up: parents invoke methods on children, while children emit signals via `signal_name.emit()` and never call `get_parent()`.
- Reference siblings without fragile `get_node("../../...")` paths; prefer `%UniqueName`, `@export var target: Node`, a shared ancestor connecting signals, or groups (`add_to_group`, `get_nodes_in_group`).
- Connect signals with a `Callable`, use `CONNECT_ONE_SHOT` for single-use reactions, `.bind()` for extra arguments, and never use signals for per-frame data.
- Store designer-editable data in `.tres` `Resource` files; call `duplicate()` before mutating a shared resource at runtime so other instances do not change too.
- Never load `.tres` or `.res` files from untrusted paths because they can embed scripts; use JSON or `ConfigFile` for user-provided saves.
- Limit autoloads to cross-scene singletons (event bus, settings, scene transitions, saves), never per-level state, and treat each autoload as a public API.
## Timing, Input, and Lifecycle
- Put physics and movement in `_physics_process(delta)`, visuals/UI in `_process(delta)`, and gameplay input in `_unhandled_input(event)` so UI can consume events first.
- Scale manual per-frame additions by `delta`, but do not multiply `velocity` by `delta` before `move_and_slide()` because it applies `delta` internally.
- Read named `InputMap` actions (e.g., `Input.get_vector(...)`) instead of hard-coded `KEY_*` constants so rebinding and gamepads work.
- Disable idle processing with `set_process(false)`, and check `is_instance_valid(obj)` after every `await` before touching a node.
- Use `queue_free()` instead of `free()` for safe end-of-frame removal, free nodes detached via `remove_child()`, never read `@onready` vars in `_init()`, and use `get_node_or_null()` when absence is valid.
## Headless Testing and CI
- Focus most tests on layer 1 (`RefCounted`/`Resource` logic in milliseconds) rather than layer 2 scene tests or manual playtesting.
- For zero-dependency checks, run a test scene with `godot --headless --path . res://tests/verify_logic.tscn` and call `get_tree().quit(1 if _failed > 0 else 0)`; using a scene loads autoloads, unlike `--script`.
- When using gdUnit4, wrap created nodes in `auto_free(...)`, reset shared autoloads in `before_test()`, and run `godot --path . -s -d --remote-debug tcp://127.0.0.1:0 res://addons/gdUnit4/bin/GdUnitCmdTool.gd -a res://tests` (add `--ignoreHeadlessMode` if no input simulation is used, or use `xvfb` on Linux CI for `simulate_*`).
- When using GUT, wrap nodes in `autofree(...)` and run `godot --headless --path . -s addons/gut/gut_cmdln.gd -gdir=res://test -gexit`; do not mix gdUnit4 and GUT in one project.
- Seed a `RandomNumberGenerator` (`rng.seed = 12345`) for deterministic tests, and `await` signals or `simulate_frames` instead of wall-clock sleeps.
- On fresh CI checkouts, run `godot --headless --path . --import` before tests (and cache `.godot/`), since headless runs fail without imported assets.
## Check before done
- Run `godot --headless --path . --check-only --script res://scripts/player.gd` for fast syntax checks (noting it does not register autoloads).
- Run `godot --headless --path . --quit-after 5` to verify the main scene boots without load-time errors.
- Run your headless test suite (check scene, gdUnit4, or GUT) and confirm a `0` exit code with zero leaked-node or orphan warnings.
- Verify no untyped public APIs, hard-coded `KEY_*` checks, `get_parent()` calls, or unguarded post-`await` node accesses remain.
