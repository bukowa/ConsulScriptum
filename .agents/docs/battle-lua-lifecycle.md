# Battle Lua lifecycle

A battle has two Lua environments. Confusing them is the usual cause of "Consul is loaded but does nothing in battle".

| | Main environment | Battle script environment |
|---|---|---|
| File | `data/lua_scripts/battle_scripted.lua` | The battle's script filename |
| Exists | Always | Only when the battle has a script filename |
| Provides | Plain Lua, `events`, `conditions`, `effect` | `empire_battle`, `battle.*`, `UIComponent` |
| Runs | While the battle is being created | On the first battle tick |

## Why there is no UIComponent without a battle script

`UIComponent` is not part of the game's basic Lua. Each scripting environment has to register it, and only four do:

- the campaign script environment
- the battle script environment
- the frontend script environment
- the autorun script environment

The main battle environment is not one of them. In Rome II and Attila a normal battle has no battle script environment, so nothing registers `UIComponent` in that battle. It is missing, not hidden: no `require`, `_G` lookup or later event can reach it.

`UICreated` still fires and `context.component` still holds a pointer, but it is a bare value with no methods. Without `UIComponent(...)` to wrap it, it is useless.

This is why Consul does not work at all in such a battle, although its file loads. The only fix is to give the battle a script filename.

## Order

1. The campaign, its UI and its Lua are destroyed. No Lua value survives into the battle.
2. The main environment is created and `battle_scripted.lua` runs.
3. If the battle has a script filename, the battle script environment is created and the battle API is registered. The file does not run yet.
4. The battle UI is created and fires `UICreated` into the main environment. `UIComponent` is `nil` there, and the battle script has not run, so it cannot listen for this event.
5. On the first battle tick the battle script runs. UI setup skipped in step 4 has to be done here.
6. Each tick delivers timers, command events and phase changes to the battle script. They stop once the phase is `Complete`.
7. The battle script environment is destroyed, then the main one. The campaign is created again with new Lua. Pass data between campaign and battle through files.

## What the two environments share

Both are threads of one Lua state, each with its own table of globals. A failed lookup goes from the battle script to the main environment, then to the shared `_G`.

| Code | Visible to |
|---|---|
| `x = 1` in `battle_scripted.lua` | Both |
| `x = 1` in the battle script | The battle script only |
| `_G.x = 1` in either | Both, unless a plain global `x` hides it |

`package.loaded` is shared too, and this has a non-obvious effect. A function keeps the globals of the environment that loaded its file. Consul is loaded by the main environment, so inside Consul's functions `UIComponent`, `empire_battle` and `bm` stay `nil` even when the battle script calls them. `require("consul")` in the battle script returns the same loaded module and does not change this.

The battle script therefore has to hand the values over: `consul.ui._UIComponent = UIComponent`, `consul.bm = bm`. Any new battle feature inside Consul must use these fields, never the bare globals.

## Where the script filename comes from

- **Rome II, Attila:** empty in a normal battle, so there is no battle script. Custom and historical battles do not use campaign overrides. A replay never gets a battle script.
- **ToB:** falls back to `script/default_battle/battle_start.lua` when it is empty, so the battle API always exists.
- **All games:** `add_custom_battlefield` sets it for campaign battles inside its radius. In ToB this replaces the default file, and Consul with it, unless the new script loads the default one.

Override entries are kept in a list that is saved with the campaign:

- The first entry that covers the battle wins, so registration order matters between mods.
- Adding does not check for an existing id. Call `remove_custom_battlefield(id)` first, or every load adds a duplicate.
- `remove_custom_battlefield(id)` removes all entries with that id. An entry left behind by an uninstalled mod still points to its missing file.
- Attila's prologue registers its own battles this way. An override for the whole map can take them over.

## Consul's entry points

| Game | File | Registered by |
|---|---|---|
| Rome II, Attila | `src/consul/consul_battle.lua` | `consul.battle.setup()` on campaign `UICreated`, when `/use_in_battle` is on |
| ToB | `src/script/default_battle/battle_start.lua` | Replaces the game's default file in the pack |

## Rules

- Check `consul.is_in_battle_script` before using the battle API. A loaded Consul does not mean it exists.
- Never rely on `UICreated` inside a battle script. Call the setup directly.
- An error while the battle script loads stops the rest of the file and shows nothing on screen. When a script "does nothing", write to a log file from its first line.
- A misspelled phase name in `register_phase_change_callback` is never called and gives no error.
- A battle script costs performance in Rome II and Attila: the game queues an event for every hit. Do not enable one by default.

## How sure this is

Confirmed in all three games:

- `battle_scripted.lua` always loads
- the condition for creating the battle script environment, and ToB's default file
- the four places that register `UIComponent`, and that the main battle environment is not one of them

The exact order of steps and the sharing rules were traced only in Attila. Test them in the game before relying on them in Rome II or ToB.
