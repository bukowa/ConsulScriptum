---
title: "Lua Console in Battles"
description: "Open the Consul console in Total War battles in Rome II, Attila and ToB, and run Lua on the battlefield."
---

# Battle mode

Consul also works in battles, in all three games. The console, Scriptum and your own Lua code are available there just like in the campaign.

## How to enable

Consul works in a battle only if the battle has a battle script. Without one the game does not provide `UIComponent`, so Consul cannot show its window or console. **ToB** has one in every battle. **Rome II** and **Attila** have none in a normal battle, so you first tell the game to use Consul's:

:::tabs key:game
== Rome II & Attila
1. **Load a campaign.**
2. **Run the command** in the console:
   ```bash
   /use_in_battle
   ```
3. **Start a battle** from the campaign. The Consul window is available in this battle and all later ones.

Run the same command again to turn battle mode off.

== ToB
Battle mode is always on. Open the console in battle with your usual toggle key.
:::

## Performance & Constraints

::: warning Performance impact (Rome II & Attila)
Battle mode makes the game load its battle scripting interface and send it events such as every missile hit. This can lower performance in large battles. Turn battle mode off when you do not need it.
:::

::: warning Campaign battles only (Rome II & Attila)
Battle mode does not work in custom or historical battles, because the game does not load the scripting interface there. See [Technical Limitations](./technical-limitations#battle-mode).
:::

## Example Script

In battle, the global `bm` (battle manager) gives you access to everything on the battlefield. For all methods see the Battle API of [Rome II](../reference/rome2-battle-api), [Attila](../reference/attila-battle-api) and [Thrones of Britannia](../reference/tob-battle-api).

This script lists every alliance, army and unit. Run it from [Scriptum](./scriptum-manual):

```lua
-- clear the console output for a nice view
consul.console.clear()

-- shortcut for writing into consul console
function wr(x)
    consul.console.write(x)
end

wr("how many alliances in battle?")
wr(bm:alliances():count())

for i = 1, bm:alliances():count() do
    local alliance = bm:alliances():item(i)
    wr("alliance " .. i .. " has " .. alliance:armies():count() .. " armies")

    for j = 1, alliance:armies():count() do
        local army = alliance:armies():item(j)
        wr("  army " .. j .. " has " .. army:units():count() .. " units")

        -- create controller
        local uc = army:create_unit_controller()

        local unit_types = {}
        for k = 1, army:units():count() do
            local unit = army:units():item(k)

            -- add each unit to the controller
            uc:add_units(unit)

            -- gather info for printing
            local utype = unit:type()
            local uname = unit:name()
            local men_alive = unit:number_of_men_alive()
            local men_start = unit:initial_number_of_men()
            table.insert(unit_types, utype .. " (" .. uname .. ", " .. men_alive .. "/" .. men_start .. ")")
        end
        
        wr("    units: " .. table.concat(unit_types, ", "))
    end
end
```

## Custom battle scripts

To start your own code automatically in every battle, for example from a mod, see [Custom battle scripts](./custom-battle-scripts). It also explains what battle mode changes in the game.

## Video Tutorial (Rome II Example)

The process for enabling battle mode in Attila is identical to the Rome II process shown below:

<div style="position: relative; padding-bottom: 56.25%; height: 0; overflow: hidden; max-width: 100%; border-radius: 8px; box-shadow: 0 4px 20px rgba(0,0,0,0.4); margin: 1.5rem 0;">
  <iframe 
    src="https://www.youtube.com/embed/NDv9TTjyqgM" 
    style="position: absolute; top: 0; left: 0; width: 100%; height: 100%; border: 0;" 
    allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" 
    allowfullscreen>
  </iframe>
</div>
