---
title: "Custom Battle Scripts"
description: "Run your own Lua script in Total War campaign battles: how battle scripts and overrides work in Rome II, Attila and Thrones of Britannia, what they change, and how to add one."
---

# Custom battle scripts

A battle script is a Lua file that controls a battle: it can read and command units, move the camera and react to what happens. Use one when your mod needs its own code in battles.

Battle scripts are a feature of the game, not of Consul. Your mod can use them without Consul installed. This page uses the Consul console only to test the script quickly.

## Why you need an override

Every battle runs `lua_scripts/battle_scripted.lua`, in all three games. Mods load there and receive events such as `UICreated`. But that file cannot touch the battle: `empire_battle`, `bm` and `UIComponent` do not exist in it.

The game gives these only to a second file, the **battle script**. The games differ in whether a normal battle has one:

| | Rome II & Attila | ToB |
|---|---|---|
| `battle_scripted.lua` | Always runs | Always runs |
| Battle script | **None** | `script/default_battle/battle_start.lua` |
| Battle API (`bm`, `UIComponent`) | Only with a battle script | Always |
| Consul window in battle | After `/use_in_battle` | Always |
| Your override | **Adds** a battle script | **Replaces** the default one |

- **Rome II & Attila**: Consul's file is loaded in every battle, but without a battle script Consul does not work at all. There is no `UIComponent`, so it cannot show its window or console, and there is no `bm` to control the battle. An override gives the battle a script, and the game then adds both. `/use_in_battle` is such an override: it points to Consul's own battle script.
- **ToB**: every battle already has a battle script, and Consul opens its window from there. An override makes the game run your file instead.

An override is one call in the campaign, `add_custom_battlefield`. It tells the game: battles fought in this area use this battle script. Attila's own prologue adds its battle scripts the same way.

## How a battle loads

1. The game starts a new Lua environment and runs `battle_scripted.lua`. Variables from the campaign are not there.
2. If the battle has a battle script, the game prepares the battle API for it. The script does not run yet.
3. The battle UI is created and `UICreated` fires. Only code loaded in step 1 receives it.
4. The battle starts updating and your battle script runs. It can read the globals from step 1, such as `consul`.
5. Your script receives timers, events and [battle phases](#battle-phases). They stop after the `Complete` phase.
6. The battle closes and its Lua is gone. The campaign loads again in a new Lua environment, so write to a file if you need to pass data back.

## What an override changes

The battle itself stays the same: same map, armies and rules. Your script only adds what you write in it. There are some side effects:

- **Performance (Rome II & Attila).** The game loads the battle API and records an event for every hit on a soldier. Large battles can run slower. ToB does this in every battle anyway.
- **One script per battle.** If several overrides cover the same place, only the one added first runs. This includes overrides from other mods.
- **Saved with the campaign.** The override stays in the save game until you [remove it](#remove-the-override).
- **Campaign battles only.** Custom battles, historical battles and replays do not use it.
- **Advisor (Attila).** The advisor options are disabled during the battle.
- **Prologue (Attila).** An override for the whole map can replace the scripts of the tutorial battles.

## Step 1) Create the battle script

Add this file to your `.pack` as `my_mod/my_battle.lua`:

:::tabs key:game
== Rome II & Attila
```lua
if consul and consul.config.read().battle.use_in_battle then
    -- battle mode is on: load Consul, which also creates bm
    require("consul_battle")
else
    require("lua_scripts.Battle_Script_Header")
    bm = battle_manager:new(empire_battle:new())
end

bm:register_phase_change_callback("Deployed", function()
    local file = io.open("my_battle.log", "a")
    file:write("The battle has started!\n")
    file:close()
end)
```

Your script runs instead of Consul's. The first block loads Consul for players who use `/use_in_battle`, so they keep the Consul window. Your mod works without Consul too.

== ToB
```lua
-- run the default script first: it creates bm and loads Consul
dofile("script/default_battle/battle_start.lua")

bm:register_phase_change_callback("Deployed", function()
    local file = io.open("my_battle.log", "a")
    file:write("The battle has started!\n")
    file:close()
end)
```

Your script runs instead of the default one. The first line runs the default script anyway, so the battle advice and the Consul window still work. Your mod works without Consul too.
:::

## Step 2) Add the override in the campaign

Save this file as `use_my_battle.lua` in the game root folder:

:::tabs key:game
== Attila
```lua
local game = require("lua_scripts.EpisodicScripting").game_interface

game:remove_custom_battlefield("my_battle")
game:add_custom_battlefield("my_battle", 0, 0, 1000000, false, "", "my_mod/my_battle.lua", "", 0, false, false)

-- the first matching entry is used, so move Consul's behind this one
if consul then consul.battle.setup() end
```

== Rome II
```lua
local game = require("lua_scripts.EpisodicScripting").game_interface

game:remove_custom_battlefield("my_battle")
game:add_custom_battlefield("my_battle", 0, 0, 1000000, false, "", "my_mod/my_battle.lua", "", 0)

-- the first matching entry is used, so move Consul's behind this one
if consul then consul.battle.setup() end
```

== ToB
```lua
local game = require("lua_scripts.EpisodicScripting").game_interface

game:remove_custom_battlefield("my_battle")
game:add_custom_battlefield("my_battle", 0, 0, 1000000, false, "", "my_mod/my_battle.lua", "", 0, false, false)
```
:::

Load a campaign and run the file from the console:

```lua
dofile("use_my_battle.lua")
```

## Step 3) Start a battle

Start any battle from the campaign. When the fighting begins, `my_battle.log` appears in the game root folder.

## Step 4) Move it into your mod

Put the code from Step 2 into your mod's campaign script. Run it after the campaign has loaded: requiring `EpisodicScripting` at the top of a file breaks the campaign.

## Remove the override

Run this in the campaign, then save the game. Do this before you remove your mod, because the save game still points to its script:

```lua
consul._game():remove_custom_battlefield("my_battle")
```

## Reference

### Battlefield arguments

| Argument | Example | Description |
|----------|---------|-------------|
| Id | `"my_battle"` | Used to remove the entry later |
| X, Y | `0, 0` | Centre of the area on the campaign map |
| Radius | `1000000` | Size of the area. This value covers the whole map |
| Loading screen | `""` | Empty keeps the normal one |
| Script | `"my_mod/my_battle.lua"` | Path of the battle script |
| Battle | `""` | Empty keeps the normal battle |

For the full list, see [add_custom_battlefield](../reference/attila-campaign-api#game-add-custom-battlefield).

### Battle phases

The phase names in Attila, for `register_phase_change_callback`:

| Phase | When |
|-------|------|
| `Deployment` | Players place their units |
| `Deployed` | The fighting starts |
| `VictoryCountdown` | One side has won, the countdown is running |
| `Complete` | The battle is over |

### Battle API

`bm` combines the game's [empire_battle](../reference/attila-battle-api#empire-battle) interface with helpers such as `callback` and `watch`. See the Battle API of [Rome II](../reference/rome2-battle-api), [Attila](../reference/attila-battle-api) and [Thrones of Britannia](../reference/tob-battle-api).
