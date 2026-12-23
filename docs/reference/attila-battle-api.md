---
title: "Total War: Attila Battle Scripting - Lua API Reference"
titleTemplate: false
description: "Total War: Attila battle scripting for modders: every Lua method of empire_battle, battle.unit, battle.camera and more, with arguments, return values and pitfalls."
pageClass: engine-api
outline: [2, 3]
---

# Attila Battle API Reference {#top}

Every Lua method of the Attila battle, with arguments, return values and pitfalls.

To run code in a battle, see [Custom battle scripts](../guide/custom-battle-scripts).

Lists count from 1 (campaign lists count from 0), a wrong or extra argument usually raises a Lua error, and orders take effect a moment later. If no return value is listed, ignore what the method returns.

::: warning Reverse-engineered, not official
These descriptions come from reading the game's compiled code, not from Creative Assembly documentation. They can be wrong. Test anything you depend on in game, especially the notes on crashes and edge cases.
:::

<p class="api-group">Start here</p>
<div class="api-index">
<a href="#empire-battle"><span class="name">empire_battle</span><span class="count">76</span><span class="text">The battle itself: its armies, camera, music, timers and event handlers.</span></a>
<a href="#battle-alliances"><span class="name">battle.alliances</span><span class="count">2</span><span class="text">The alliances in the battle.</span></a>
<a href="#battle-alliance"><span class="name">battle.alliance</span><span class="count">5</span><span class="text">One side of the battle: its armies and orders for its AI.</span></a>
<a href="#battle-armies"><span class="name">battle.armies</span><span class="count">2</span><span class="text">The armies of an alliance.</span></a>
<a href="#battle-army"><span class="name">battle.army</span><span class="count">11</span><span class="text">An army in the battle: its units and ships, its commander and its faction.</span></a>
</div>

<p class="api-group">Units and orders</p>
<div class="api-index">
<a href="#battle-units"><span class="name">battle.units</span><span class="count">4</span><span class="text">The units of an army.</span></a>
<a href="#battle-unit"><span class="name">battle.unit</span><span class="count">44</span><span class="text">A land unit.</span></a>
<a href="#battle-unit-controller"><span class="name">battle.unit_controller</span><span class="count">66</span><span class="text">Gives orders to a set of units of one army.</span></a>
<a href="#battle-ai-unit-controller"><span class="name">battle.ai_unit_controller</span><span class="count">6</span><span class="text">Units handed to the AI with an objective: attack a unit, defend a place or move.</span></a>
<a href="#battle-ships"><span class="name">battle.ships</span><span class="count">2</span><span class="text">The ships of an army.</span></a>
<a href="#battle-ship"><span class="name">battle.ship</span><span class="count">11</span><span class="text">A ship and its crew.</span></a>
</div>

<p class="api-group">Battlefield</p>
<div class="api-index">
<a href="#battle-buildings"><span class="name">battle.buildings</span><span class="count">4</span><span class="text">The buildings on the battlefield.</span></a>
<a href="#battle-building"><span class="name">battle.building</span><span class="count">15</span><span class="text">A building on the battlefield.</span></a>
<a href="#battle-assault-equipment"><span class="name">battle.assault_equipment</span><span class="count">2</span><span class="text">The siege vehicles on the battlefield.</span></a>
<a href="#battle-vehicle"><span class="name">battle.vehicle</span><span class="count">1</span><span class="text">A siege vehicle.</span></a>
<a href="#battle-weather"><span class="name">battle.weather</span><span class="count">8</span><span class="text">Weather and lighting.</span></a>
</div>

<p class="api-group">Presentation and events</p>
<div class="api-index">
<a href="#battle-camera"><span class="name">battle.camera</span><span class="count">13</span><span class="text">The battle camera.</span></a>
<a href="#battle-subtitles"><span class="name">battle.subtitles</span><span class="count">10</span><span class="text">Subtitles shown during the battle.</span></a>
<a href="#battle-sound-effect"><span class="name">battle_sound_effect</span><span class="count">4</span><span class="text">A sound you can play in the battle.</span></a>
<a href="#battle-debug-drawing"><span class="name">battle.debug_drawing</span><span class="count">6</span><span class="text">Draws lines, circles and pegs on the ground for testing.</span></a>
<a href="#battle-commandevent"><span class="name">battle.commandevent</span><span class="count">7</span><span class="text">What happened, passed to the functions registered with register_command_handler() and register_battle_phase_handler().</span></a>
</div>

<p class="api-group">Positions</p>
<div class="api-index">
<a href="#battle-vector"><span class="name">battle_vector</span><span class="count">11</span><span class="text">A point or direction on the battlefield; y is the height.</span></a>
<a href="#battle-location"><span class="name">battle_location</span><span class="count">2</span><span class="text">A position that can be passed to unit orders instead of a battle_vector.</span></a>
</div>

## battle.ai_unit_controller {#battle-ai-unit-controller}

<p class="api-meta"><code>battle.ai_unit_controller</code> · 6 methods · <a href="#top">back to index</a></p>

Units handed to the AI with an objective: attack a unit, defend a place or move. Create it with create_ai_unit_planner() on an alliance.

<div class="api-method">

### <span class="ignore-header api-recv">ai_unit_controller:</span>add_units<span class="ignore-header api-args">(...)</span> {#battle-ai-unit-controller-add-units}

<div class="api-body">
<p>Adds units to the planner.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>...</strong> (<a href="#battle-unit"><em>battle.unit</em></a>) – One or more units.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Adding a unit twice raises a Lua error.</li><li>Stops at the first argument that is not a unit object, so later units are not added.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">ai_unit_controller:</span>attack_unit<span class="ignore-header api-args">(unit)</span> {#battle-ai-unit-controller-attack-unit}

<div class="api-body">
<p>Orders the AI to attack a unit.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>unit</strong> (<a href="#battle-unit"><em>battle.unit</em></a>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">ai_unit_controller:</span>clear_objective<span class="ignore-header api-args">()</span> {#battle-ai-unit-controller-clear-objective}

<div class="api-body">
<p>Removes the current objective.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">ai_unit_controller:</span>defend_position<span class="ignore-header api-args">(position, radius)</span> {#battle-ai-unit-controller-defend-position}

<div class="api-body">
<p>Orders the AI to defend an area.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>position</strong> (<a href="#battle-vector"><em>battle_vector</em></a>) – Height is ignored.<br><strong>radius</strong> (<em>number</em>)</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing without exactly two arguments.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">ai_unit_controller:</span>move_to_position<span class="ignore-header api-args">(position)</span> {#battle-ai-unit-controller-move-to-position}

<div class="api-body">
<p>Orders the AI to move to a position.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>position</strong> (<a href="#battle-vector"><em>battle_vector</em></a>) – Height is ignored.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing without exactly one argument.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">ai_unit_controller:</span>remove_units<span class="ignore-header api-args">(...)</span> {#battle-ai-unit-controller-remove-units}

<div class="api-body">
<p>Takes units out of the planner.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>...</strong> (<a href="#battle-unit"><em>battle.unit</em></a>) – One or more units.</td></tr></tbody></table>
</div>

</div>

## battle.alliance {#battle-alliance}

<p class="api-meta"><code>battle.alliance</code> · 5 methods · <a href="#top">back to index</a></p>

One side of the battle: its armies and orders for its AI.

<div class="api-method">

### <span class="ignore-header api-recv">alliance:</span>armies<span class="ignore-header api-args">()</span> {#battle-alliance-armies}

<div class="api-body">
<p>The armies of the alliance.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#battle-armies"><em>battle.armies</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">alliance:</span>create_ai_unit_planner<span class="ignore-header api-args">()</span> {#battle-alliance-create-ai-unit-planner}

<div class="api-body">
<p>Creates a planner that lets the AI control chosen units towards an objective you set.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#battle-ai-unit-controller"><em>battle.ai_unit_controller</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">alliance:</span>force_ai_plan_type_attack<span class="ignore-header api-args">()</span> {#battle-alliance-force-ai-plan-type-attack}

<div class="api-body">
<p>Makes the AI of this alliance use an attack plan.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">alliance:</span>force_ai_plan_type_defend<span class="ignore-header api-args">()</span> {#battle-alliance-force-ai-plan-type-defend}

<div class="api-body">
<p>Makes the AI of this alliance use a defence plan.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">alliance:</span>force_snap_ai_to_hint_lines<span class="ignore-header api-args">()</span> {#battle-alliance-force-snap-ai-to-hint-lines}

<div class="api-body">
<p>Makes the AI of this alliance snap to the hint lines of the map.</p>
</div>

</div>

## battle.alliances {#battle-alliances}

<p class="api-meta"><code>battle.alliances</code> · 2 methods · <a href="#top">back to index</a></p>

The alliances in the battle. Get it with empire_battle:alliances().

<div class="api-method">

### <span class="ignore-header api-recv">alliances:</span>count<span class="ignore-header api-args">()</span> {#battle-alliances-count}

<div class="api-body">
<p>Number of alliances.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">alliances:</span>item<span class="ignore-header api-args">(index)</span> {#battle-alliances-item}

<div class="api-body">
<p>The alliance at a 1-based index.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>index</strong> (<em>integer</em>) – From 1 to count().</td></tr><tr><th>Return type</th><td><a href="#battle-alliance"><em>battle.alliance</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Any other index raises a Lua error.</li></ul></div>
</div>

</div>

## battle.armies {#battle-armies}

<p class="api-meta"><code>battle.armies</code> · 2 methods · <a href="#top">back to index</a></p>

The armies of an alliance.

<div class="api-method">

### <span class="ignore-header api-recv">armies:</span>count<span class="ignore-header api-args">()</span> {#battle-armies-count}

<div class="api-body">
<p>Number of armies.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">armies:</span>item<span class="ignore-header api-args">(index)</span> {#battle-armies-item}

<div class="api-body">
<p>The army at a 1-based index.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>index</strong> (<em>integer</em>) – From 1 to count().</td></tr><tr><th>Return type</th><td><a href="#battle-army"><em>battle.army</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Any other index raises a Lua error.</li></ul></div>
</div>

</div>

## battle.army {#battle-army}

<p class="api-meta"><code>battle.army</code> · 11 methods · <a href="#top">back to index</a></p>

An army in the battle: its units and ships, its commander and its faction.

<div class="api-method">

### <span class="ignore-header api-recv">army:</span>army_handicap<span class="ignore-header api-args">()</span> {#battle-army-army-handicap}

<div class="api-body">
<p>The battle difficulty handicap of the army.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>In later Total War games 1 means easy, 0 normal, -1 hard and -2 very hard. Not confirmed for this game.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">army:</span>change_faction<span class="ignore-header api-args">(faction_key)</span> {#battle-army-change-faction}

<div class="api-body">
<p>Changes the faction of the army.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Key from the <code>factions</code> table.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">army:</span>create_unit_controller<span class="ignore-header api-args">()</span> {#battle-army-create-unit-controller}

<div class="api-body">
<p>Creates an empty unit controller for this army. Add units to it, then give them orders.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>nil if the army has no units.</td></tr><tr><th>Return type</th><td><a href="#battle-unit-controller"><em>battle.unit_controller</em></a> | <em>nil</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">army:</span>enable_army_destruction_morale_effect<span class="ignore-header api-args">(enable)</span> {#battle-army-enable-army-destruction-morale-effect}

<div class="api-body">
<p>Sets whether the morale of the army can break as a whole.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>enable</strong> (<em>boolean</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">army:</span>get_reinforcement_ships<span class="ignore-header api-args">()</span> {#battle-army-get-reinforcement-ships}

<div class="api-body">
<p>The ships of the army that reinforces this one.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#battle-ships"><em>battle.ships</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>With several reinforcing armies you get the last one.</li><li>Without reinforcements the result is not nil but a meaningless value. Check get_reinforcement_units() first: it does return nil.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">army:</span>get_reinforcement_units<span class="ignore-header api-args">()</span> {#battle-army-get-reinforcement-units}

<div class="api-body">
<p>The units of the army that reinforces this one.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>nil without reinforcements.</td></tr><tr><th>Return type</th><td><a href="#battle-units"><em>battle.units</em></a> | <em>nil</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>With several reinforcing armies you get only the first one.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">army:</span>is_commander_alive<span class="ignore-header api-args">()</span> {#battle-army-is-commander-alive}

<div class="api-body">
<p>Whether the commander of the army is alive.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">army:</span>is_commander_invincible<span class="ignore-header api-args">()</span> {#battle-army-is-commander-invincible}

<div class="api-body">
<p>Whether the commander of the army was set up as invincible.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">army:</span>quit_battle<span class="ignore-header api-args">()</span> {#battle-army-quit-battle}

<div class="api-body">
<p>Makes the army leave the battle, as if its player quit.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">army:</span>ships<span class="ignore-header api-args">()</span> {#battle-army-ships}

<div class="api-body">
<p>The ships of the army.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#battle-ships"><em>battle.ships</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">army:</span>units<span class="ignore-header api-args">()</span> {#battle-army-units}

<div class="api-body">
<p>The land units of the army.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#battle-units"><em>battle.units</em></a></td></tr></tbody></table>
</div>

</div>

## battle.assault_equipment {#battle-assault-equipment}

<p class="api-meta"><code>battle.assault_equipment</code> · 2 methods · <a href="#top">back to index</a></p>

The siege vehicles on the battlefield. Get it with empire_battle:assault_equipment().

<div class="api-method">

### <span class="ignore-header api-recv">assault_equipment:</span>vehicle_count<span class="ignore-header api-args">()</span> {#battle-assault-equipment-vehicle-count}

<div class="api-body">
<p>Number of vehicles.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">assault_equipment:</span>vehicle_item<span class="ignore-header api-args">(index)</span> {#battle-assault-equipment-vehicle-item}

<div class="api-body">
<p>The vehicle at a 1-based index.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>index</strong> (<em>integer</em>) – From 1 to vehicle_count().</td></tr><tr><th>Return type</th><td><a href="#battle-vehicle"><em>battle.vehicle</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Any other index raises a Lua error.</li></ul></div>
</div>

</div>

## battle.building {#battle-building}

<p class="api-meta"><code>battle.building</code> · 15 methods · <a href="#top">back to index</a></p>

A building on the battlefield.

<div class="api-method">

### <span class="ignore-header api-recv">building:</span>alliance_owner_id<span class="ignore-header api-args">()</span> {#battle-building-alliance-owner-id}

<div class="api-body">
<p>The internal id of the alliance that owns the building.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>4294967295 if nobody owns it.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">building:</span>capacity<span class="ignore-header api-args">()</span> {#battle-building-capacity}

<div class="api-body">
<p>Meant to return how many men fit in the building.</p>
<div class="api-note"><p class="title">Note</p><ul><li>Does not work: the engine has no code behind it and the result is meaningless.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">building:</span>central_position<span class="ignore-header api-args">()</span> {#battle-building-central-position}

<div class="api-body">
<p>The centre of the building.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#battle-vector"><em>battle_vector</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">building:</span>change_immune_to_catching_fire<span class="ignore-header api-args">(flammable)</span> {#battle-building-change-immune-to-catching-fire}

<div class="api-body">
<p>Sets whether the building can catch fire.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>flammable</strong> (<em>boolean</em>) – <code>true</code>: it can catch fire. <code>false</code>: it cannot.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Works the opposite way to its name: pass <code>false</code> to make the building immune.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">building:</span>change_immune_to_fire_damage<span class="ignore-header api-args">(immune)</span> {#battle-building-change-immune-to-fire-damage}

<div class="api-body">
<p>Sets whether fire can damage the building.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>immune</strong> (<em>boolean</em>) – <code>true</code> protects it.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">building:</span>change_is_destructible<span class="ignore-header api-args">(destructible)</span> {#battle-building-change-is-destructible}

<div class="api-body">
<p>Sets whether the building can be destroyed.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>destructible</strong> (<em>boolean</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">building:</span>change_on_fire<span class="ignore-header api-args">([on_fire])</span> {#battle-building-change-on-fire}

<div class="api-body">
<p>Sets the building on fire or puts the fire out.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>on_fire</strong> (<em>boolean</em>, optional) – Default <code>true</code>.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">building:</span>currently_garrisoned<span class="ignore-header api-args">()</span> {#battle-building-currently-garrisoned}

<div class="api-body">
<p>Meant to return the garrison of the building.</p>
<div class="api-note"><p class="title">Note</p><ul><li>Does not work: the engine has no code behind it and the result is meaningless.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">building:</span>destroy<span class="ignore-header api-args">()</span> {#battle-building-destroy}

<div class="api-body">
<p>Destroys the building.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">building:</span>health<span class="ignore-header api-args">()</span> {#battle-building-health}

<div class="api-body">
<p>Health of the most damaged piece of the building, where 1 is undamaged.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">building:</span>hide<span class="ignore-header api-args">()</span> {#battle-building-hide}

<div class="api-body">
<p>Hides the building.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">building:</span>is_garrisoned<span class="ignore-header api-args">()</span> {#battle-building-is-garrisoned}

<div class="api-body">
<p>Meant to return whether the building is garrisoned.</p>
<div class="api-note"><p class="title">Note</p><ul><li>Does not work: the engine has no code behind it and the result is meaningless.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">building:</span>name<span class="ignore-header api-args">()</span> {#battle-building-name}

<div class="api-body">
<p>The model key of the building.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">building:</span>position<span class="ignore-header api-args">()</span> {#battle-building-position}

<div class="api-body">
<p>The position of the building.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#battle-vector"><em>battle_vector</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">building:</span>show<span class="ignore-header api-args">()</span> {#battle-building-show}

<div class="api-body">
<p>Shows the building again after hide().</p>
</div>

</div>

## battle.buildings {#battle-buildings}

<p class="api-meta"><code>battle.buildings</code> · 4 methods · <a href="#top">back to index</a></p>

The buildings on the battlefield. Get it with empire_battle:buildings().

<div class="api-method">

### <span class="ignore-header api-recv">buildings:</span>count<span class="ignore-header api-args">()</span> {#battle-buildings-count}

<div class="api-body">
<p>Number of buildings that have a script id.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">buildings:</span>garrisonable_count<span class="ignore-header api-args">()</span> {#battle-buildings-garrisonable-count}

<div class="api-body">
<p>Number of buildings that units can occupy.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">buildings:</span>garrisonable_item<span class="ignore-header api-args">(index)</span> {#battle-buildings-garrisonable-item}

<div class="api-body">
<p>A building that units can occupy, by its 1-based index.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>index</strong> (<em>integer</em>) – From 1 to garrisonable_count().</td></tr><tr><th>Return type</th><td><a href="#battle-building"><em>battle.building</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Any other index raises a Lua error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">buildings:</span>item<span class="ignore-header api-args">(index)</span> {#battle-buildings-item}

<div class="api-body">
<p>A building by its 1-based script id.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>index</strong> (<em>integer</em>) – From 1 to count().</td></tr><tr><th>Return type</th><td><a href="#battle-building"><em>battle.building</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Any other index raises a Lua error.</li></ul></div>
</div>

</div>

## battle.camera {#battle-camera}

<p class="api-meta"><code>battle.camera</code> · 13 methods · <a href="#top">back to index</a></p>

The battle camera. Get it with empire_battle:camera(). Angles are in degrees.

<div class="api-method">

### <span class="ignore-header api-recv">camera:</span>change_depth_of_field<span class="ignore-header api-args">(duration[, focus_distance, focal_length, blur_size])</span> {#battle-camera-change-depth-of-field}

<div class="api-body">
<p>Changes the depth of field blur. With only a duration it goes back to normal.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>duration</strong> (<em>number</em>) – Length of the transition in seconds.<br><strong>focus_distance</strong> (<em>number</em>, optional)<br><strong>focal_length</strong> (<em>number</em>, optional)<br><strong>blur_size</strong> (<em>number</em>, optional)</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Takes either one argument or all four; anything else raises a Lua error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">camera:</span>change_height_range<span class="ignore-header api-args">(min_height, max_height)</span> {#battle-camera-change-height-range}

<div class="api-body">
<p>Limits how low and how high the camera can go.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>min_height</strong> (<em>number</em>) – Lowest height. A negative number: the default.<br><strong>max_height</strong> (<em>number</em>) – Highest height. A negative number: the default.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">camera:</span>disable_anchor_to_army<span class="ignore-header api-args">()</span> {#battle-camera-disable-anchor-to-army}

<div class="api-body">
<p>Lets the camera move freely, away from the army.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">camera:</span>disable_functionality<span class="ignore-header api-args">(name)</span> {#battle-camera-disable-functionality}

<div class="api-body">
<p>Turns off one way of moving the camera.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>name</strong> (<em>string</em>) – <code>camera_all_functions</code>, or a source (<code>keys</code>, <code>mouse</code>, <code>edge</code>, <code>ui</code>) followed by <code>_height_up_down</code>, <code>_pan_left_right</code>, <code>_pitch_up_down</code>, <code>_forward_backwards</code>, <code>_strafe_left_right</code>, <code>_follow_camera</code>, <code>_zoom_camera</code>, <code>_context_camera</code> or <code>_all_functions</code>, e.g. <code>mouse_zoom_camera</code>.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>An unknown name raises a Lua error, and so do capital letters.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">camera:</span>disable_shake<span class="ignore-header api-args">()</span> {#battle-camera-disable-shake}

<div class="api-body">
<p>Turns off camera shake.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">camera:</span>enable_anchor_to_army<span class="ignore-header api-args">()</span> {#battle-camera-enable-anchor-to-army}

<div class="api-body">
<p>Keeps the camera near the army.</p>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing in battles where the anchor is permanently off.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">camera:</span>enable_functionality<span class="ignore-header api-args">(name)</span> {#battle-camera-enable-functionality}

<div class="api-body">
<p>Turns one way of moving the camera back on.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>name</strong> (<em>string</em>) – Same names as for disable_functionality().</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>An unknown name raises a Lua error, and so do capital letters.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">camera:</span>enable_shake<span class="ignore-header api-args">()</span> {#battle-camera-enable-shake}

<div class="api-body">
<p>Turns on camera shake.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">camera:</span>fade<span class="ignore-header api-args">(to_black, duration)</span> {#battle-camera-fade}

<div class="api-body">
<p>Fades the screen to black or back.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>to_black</strong> (<em>boolean</em>)<br><strong>duration</strong> (<em>number</em>) – Length of the transition in seconds.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">camera:</span>look_at<span class="ignore-header api-args">(target, duration[, angle, linear, fov])</span> {#battle-camera-look-at}

<div class="api-body">
<p>Moves the camera so that it looks at a position.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>target</strong> (<a href="#battle-vector"><em>battle_vector</em></a>)<br><strong>duration</strong> (<em>number</em>) – Length of the transition in seconds. 0 moves the camera at once.<br><strong>angle</strong> (<em>number</em>, optional) – Direction to look from. Pass <code>false</code> to let the game choose.<br><strong>linear</strong> (<em>boolean</em>, optional) – Linear movement. Default <code>false</code>.<br><strong>fov</strong> (<em>number</em>, optional) – Field of view.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">camera:</span>move_to<span class="ignore-header api-args">(position, target, duration[, linear, fov, near, far])</span> {#battle-camera-move-to}

<div class="api-body">
<p>Moves the camera to a position, looking at a target.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>position</strong> (<a href="#battle-vector"><em>battle_vector</em></a>) – Where the camera goes.<br><strong>target</strong> (<a href="#battle-vector"><em>battle_vector</em></a>) – What it looks at.<br><strong>duration</strong> (<em>number</em>) – Length of the transition in seconds. 0 moves the camera at once.<br><strong>linear</strong> (<em>boolean</em>, optional) – Linear movement. Default <code>false</code>.<br><strong>fov</strong> (<em>number</em>, optional) – Field of view.<br><strong>near</strong> (<em>number</em>, optional) – Near clip distance.<br><strong>far</strong> (<em>number</em>, optional) – Far clip distance.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">camera:</span>position<span class="ignore-header api-args">()</span> {#battle-camera-position}

<div class="api-body">
<p>Where the camera is.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#battle-vector"><em>battle_vector</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">camera:</span>target<span class="ignore-header api-args">()</span> {#battle-camera-target}

<div class="api-body">
<p>The point the camera looks at.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#battle-vector"><em>battle_vector</em></a></td></tr></tbody></table>
</div>

</div>

## battle.commandevent {#battle-commandevent}

<p class="api-meta"><code>battle.commandevent</code> · 7 methods · <a href="#top">back to index</a></p>

What happened, passed to the functions registered with register_command_handler() and register_battle_phase_handler(). Which values are filled in depends on the event; for a battle phase only get_name() is.

<div class="api-method">

### <span class="ignore-header api-recv">commandevent:</span>get_bool1<span class="ignore-header api-args">()</span> {#battle-commandevent-get-bool1}

<div class="api-body">
<p>The true/false value of the event.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>false if the event has none.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">commandevent:</span>get_building<span class="ignore-header api-args">()</span> {#battle-commandevent-get-building}

<div class="api-body">
<p>The building of the event.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>nil if the event has none.</td></tr><tr><th>Return type</th><td><a href="#battle-building"><em>battle.building</em></a> | <em>nil</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">commandevent:</span>get_name<span class="ignore-header api-args">()</span> {#battle-commandevent-get-name}

<div class="api-body">
<p>The name of the event.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">commandevent:</span>get_position<span class="ignore-header api-args">()</span> {#battle-commandevent-get-position}

<div class="api-body">
<p>The position of the event.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>(0, 0, 0) if the event has none.</td></tr><tr><th>Return type</th><td><a href="#battle-vector"><em>battle_vector</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">commandevent:</span>get_ship<span class="ignore-header api-args">()</span> {#battle-commandevent-get-ship}

<div class="api-body">
<p>The ship of the event.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>nil if the event has none.</td></tr><tr><th>Return type</th><td><a href="#battle-ship"><em>battle.ship</em></a> | <em>nil</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">commandevent:</span>get_string1<span class="ignore-header api-args">()</span> {#battle-commandevent-get-string1}

<div class="api-body">
<p>The text value of the event.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Empty if the event has none.</td></tr><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">commandevent:</span>get_unit<span class="ignore-header api-args">()</span> {#battle-commandevent-get-unit}

<div class="api-body">
<p>The unit of the event.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>nil if the event has none.</td></tr><tr><th>Return type</th><td><a href="#battle-unit"><em>battle.unit</em></a> | <em>nil</em></td></tr></tbody></table>
</div>

</div>

## battle.debug_drawing {#battle-debug-drawing}

<p class="api-meta"><code>battle.debug_drawing</code> · 6 methods · <a href="#top">back to index</a></p>

Draws lines, circles and pegs on the ground for testing. Get it with empire_battle:debug_drawing(). Heights are ignored: everything follows the terrain.

<div class="api-method">

### <span class="ignore-header api-recv">debug_drawing:</span>draw_circle_on_terrain<span class="ignore-header api-args">(centre, radius, time, colour)</span> {#battle-debug-drawing-draw-circle-on-terrain}

<div class="api-body">
<p>Draws a circle.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>centre</strong> (<a href="#battle-vector"><em>battle_vector</em></a>)<br><strong>radius</strong> (<em>number</em>)<br><strong>time</strong> (<em>number</em>) – How long it stays visible.<br><strong>colour</strong> (<em>battle_colour</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">debug_drawing:</span>draw_line_on_terrain<span class="ignore-header api-args">(from, to, time, colour)</span> {#battle-debug-drawing-draw-line-on-terrain}

<div class="api-body">
<p>Draws a line.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>from</strong> (<a href="#battle-vector"><em>battle_vector</em></a>)<br><strong>to</strong> (<a href="#battle-vector"><em>battle_vector</em></a>)<br><strong>time</strong> (<em>number</em>) – How long it stays visible.<br><strong>colour</strong> (<em>battle_colour</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">debug_drawing:</span>draw_peg_on_terrain<span class="ignore-header api-args">(position, time, colour)</span> {#battle-debug-drawing-draw-peg-on-terrain}

<div class="api-body">
<p>Draws a peg.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>position</strong> (<a href="#battle-vector"><em>battle_vector</em></a>)<br><strong>time</strong> (<em>number</em>) – How long it stays visible.<br><strong>colour</strong> (<em>battle_colour</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">debug_drawing:</span>draw_white_circle_on_terrain<span class="ignore-header api-args">(centre, radius, time)</span> {#battle-debug-drawing-draw-white-circle-on-terrain}

<div class="api-body">
<p>Draws a white circle.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>centre</strong> (<a href="#battle-vector"><em>battle_vector</em></a>)<br><strong>radius</strong> (<em>number</em>)<br><strong>time</strong> (<em>number</em>) – How long it stays visible.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">debug_drawing:</span>draw_white_line_on_terrain<span class="ignore-header api-args">(from, to, time)</span> {#battle-debug-drawing-draw-white-line-on-terrain}

<div class="api-body">
<p>Draws a white line.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>from</strong> (<a href="#battle-vector"><em>battle_vector</em></a>)<br><strong>to</strong> (<a href="#battle-vector"><em>battle_vector</em></a>)<br><strong>time</strong> (<em>number</em>) – How long it stays visible.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">debug_drawing:</span>draw_white_peg_on_terrain<span class="ignore-header api-args">(position, time)</span> {#battle-debug-drawing-draw-white-peg-on-terrain}

<div class="api-body">
<p>Draws a white peg.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>position</strong> (<a href="#battle-vector"><em>battle_vector</em></a>)<br><strong>time</strong> (<em>number</em>) – How long it stays visible.</td></tr></tbody></table>
</div>

</div>

## battle.ship {#battle-ship}

<p class="api-meta"><code>battle.ship</code> · 11 methods · <a href="#top">back to index</a></p>

A ship and its crew.

<div class="api-method">

### <span class="ignore-header api-recv">ship:</span>bearing<span class="ignore-header api-args">()</span> {#battle-ship-bearing}

<div class="api-body">
<p>The direction the ship faces, in degrees from 0 to 360.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">ship:</span>deploy_reinforcement<span class="ignore-header api-args">(deploy)</span> {#battle-ship-deploy-reinforcement}

<div class="api-body">
<p>Sets whether a reinforcement ship deploys by itself or waits for manual deployment.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>deploy</strong> (<em>boolean</em>) – <code>true</code> deploys by itself, <code>false</code> waits.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">ship:</span>hull_damage<span class="ignore-header api-args">()</span> {#battle-ship-hull-damage}

<div class="api-body">
<p>Damage to the hull: the average over its 8 parts.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">ship:</span>is_routing<span class="ignore-header api-args">()</span> {#battle-ship-is-routing}

<div class="api-body">
<p>Whether the ship is routing.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">ship:</span>is_surrendered<span class="ignore-header api-args">()</span> {#battle-ship-is-surrendered}

<div class="api-body">
<p>Whether the ship has surrendered.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">ship:</span>name<span class="ignore-header api-args">()</span> {#battle-ship-name}

<div class="api-body">
<p>The script name of the ship. A ship without one returns its 1-based index in the army as text.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">ship:</span>number_of_men_alive<span class="ignore-header api-args">()</span> {#battle-ship-number-of-men-alive}

<div class="api-body">
<p>Number of men alive on the ship: marines, seamen, gunners and officers.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">ship:</span>position<span class="ignore-header api-args">()</span> {#battle-ship-position}

<div class="api-body">
<p>The position of the ship.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#battle-vector"><em>battle_vector</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">ship:</span>sail_damage<span class="ignore-header api-args">()</span> {#battle-ship-sail-damage}

<div class="api-body">
<p>Damage to the sails.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">ship:</span>ship_in_range<span class="ignore-header api-args">(ship)</span> {#battle-ship-ship-in-range}

<div class="api-body">
<p>Whether this ship can shoot at another ship.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>ship</strong> (<a href="#battle-ship"><em>battle.ship</em></a>)</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">ship:</span>type<span class="ignore-header api-args">()</span> {#battle-ship-type}

<div class="api-body">
<p>The unit key.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

## battle.ships {#battle-ships}

<p class="api-meta"><code>battle.ships</code> · 2 methods · <a href="#top">back to index</a></p>

The ships of an army.

<div class="api-method">

### <span class="ignore-header api-recv">ships:</span>count<span class="ignore-header api-args">()</span> {#battle-ships-count}

<div class="api-body">
<p>Number of ships.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">ships:</span>item<span class="ignore-header api-args">(name_or_index)</span> {#battle-ships-item}

<div class="api-body">
<p>A ship by its script name or 1-based index.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>name_or_index</strong> (<em>string</em> | <em>integer</em>) – The script name, or a 1-based index.</td></tr><tr><th>Return type</th><td><a href="#battle-ship"><em>battle.ship</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>An unknown name or index raises a Lua error.</li></ul></div>
</div>

</div>

## battle.subtitles {#battle-subtitles}

<p class="api-meta"><code>battle.subtitles</code> · 10 methods · <a href="#top">back to index</a></p>

Subtitles shown during the battle. Get it with empire_battle:subtitles(), call begin(), then set_text(), and end_subtitles() when done.

<div class="api-method">

### <span class="ignore-header api-recv">subtitles:</span>begin<span class="ignore-header api-args">(alignment)</span> {#battle-subtitles-begin}

<div class="api-body">
<p>Starts showing subtitles.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>alignment</strong> (<em>string</em>) – <code>top_left</code>, <code>top_right</code>, <code>top_centre</code>, <code>mid_left</code>, <code>mid_right</code>, <code>mid_centre</code>, <code>bottom_left</code>, <code>bottom_right</code> or <code>bottom_centre</code>.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>An unknown name means <code>bottom_centre</code>.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">subtitles:</span>change_if_borders_drawn<span class="ignore-header api-args">(show)</span> {#battle-subtitles-change-if-borders-drawn}

<div class="api-body">
<p>Shows or hides the borders around the subtitles.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>show</strong> (<em>boolean</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">subtitles:</span>change_if_top_border_drawn<span class="ignore-header api-args">(show)</span> {#battle-subtitles-change-if-top-border-drawn}

<div class="api-body">
<p>Shows or hides the top border.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>show</strong> (<em>boolean</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">subtitles:</span>clear<span class="ignore-header api-args">()</span> {#battle-subtitles-clear}

<div class="api-body">
<p>Clears the subtitles.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">subtitles:</span>end_subtitles<span class="ignore-header api-args">()</span> {#battle-subtitles-end-subtitles}

<div class="api-body">
<p>Stops showing subtitles.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">subtitles:</span>push_back_subtitle<span class="ignore-header api-args">(start_frame, end_frame, subtitle_key)</span> {#battle-subtitles-push-back-subtitle}

<div class="api-body">
<p>Adds a subtitle that is shown between two frames.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>start_frame</strong> (<em>integer</em>)<br><strong>end_frame</strong> (<em>integer</em>)<br><strong>subtitle_key</strong> (<em>string</em>) – Key from the <code>scripted_subtitles</code> table.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>An unknown key adds an empty subtitle.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">subtitles:</span>push_back_subtitle_entry<span class="ignore-header api-args">()</span> {#battle-subtitles-push-back-subtitle-entry}

<div class="api-body">
<p>Meant to add a subtitle.</p>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing: it only checks that it got three arguments. Use push_back_subtitle().</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">subtitles:</span>read_subtitles_file<span class="ignore-header api-args">(path)</span> {#battle-subtitles-read-subtitles-file}

<div class="api-body">
<p>Loads subtitles from a file.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>path</strong> (<em>string</em>)</td></tr><tr><th>Returns</th><td>Whether the file was read.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">subtitles:</span>set_alignment<span class="ignore-header api-args">(alignment)</span> {#battle-subtitles-set-alignment}

<div class="api-body">
<p>Moves the subtitles to another part of the screen.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>alignment</strong> (<em>string</em>) – <code>top_left</code>, <code>top_right</code>, <code>top_centre</code>, <code>mid_left</code>, <code>mid_right</code>, <code>mid_centre</code>, <code>bottom_left</code>, <code>bottom_right</code> or <code>bottom_centre</code>.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>An unknown name sets an invalid alignment without an error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">subtitles:</span>set_text<span class="ignore-header api-args">(subtitle_key)</span> {#battle-subtitles-set-text}

<div class="api-body">
<p>Shows a text right away.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>subtitle_key</strong> (<em>string</em>) – Key from the <code>scripted_subtitles</code> table.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>An unknown key shows an empty text.</li></ul></div>
</div>

</div>

## battle.unit {#battle-unit}

<p class="api-meta"><code>battle.unit</code> · 44 methods · <a href="#top">back to index</a></p>

A land unit. Read its state here; give orders through battle.unit_controller.

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>ammo_left<span class="ignore-header api-args">()</span> {#battle-unit-ammo-left}

<div class="api-body">
<p>Ammunition the unit has left, rounded.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>bearing<span class="ignore-header api-args">()</span> {#battle-unit-bearing}

<div class="api-body">
<p>The direction the unit faces, in degrees from 0 to 360.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>can_perform_special_ability<span class="ignore-header api-args">(ability_key)</span> {#battle-unit-can-perform-special-ability}

<div class="api-body">
<p>Whether the unit has a special ability. It does not check that the ability is ready to use.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>ability_key</strong> (<em>string</em>) – Key from the <code>unit_special_abilities</code> table.</td></tr><tr><th>Returns</th><td>false also for an unknown key.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>current_special_ability<span class="ignore-header api-args">()</span> {#battle-unit-current-special-ability}

<div class="api-body">
<p>Meant to return the active special ability.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does not work: it always returns the name for "no ability", whatever the unit is doing.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>deploy_reinforcement<span class="ignore-header api-args">(deploy)</span> {#battle-unit-deploy-reinforcement}

<div class="api-body">
<p>Sets whether a reinforcement unit deploys by itself or waits for manual deployment.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>deploy</strong> (<em>boolean</em>) – <code>true</code> deploys by itself, <code>false</code> waits.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>has_ships<span class="ignore-header api-args">()</span> {#battle-unit-has-ships}

<div class="api-body">
<p>Whether the unit is on ships.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>initial_number_of_men<span class="ignore-header api-args">()</span> {#battle-unit-initial-number-of-men}

<div class="api-body">
<p>Number of men at the start of the battle.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>is_artillery<span class="ignore-header api-args">()</span> {#battle-unit-is-artillery}

<div class="api-body">
<p>Whether the unit is artillery.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>is_behaviour_active<span class="ignore-header api-args">(behaviour)</span> {#battle-unit-is-behaviour-active}

<div class="api-body">
<p>Whether a behaviour of the unit is switched on.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>behaviour</strong> (<em>string</em>) – One of: <code>defend</code>, <code>drop_siege_equipment</code>, <code>abandon_artillery_engines</code>, <code>change_formation_spacing</code>, <code>dismount</code>, <code>fire_at_will</code>, <code>skirmish</code>, <code>release_animals</code>, <code>unlimber</code>, <code>board_ship</code> or <code>formed_attack</code>.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>is_cavalry<span class="ignore-header api-args">()</span> {#battle-unit-is-cavalry}

<div class="api-body">
<p>Whether the unit is cavalry.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>is_currently_garrisoned<span class="ignore-header api-args">()</span> {#battle-unit-is-currently-garrisoned}

<div class="api-body">
<p>Whether the unit is inside a building.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>is_dismounted_ships<span class="ignore-header api-args">()</span> {#battle-unit-is-dismounted-ships}

<div class="api-body">
<p>Whether the unit came ashore from ships.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>is_hidden<span class="ignore-header api-args">()</span> {#battle-unit-is-hidden}

<div class="api-body">
<p>Whether the unit is hidden.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>is_idle<span class="ignore-header api-args">()</span> {#battle-unit-is-idle}

<div class="api-body">
<p>Whether the unit is idle.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>is_infantry<span class="ignore-header api-args">()</span> {#battle-unit-is-infantry}

<div class="api-body">
<p>Whether the unit is infantry.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>is_leaving_battle<span class="ignore-header api-args">()</span> {#battle-unit-is-leaving-battle}

<div class="api-body">
<p>Whether the unit is leaving the battle.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>is_limbered_artillery<span class="ignore-header api-args">()</span> {#battle-unit-is-limbered-artillery}

<div class="api-body">
<p>Whether the unit is artillery that is limbered (packed for moving).</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>is_moving<span class="ignore-header api-args">()</span> {#battle-unit-is-moving}

<div class="api-body">
<p>Whether the unit is moving.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>is_moving_fast<span class="ignore-header api-args">()</span> {#battle-unit-is-moving-fast}

<div class="api-body">
<p>Whether the unit is running. Also true while it is routing.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>is_routing<span class="ignore-header api-args">()</span> {#battle-unit-is-routing}

<div class="api-body">
<p>Whether the unit is routing.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>is_shattered<span class="ignore-header api-args">()</span> {#battle-unit-is-shattered}

<div class="api-body">
<p>Whether the unit is shattered.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>is_under_missile_attack<span class="ignore-header api-args">()</span> {#battle-unit-is-under-missile-attack}

<div class="api-body">
<p>Whether the unit is being shot at.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>is_valid_target<span class="ignore-header api-args">()</span> {#battle-unit-is-valid-target}

<div class="api-body">
<p>Whether the unit can be targeted.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>is_visible_to_alliance<span class="ignore-header api-args">(alliance)</span> {#battle-unit-is-visible-to-alliance}

<div class="api-body">
<p>Whether an alliance can see the unit.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>alliance</strong> (<a href="#battle-alliance"><em>battle.alliance</em></a>)</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>kill_number_of_men<span class="ignore-header api-args">(count[, hide_bodies])</span> {#battle-unit-kill-number-of-men}

<div class="api-body">
<p>Kills a number of men in the unit.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>count</strong> (<em>integer</em>)<br><strong>hide_bodies</strong> (<em>boolean</em>, optional) – <code>true</code> leaves no bodies. Default <code>false</code>.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The error message of this method calls the second argument "visible", but <code>true</code> hides the bodies.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>missile_range<span class="ignore-header api-args">()</span> {#battle-unit-missile-range}

<div class="api-body">
<p>Missile range of the unit.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>name<span class="ignore-header api-args">()</span> {#battle-unit-name}

<div class="api-body">
<p>The script name of the unit. A unit without one returns its 1-based index in the army as text.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>number_of_enemies_killed<span class="ignore-header api-args">()</span> {#battle-unit-number-of-enemies-killed}

<div class="api-body">
<p>Number of enemies the unit has killed.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>number_of_men_alive<span class="ignore-header api-args">()</span> {#battle-unit-number-of-men-alive}

<div class="api-body">
<p>Number of men still alive.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>ordered_position<span class="ignore-header api-args">()</span> {#battle-unit-ordered-position}

<div class="api-body">
<p>Where the unit was ordered to stand.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#battle-vector"><em>battle_vector</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>ordered_width<span class="ignore-header api-args">()</span> {#battle-unit-ordered-width}

<div class="api-body">
<p>The formation width the unit was ordered to take.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>play_anim_for_captain<span class="ignore-header api-args">(animation, loop)</span> {#battle-unit-play-anim-for-captain}

<div class="api-body">
<p>Plays an animation on the leader of the unit.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>animation</strong> (<em>string</em>) – Name of a battle animation.<br><strong>loop</strong> (<em>boolean</em>)</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing for an unknown animation or a unit without a leader.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>position<span class="ignore-header api-args">()</span> {#battle-unit-position}

<div class="api-body">
<p>The centre of the unit.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#battle-vector"><em>battle_vector</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>position_of_officer<span class="ignore-header api-args">()</span> {#battle-unit-position-of-officer}

<div class="api-body">
<p>The position of the general or first officer in the unit.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>nil if the unit has neither.</td></tr><tr><th>Return type</th><td><a href="#battle-vector"><em>battle_vector</em></a> | <em>nil</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>set_current_ammo_unary<span class="ignore-header api-args">(share)</span> {#battle-unit-set-current-ammo-unary}

<div class="api-body">
<p>Sets the ammunition as a share of the starting ammunition.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>share</strong> (<em>number</em>) – 0 is empty, 1 is the starting amount.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>starting_ammo<span class="ignore-header api-args">()</span> {#battle-unit-starting-ammo}

<div class="api-body">
<p>Ammunition at the start of the battle.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>trigger_sound_charge<span class="ignore-header api-args">()</span> {#battle-unit-trigger-sound-charge}

<div class="api-body">
<p>Plays the charge sound of the unit.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>trigger_sound_taunt<span class="ignore-header api-args">()</span> {#battle-unit-trigger-sound-taunt}

<div class="api-body">
<p>Plays the taunt sound of the unit.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>trigger_sound_warcry<span class="ignore-header api-args">()</span> {#battle-unit-trigger-sound-warcry}

<div class="api-body">
<p>Plays the war cry of the unit.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>type<span class="ignore-header api-args">()</span> {#battle-unit-type}

<div class="api-body">
<p>The unit key.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>unary_of_men_alive<span class="ignore-header api-args">()</span> {#battle-unit-unary-of-men-alive}

<div class="api-body">
<p>Share of the men still alive, from 0 to 1.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>unit_class<span class="ignore-header api-args">()</span> {#battle-unit-unit-class}

<div class="api-body">
<p>The class of the unit.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td><code>inf_mel</code>, <code>inf_spr</code>, <code>inf_pik</code>, <code>inf_mis</code>, <code>com</code>, <code>cav_shk</code>, <code>cav_mel</code>, <code>cav_mis</code>, <code>chariot</code>, <code>elph</code>, <code>spcl</code>, <code>art_fld</code>, <code>art_fix</code>, <code>art_siege</code>, <code>shp_mel</code>, <code>shp_mis</code>, <code>shp_art</code>, <code>shp_trn</code>, <code>shp_stk</code>, <code>shp_fir</code> or <code>invalid</code>.</td></tr><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>unit_distance<span class="ignore-header api-args">(unit)</span> {#battle-unit-unit-distance}

<div class="api-body">
<p>Distance to another unit, measured between the edges of the two formations.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>unit</strong> (<a href="#battle-unit"><em>battle.unit</em></a>)</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>unit_in_range<span class="ignore-header api-args">(unit)</span> {#battle-unit-unit-in-range}

<div class="api-body">
<p>Whether another unit is in range of this one.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>unit</strong> (<a href="#battle-unit"><em>battle.unit</em></a>)</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

## battle.unit_controller {#battle-unit-controller}

<p class="api-meta"><code>battle.unit_controller</code> · 66 methods · <a href="#top">back to index</a></p>

Gives orders to a set of units of one army. Create it with create_unit_controller() on the army and add units. Most orders take the units away from the player or AI until release_control(), and raise a Lua error if the controller is empty. The `_q` methods queue the order after the current ones.

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>add_all_units<span class="ignore-header api-args">()</span> {#battle-unit-controller-add-all-units}

<div class="api-body">
<p>Adds every unit of the army, as one group.</p>
<div class="api-note"><p class="title">Note</p><ul><li>Raises a Lua error if the controller already has units.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>add_group<span class="ignore-header api-args">(...)</span> {#battle-unit-controller-add-group}

<div class="api-body">
<p>Adds units as one group.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>...</strong> (<a href="#battle-unit"><em>battle.unit</em></a>) – Two or more units.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Raises a Lua error for a unit of another army, one that is already in this controller, or one that is in another group.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>add_units<span class="ignore-header api-args">(...)</span> {#battle-unit-controller-add-units}

<div class="api-body">
<p>Adds units one by one, without grouping them.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>...</strong> (<a href="#battle-unit"><em>battle.unit</em></a>) – One or more units.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Raises a Lua error for a unit of another army, one that is already in this controller, or one that is in another group.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>attack_building<span class="ignore-header api-args">(building[, piece, run])</span> {#battle-unit-controller-attack-building}

<div class="api-body">
<p>Orders the units to attack a building.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>building</strong> (<a href="#battle-building"><em>battle.building</em></a>)<br><strong>piece</strong> (<em>integer</em>, optional) – Which piece of the building, from 1. Default 1.<br><strong>run</strong> (<em>boolean</em>, optional) – Default <code>false</code>.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A piece number out of range raises a Lua error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>attack_building_q<span class="ignore-header api-args">(building[, piece, run])</span> {#battle-unit-controller-attack-building-q}

<div class="api-body">
<p>Same as attack_building(), but after the orders the units already have.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>building</strong> (<a href="#battle-building"><em>battle.building</em></a>)<br><strong>piece</strong> (<em>integer</em>, optional) – Which piece of the building, from 1. Default 1.<br><strong>run</strong> (<em>boolean</em>, optional) – Default <code>false</code>.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>attack_line<span class="ignore-header api-args">(start, finish[, run])</span> {#battle-unit-controller-attack-line}

<div class="api-body">
<p>Orders the units to attack along a line.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>start</strong> (<a href="#battle-vector"><em>battle_vector</em></a> | <a href="#battle-location"><em>battle_location</em></a>)<br><strong>finish</strong> (<a href="#battle-vector"><em>battle_vector</em></a> | <a href="#battle-location"><em>battle_location</em></a>)<br><strong>run</strong> (<em>boolean</em>, optional) – Default <code>false</code>.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>attack_line_q<span class="ignore-header api-args">(start, finish[, run])</span> {#battle-unit-controller-attack-line-q}

<div class="api-body">
<p>Same as attack_line(), but after the orders the units already have.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>start</strong> (<a href="#battle-vector"><em>battle_vector</em></a> | <a href="#battle-location"><em>battle_location</em></a>)<br><strong>finish</strong> (<a href="#battle-vector"><em>battle_vector</em></a> | <a href="#battle-location"><em>battle_location</em></a>)<br><strong>run</strong> (<em>boolean</em>, optional) – Default <code>false</code>.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>attack_location<span class="ignore-header api-args">(position[, run])</span> {#battle-unit-controller-attack-location}

<div class="api-body">
<p>Orders the units to attack a place.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>position</strong> (<a href="#battle-vector"><em>battle_vector</em></a> | <a href="#battle-location"><em>battle_location</em></a>)<br><strong>run</strong> (<em>boolean</em>, optional) – Default <code>false</code>.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>attack_location_q<span class="ignore-header api-args">(position[, run])</span> {#battle-unit-controller-attack-location-q}

<div class="api-body">
<p>Same as attack_location(), but after the orders the units already have.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>position</strong> (<a href="#battle-vector"><em>battle_vector</em></a> | <a href="#battle-location"><em>battle_location</em></a>)<br><strong>run</strong> (<em>boolean</em>, optional) – Default <code>false</code>.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>attack_unit<span class="ignore-header api-args">(unit[, unused, run])</span> {#battle-unit-controller-attack-unit}

<div class="api-body">
<p>Orders the units to attack an enemy unit.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>unit</strong> (<a href="#battle-unit"><em>battle.unit</em></a>)<br><strong>unused</strong> (<em>boolean</em>, optional) – Ignored.<br><strong>run</strong> (<em>boolean</em>, optional) – Default <code>false</code>.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Whether to run is the third argument; the second one is ignored.</li><li>A unit of the same alliance raises a Lua error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>attack_unit_q<span class="ignore-header api-args">(unit[, unused, run])</span> {#battle-unit-controller-attack-unit-q}

<div class="api-body">
<p>Same as attack_unit(), but after the orders the units already have.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>unit</strong> (<a href="#battle-unit"><em>battle.unit</em></a>)<br><strong>unused</strong> (<em>boolean</em>, optional) – Ignored.<br><strong>run</strong> (<em>boolean</em>, optional) – Default <code>false</code>.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>change_behaviour_active<span class="ignore-header api-args">(behaviour, active)</span> {#battle-unit-controller-change-behaviour-active}

<div class="api-body">
<p>Switches a behaviour of the units on or off.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>behaviour</strong> (<em>string</em>) – One of: <code>defend</code>, <code>drop_siege_equipment</code>, <code>abandon_artillery_engines</code>, <code>change_formation_spacing</code>, <code>dismount</code>, <code>fire_at_will</code>, <code>skirmish</code>, <code>release_animals</code>, <code>unlimber</code>, <code>board_ship</code> or <code>formed_attack</code>.<br><strong>active</strong> (<em>boolean</em>)</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>An unknown name gives no error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>change_current_walk_speed<span class="ignore-header api-args">(speed)</span> {#battle-unit-controller-change-current-walk-speed}

<div class="api-body">
<p>Sets the walking speed of the units.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>speed</strong> (<em>number</em>) – The speed itself, not a multiplier.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>change_enabled<span class="ignore-header api-args">(enabled)</span> {#battle-unit-controller-change-enabled}

<div class="api-body">
<p>Enables or disables the units.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>enabled</strong> (<em>boolean</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>change_fatigue_amount<span class="ignore-header api-args">(multiplier)</span> {#battle-unit-controller-change-fatigue-amount}

<div class="api-body">
<p>Multiplies the current fatigue of the units.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>multiplier</strong> (<em>number</em>) – 0 removes all fatigue, 1 changes nothing.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Fresh units stay fresh: multiplying zero fatigue gives zero.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>change_group_formation<span class="ignore-header api-args">(formation)</span> {#battle-unit-controller-change-group-formation}

<div class="api-body">
<p>Changes the formation of the group.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>formation</strong> (<em>string</em>) – Name of a group formation.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>An unknown name raises a Lua error that lists the valid names.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>change_group_formation_q<span class="ignore-header api-args">(formation)</span> {#battle-unit-controller-change-group-formation-q}

<div class="api-body">
<p>Same as change_group_formation(), but after the orders the units already have.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>formation</strong> (<em>string</em>) – Name of a group formation.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>change_move_speed<span class="ignore-header api-args">(run)</span> {#battle-unit-controller-change-move-speed}

<div class="api-body">
<p>Makes moving units run or walk.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>run</strong> (<em>boolean</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>change_shot_type<span class="ignore-header api-args">(shot_type)</span> {#battle-unit-controller-change-shot-type}

<div class="api-body">
<p>Changes the type of ammunition the units use.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>shot_type</strong> (<em>string</em>) – For example <code>small_arm_default</code>, <code>small_arm_flaming</code>, <code>small_arm_heavy</code>, <code>artillery_default</code> or <code>artillery_flammable</code>.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Raises a Lua error if any unit cannot use this type now.</li><li>A misspelled name is treated as <code>artillery_default</code>.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>change_shot_type_q<span class="ignore-header api-args">(shot_type)</span> {#battle-unit-controller-change-shot-type-q}

<div class="api-body">
<p>Same as change_shot_type(), but after the orders the units already have.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>shot_type</strong> (<em>string</em>) – For example <code>small_arm_default</code>, <code>small_arm_flaming</code>, <code>small_arm_heavy</code>, <code>artillery_default</code> or <code>artillery_flammable</code>.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>clear_all<span class="ignore-header api-args">()</span> {#battle-unit-controller-clear-all}

<div class="api-body">
<p>Removes all units from the controller and breaks up its groups.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>climb_building<span class="ignore-header api-args">(building[, piece, run])</span> {#battle-unit-controller-climb-building}

<div class="api-body">
<p>Orders the units to climb a building, such as a wall.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>building</strong> (<a href="#battle-building"><em>battle.building</em></a>)<br><strong>piece</strong> (<em>integer</em>, optional) – Which piece of the building, from 1. Default 1.<br><strong>run</strong> (<em>boolean</em>, optional) – Default <code>false</code>.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A piece number out of range raises a Lua error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>climb_building_q<span class="ignore-header api-args">(building[, piece, run])</span> {#battle-unit-controller-climb-building-q}

<div class="api-body">
<p>Same as climb_building(), but after the orders the units already have.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>building</strong> (<a href="#battle-building"><em>battle.building</em></a>)<br><strong>piece</strong> (<em>integer</em>, optional) – Which piece of the building, from 1. Default 1.<br><strong>run</strong> (<em>boolean</em>, optional) – Default <code>false</code>.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>decrement_formation_width<span class="ignore-header api-args">()</span> {#battle-unit-controller-decrement-formation-width}

<div class="api-body">
<p>Makes the formation one step narrower.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>defend_building<span class="ignore-header api-args">(building[, run])</span> {#battle-unit-controller-defend-building}

<div class="api-body">
<p>Orders the units to defend a building.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>building</strong> (<a href="#battle-building"><em>battle.building</em></a>)<br><strong>run</strong> (<em>boolean</em>, optional) – Default <code>false</code>.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Raises a Lua error for fort walls and other buildings that cannot be defended.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>defend_building_q<span class="ignore-header api-args">(building[, run])</span> {#battle-unit-controller-defend-building-q}

<div class="api-body">
<p>Same as defend_building(), but after the orders the units already have.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>building</strong> (<a href="#battle-building"><em>battle.building</em></a>)<br><strong>run</strong> (<em>boolean</em>, optional) – Default <code>false</code>.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>fire_at_will<span class="ignore-header api-args">(enable)</span> {#battle-unit-controller-fire-at-will}

<div class="api-body">
<p>Switches fire at will on or off.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>enable</strong> (<em>boolean</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>goto_location<span class="ignore-header api-args">(position[, run])</span> {#battle-unit-controller-goto-location}

<div class="api-body">
<p>Orders the units to move to a place.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>position</strong> (<a href="#battle-vector"><em>battle_vector</em></a> | <a href="#battle-location"><em>battle_location</em></a>)<br><strong>run</strong> (<em>boolean</em>, optional) – Default <code>false</code>.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>goto_location_angle_width<span class="ignore-header api-args">(position, angle, width[, run])</span> {#battle-unit-controller-goto-location-angle-width}

<div class="api-body">
<p>Orders the units to move to a place, with a facing and formation width.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>position</strong> (<a href="#battle-vector"><em>battle_vector</em></a> | <a href="#battle-location"><em>battle_location</em></a>)<br><strong>angle</strong> (<em>number</em>) – Facing in degrees.<br><strong>width</strong> (<em>number</em>) – Must be above 0.<br><strong>run</strong> (<em>boolean</em>, optional) – Default <code>false</code>.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>goto_location_angle_width_q<span class="ignore-header api-args">(position, angle, width[, run])</span> {#battle-unit-controller-goto-location-angle-width-q}

<div class="api-body">
<p>Same as goto_location_angle_width(), but after the orders the units already have.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>position</strong> (<a href="#battle-vector"><em>battle_vector</em></a> | <a href="#battle-location"><em>battle_location</em></a>)<br><strong>angle</strong> (<em>number</em>) – Facing in degrees.<br><strong>width</strong> (<em>number</em>) – Must be above 0.<br><strong>run</strong> (<em>boolean</em>, optional) – Default <code>false</code>.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>goto_location_q<span class="ignore-header api-args">(position[, run])</span> {#battle-unit-controller-goto-location-q}

<div class="api-body">
<p>Same as goto_location(), but after the orders the units already have.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>position</strong> (<a href="#battle-vector"><em>battle_vector</em></a> | <a href="#battle-location"><em>battle_location</em></a>)<br><strong>run</strong> (<em>boolean</em>, optional) – Default <code>false</code>.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>halt<span class="ignore-header api-args">()</span> {#battle-unit-controller-halt}

<div class="api-body">
<p>Stops the units.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>hide_unit_card<span class="ignore-header api-args">()</span> {#battle-unit-controller-hide-unit-card}

<div class="api-body">
<p>Removes the unit cards from the interface.</p>
<div class="api-note"><p class="title">Note</p><ul><li>The units stay on the radar.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>highlight<span class="ignore-header api-args">([enable])</span> {#battle-unit-controller-highlight}

<div class="api-body">
<p>Highlights the units in the interface.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>enable</strong> (<em>boolean</em>, optional) – <code>false</code> removes the highlight. Default <code>true</code>.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>increment_formation_width<span class="ignore-header api-args">()</span> {#battle-unit-controller-increment-formation-width}

<div class="api-body">
<p>Makes the formation one step wider.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>interact_with_deployable<span class="ignore-header api-args">(position[, run, force_melee])</span> {#battle-unit-controller-interact-with-deployable}

<div class="api-body">
<p>Orders the units to use or attack the deployable object nearest to a position.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>position</strong> (<a href="#battle-vector"><em>battle_vector</em></a>)<br><strong>run</strong> (<em>boolean</em>, optional) – Used only when it is the last argument.<br><strong>force_melee</strong> (<em>boolean</em>, optional) – Default <code>true</code>.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>With three arguments the second one is ignored and the units walk.</li><li>Does nothing if there is no deployable object.</li><li>Does not take control of the units.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>interact_with_deployable_q<span class="ignore-header api-args">(position[, run, force_melee])</span> {#battle-unit-controller-interact-with-deployable-q}

<div class="api-body">
<p>Same as interact_with_deployable(), but after the orders the units already have.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>position</strong> (<a href="#battle-vector"><em>battle_vector</em></a>)<br><strong>run</strong> (<em>boolean</em>, optional) – Used only when it is the last argument.<br><strong>force_melee</strong> (<em>boolean</em>, optional) – Default <code>true</code>.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>kill<span class="ignore-header api-args">()</span> {#battle-unit-controller-kill}

<div class="api-body">
<p>Kills every man in the units.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>leave_building<span class="ignore-header api-args">()</span> {#battle-unit-controller-leave-building}

<div class="api-body">
<p>Orders the units to leave the building they are in.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>melee<span class="ignore-header api-args">(enable)</span> {#battle-unit-controller-melee}

<div class="api-body">
<p>Switches melee mode on or off.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>enable</strong> (<em>boolean</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>morale_behavior_default<span class="ignore-header api-args">()</span> {#battle-unit-controller-morale-behavior-default}

<div class="api-body">
<p>Gives the units normal morale again.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>morale_behavior_fearless<span class="ignore-header api-args">()</span> {#battle-unit-controller-morale-behavior-fearless}

<div class="api-body">
<p>Makes the units fearless.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>morale_behavior_rout<span class="ignore-header api-args">()</span> {#battle-unit-controller-morale-behavior-rout}

<div class="api-body">
<p>Makes the units rout and never rally.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>occupy_vehicle<span class="ignore-header api-args">(vehicle[, run])</span> {#battle-unit-controller-occupy-vehicle}

<div class="api-body">
<p>Orders the units to take over a siege vehicle.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>vehicle</strong> (<a href="#battle-vehicle"><em>battle.vehicle</em></a>)<br><strong>run</strong> (<em>boolean</em>, optional) – Default <code>false</code>.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>occupy_vehicle_q<span class="ignore-header api-args">(vehicle[, run])</span> {#battle-unit-controller-occupy-vehicle-q}

<div class="api-body">
<p>Same as occupy_vehicle(), but after the orders the units already have.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>vehicle</strong> (<a href="#battle-vehicle"><em>battle.vehicle</em></a>)<br><strong>run</strong> (<em>boolean</em>, optional) – Default <code>false</code>.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>occupy_zone<span class="ignore-header api-args">(position[, run])</span> {#battle-unit-controller-occupy-zone}

<div class="api-body">
<p>Orders the units to occupy the zone at a position.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>position</strong> (<a href="#battle-vector"><em>battle_vector</em></a>)<br><strong>run</strong> (<em>boolean</em>, optional) – Default <code>false</code>.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing if there is no zone there.</li><li>Does not take control of the units.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>occupy_zone_q<span class="ignore-header api-args">(position[, run])</span> {#battle-unit-controller-occupy-zone-q}

<div class="api-body">
<p>Same as occupy_zone(), but after the orders the units already have.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>position</strong> (<a href="#battle-vector"><em>battle_vector</em></a>)<br><strong>run</strong> (<em>boolean</em>, optional) – Default <code>false</code>.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>perform_special_ability<span class="ignore-header api-args">(ability_key)</span> {#battle-unit-controller-perform-special-ability}

<div class="api-body">
<p>Uses a special ability.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>ability_key</strong> (<em>string</em>) – Key from the <code>unit_special_abilities</code> table. Spaces count as <code>_</code>, capitals as lower case.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Raises a Lua error for an unknown key, or if any unit in the controller cannot use the ability right now.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>perform_special_ability_q<span class="ignore-header api-args">(ability_key)</span> {#battle-unit-controller-perform-special-ability-q}

<div class="api-body">
<p>Same as perform_special_ability(), but after the orders the units already have.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>ability_key</strong> (<em>string</em>) – Key from the <code>unit_special_abilities</code> table. Spaces count as <code>_</code>, capitals as lower case.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>release_control<span class="ignore-header api-args">()</span> {#battle-unit-controller-release-control}

<div class="api-body">
<p>Gives the units back to the player, or to the AI if the army is not a player's.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>rotate<span class="ignore-header api-args">(angle[, run])</span> {#battle-unit-controller-rotate}

<div class="api-body">
<p>Orders the units to turn.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>angle</strong> (<em>number</em>) – In degrees.<br><strong>run</strong> (<em>boolean</em>, optional) – Default <code>false</code>.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>rotate_q<span class="ignore-header api-args">(angle[, run])</span> {#battle-unit-controller-rotate-q}

<div class="api-body">
<p>Same as rotate(), but after the orders the units already have.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>angle</strong> (<em>number</em>) – In degrees.<br><strong>run</strong> (<em>boolean</em>, optional) – Default <code>false</code>.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>select_deployable_object<span class="ignore-header api-args">(name)</span> {#battle-unit-controller-select-deployable-object}

<div class="api-body">
<p>Chooses which deployable object the units will place.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>name</strong> (<em>string</em>) – <code>fougasse_basic</code>, <code>fougasse_improved</code>, <code>wooden_stakes</code>, <code>chevaux_de_frise</code>, <code>earthworks</code>, <code>gabionade</code>, <code>bamboo_wall</code> or <code>pavisse_deployable</code>.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>An unknown name raises a Lua error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>set_always_visible_to_all<span class="ignore-header api-args">(visible)</span> {#battle-unit-controller-set-always-visible-to-all}

<div class="api-body">
<p>Sets whether everyone always sees the units.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>visible</strong> (<em>boolean</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>set_invincible<span class="ignore-header api-args">(invincible)</span> {#battle-unit-controller-set-invincible}

<div class="api-body">
<p>Sets whether the units are invincible.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>invincible</strong> (<em>boolean</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>set_invisible_to_all<span class="ignore-header api-args">(invisible[, update_ui])</span> {#battle-unit-controller-set-invisible-to-all}

<div class="api-body">
<p>Hides the units from everyone, or shows them again.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>invisible</strong> (<em>boolean</em>) – <code>true</code> hides them.<br><strong>update_ui</strong> (<em>boolean</em>, optional) – Also remove or restore the unit cards. Default <code>true</code>.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The error message of this method calls the first argument "visible", but <code>true</code> hides the units.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>start_celebrating<span class="ignore-header api-args">()</span> {#battle-unit-controller-start-celebrating}

<div class="api-body">
<p>Makes the units celebrate.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>start_taunting<span class="ignore-header api-args">()</span> {#battle-unit-controller-start-taunting}

<div class="api-body">
<p>Makes the units taunt.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>step_backward<span class="ignore-header api-args">()</span> {#battle-unit-controller-step-backward}

<div class="api-body">
<p>Moves the units back by 2.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>step_forward<span class="ignore-header api-args">()</span> {#battle-unit-controller-step-forward}

<div class="api-body">
<p>Moves the units forward by 2.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>take_control<span class="ignore-header api-args">()</span> {#battle-unit-controller-take-control}

<div class="api-body">
<p>Takes the units away from the player or AI. Most orders do this by themselves.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>teleport_to_location<span class="ignore-header api-args">(position, angle, width)</span> {#battle-unit-controller-teleport-to-location}

<div class="api-body">
<p>Moves the units to a place at once and clears their orders.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>position</strong> (<a href="#battle-vector"><em>battle_vector</em></a> | <a href="#battle-location"><em>battle_location</em></a>)<br><strong>angle</strong> (<em>number</em>) – Facing in degrees.<br><strong>width</strong> (<em>number</em>) – Formation width, above 0.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>trigger_sound_vo<span class="ignore-header api-args">(name)</span> {#battle-unit-controller-trigger-sound-vo}

<div class="api-body">
<p>Plays a voice line for the units.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>name</strong> (<em>string</em>) – Name of the sound.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>An unknown name plays nothing.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>update_card_existance_on_HUD<span class="ignore-header api-args">()</span> {#battle-unit-controller-update-card-existance-on-HUD}

<div class="api-body">
<p>Adds the unit cards to the interface, or removes them if the units are invisible.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>withdraw<span class="ignore-header api-args">(run)</span> {#battle-unit-controller-withdraw}

<div class="api-body">
<p>Orders the units to withdraw from the battle.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>run</strong> (<em>boolean</em>) – Required, but ignored.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The units always run, even with <code>false</code>.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_controller:</span>withdraw_q<span class="ignore-header api-args">(run)</span> {#battle-unit-controller-withdraw-q}

<div class="api-body">
<p>Same as withdraw(), but after the orders the units already have.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>run</strong> (<em>boolean</em>) – Required, but ignored.</td></tr></tbody></table>
</div>

</div>

## battle.units {#battle-units}

<p class="api-meta"><code>battle.units</code> · 4 methods · <a href="#top">back to index</a></p>

The units of an army.

<div class="api-method">

### <span class="ignore-header api-recv">units:</span>count<span class="ignore-header api-args">()</span> {#battle-units-count}

<div class="api-body">
<p>Number of units. Artillery mounted on buildings is not counted.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">units:</span>item<span class="ignore-header api-args">(name_or_index)</span> {#battle-units-item}

<div class="api-body">
<p>A unit by its script name or 1-based index.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>name_or_index</strong> (<em>string</em> | <em>integer</em>) – The script name, or a 1-based index.</td></tr><tr><th>Return type</th><td><a href="#battle-unit"><em>battle.unit</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>An unknown name or index raises a Lua error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">units:</span>kill_commander<span class="ignore-header api-args">()</span> {#battle-units-kill-commander}

<div class="api-body">
<p>Kills the general of the army.</p>
<div class="api-note"><p class="title">Note</p><ul><li>Raises a Lua error if the commander is already dead. Check <code>is_commander_alive()</code> on the army first.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">units:</span>mountable_artillery_item<span class="ignore-header api-args">(name_or_index)</span> {#battle-units-mountable-artillery-item}

<div class="api-body">
<p>Artillery mounted on a building, by its script name or 1-based index.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>name_or_index</strong> (<em>string</em> | <em>integer</em>) – The script name, or a 1-based index.</td></tr><tr><th>Return type</th><td><a href="#battle-unit"><em>battle.unit</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>An unknown name or index raises a Lua error, and there is no method for the number of these units.</li></ul></div>
</div>

</div>

## battle.vehicle {#battle-vehicle}

<p class="api-meta"><code>battle.vehicle</code> · 1 methods · <a href="#top">back to index</a></p>

A siege vehicle.

<div class="api-method">

### <span class="ignore-header api-recv">vehicle:</span>position<span class="ignore-header api-args">()</span> {#battle-vehicle-position}

<div class="api-body">
<p>The position of the vehicle.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#battle-vector"><em>battle_vector</em></a></td></tr></tbody></table>
</div>

</div>

## battle.weather {#battle-weather}

<p class="api-meta"><code>battle.weather</code> · 8 methods · <a href="#top">back to index</a></p>

Weather and lighting. Get it with empire_battle:weather().

<div class="api-method">

### <span class="ignore-header api-recv">weather:</span>add_dust<span class="ignore-header api-args">(level, start_delta, duration)</span> {#battle-weather-add-dust}

<div class="api-body">
<p>Adds dust to the weather.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>level</strong> (<em>number</em>) – How strong it is.<br><strong>start_delta</strong> (<em>number</em>)<br><strong>duration</strong> (<em>number</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">weather:</span>add_rain<span class="ignore-header api-args">(level, start_delta, duration)</span> {#battle-weather-add-rain}

<div class="api-body">
<p>Adds rain to the weather.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>level</strong> (<em>number</em>) – How strong it is.<br><strong>start_delta</strong> (<em>number</em>)<br><strong>duration</strong> (<em>number</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">weather:</span>add_snow<span class="ignore-header api-args">(level, start_delta, duration)</span> {#battle-weather-add-snow}

<div class="api-body">
<p>Adds snow to the weather.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>level</strong> (<em>number</em>) – How strong it is.<br><strong>start_delta</strong> (<em>number</em>)<br><strong>duration</strong> (<em>number</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">weather:</span>change_lighting<span class="ignore-header api-args">(filename)</span> {#battle-weather-change-lighting}

<div class="api-body">
<p>Loads another lighting file.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>filename</strong> (<em>string</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">weather:</span>clear_weather<span class="ignore-header api-args">()</span> {#battle-weather-clear-weather}

<div class="api-body">
<p>Clears the weather.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">weather:</span>enable_random_lightning<span class="ignore-header api-args">(enable)</span> {#battle-weather-enable-random-lightning}

<div class="api-body">
<p>Turns random lightning on or off.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>enable</strong> (<em>boolean</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">weather:</span>trigger_lightning_sheet<span class="ignore-header api-args">(position)</span> {#battle-weather-trigger-lightning-sheet}

<div class="api-body">
<p>Triggers sheet lightning at a position.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>position</strong> (<a href="#battle-vector"><em>battle_vector</em></a> | <a href="#battle-location"><em>battle_location</em></a>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">weather:</span>trigger_lightning_strike<span class="ignore-header api-args">(position)</span> {#battle-weather-trigger-lightning-strike}

<div class="api-body">
<p>Triggers a lightning strike at a position.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>position</strong> (<a href="#battle-vector"><em>battle_vector</em></a> | <a href="#battle-location"><em>battle_location</em></a>)</td></tr></tbody></table>
</div>

</div>

## battle_location {#battle-location}

<p class="api-meta"><code>battle_location</code> · 2 methods · <a href="#top">back to index</a></p>

A position that can be passed to unit orders instead of a battle_vector.

<div class="api-method">

### <span class="ignore-header api-recv">battle_location:</span>get_position<span class="ignore-header api-args">()</span> {#battle-location-get-position}

<div class="api-body">
<p>The position.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#battle-vector"><em>battle_vector</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">battle_location:</span>set_position<span class="ignore-header api-args">(x, y, z)</span> {#battle-location-set-position}

<div class="api-body">
<p>Sets the position.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>x</strong> (<em>number</em>)<br><strong>y</strong> (<em>number</em>)<br><strong>z</strong> (<em>number</em>)</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Also accepts one battle_vector instead of three numbers. Any other number of arguments raises a Lua error.</li></ul></div>
</div>

</div>

## battle_sound_effect {#battle-sound-effect}

<p class="api-meta"><code>battle_sound_effect</code> · 4 methods · <a href="#top">back to index</a></p>

A sound you can play in the battle. Create it with battle_sound_effect:new(), then load() and play3D().

<div class="api-method">

### <span class="ignore-header api-recv">battle_sound_effect:</span>is_playing<span class="ignore-header api-args">()</span> {#battle-sound-effect-is-playing}

<div class="api-body">
<p>Whether the sound is playing.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">battle_sound_effect:</span>load<span class="ignore-header api-args">(name)</span> {#battle-sound-effect-load}

<div class="api-body">
<p>Chooses the sound to play.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>name</strong> (<em>string</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">battle_sound_effect:</span>play3D<span class="ignore-header api-args">(position)</span> {#battle-sound-effect-play3D}

<div class="api-body">
<p>Plays the sound at a position on the battlefield.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>position</strong> (<a href="#battle-vector"><em>battle_vector</em></a> | <a href="#battle-location"><em>battle_location</em></a>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">battle_sound_effect:</span>stop<span class="ignore-header api-args">()</span> {#battle-sound-effect-stop}

<div class="api-body">
<p>Stops the sound.</p>
</div>

</div>

## battle_vector {#battle-vector}

<p class="api-meta"><code>battle_vector</code> · 11 methods · <a href="#top">back to index</a></p>

A point or direction on the battlefield; y is the height. Create it with battle_vector:new(x, y, z).

<div class="api-method">

### <span class="ignore-header api-recv">battle_vector:</span>distance<span class="ignore-header api-args">(other)</span> {#battle-vector-distance}

<div class="api-body">
<p>Distance to another vector.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>other</strong> (<a href="#battle-vector"><em>battle_vector</em></a>)</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">battle_vector:</span>distance_xz<span class="ignore-header api-args">(other)</span> {#battle-vector-distance-xz}

<div class="api-body">
<p>Distance to another vector, ignoring height.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>other</strong> (<a href="#battle-vector"><em>battle_vector</em></a>)</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">battle_vector:</span>get_x<span class="ignore-header api-args">()</span> {#battle-vector-get-x}

<div class="api-body">
<p>The x coordinate.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">battle_vector:</span>get_y<span class="ignore-header api-args">()</span> {#battle-vector-get-y}

<div class="api-body">
<p>The y coordinate.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">battle_vector:</span>get_z<span class="ignore-header api-args">()</span> {#battle-vector-get-z}

<div class="api-body">
<p>The z coordinate.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">battle_vector:</span>length<span class="ignore-header api-args">()</span> {#battle-vector-length}

<div class="api-body">
<p>Length of the vector.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">battle_vector:</span>length_xz<span class="ignore-header api-args">()</span> {#battle-vector-length-xz}

<div class="api-body">
<p>Length of the vector, ignoring height.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">battle_vector:</span>set<span class="ignore-header api-args">(x, y, z)</span> {#battle-vector-set}

<div class="api-body">
<p>Sets all three coordinates.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>x</strong> (<em>number</em>)<br><strong>y</strong> (<em>number</em>)<br><strong>z</strong> (<em>number</em>)</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Also accepts one battle_vector instead of three numbers. Any other number of arguments raises a Lua error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">battle_vector:</span>set_x<span class="ignore-header api-args">(x)</span> {#battle-vector-set-x}

<div class="api-body">
<p>Sets the x coordinate.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>x</strong> (<em>number</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">battle_vector:</span>set_y<span class="ignore-header api-args">(y)</span> {#battle-vector-set-y}

<div class="api-body">
<p>Sets the y coordinate.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>y</strong> (<em>number</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">battle_vector:</span>set_z<span class="ignore-header api-args">(z)</span> {#battle-vector-set-z}

<div class="api-body">
<p>Sets the z coordinate.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>z</strong> (<em>number</em>)</td></tr></tbody></table>
</div>

</div>

## empire_battle {#empire-battle}

<p class="api-meta"><code>empire_battle</code> · 76 methods · <a href="#top">back to index</a></p>

The battle itself: its armies, camera, music, timers and event handlers. Create it with empire_battle:new().

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>add_ping_icon<span class="ignore-header api-args">(x, y, z[, type, waypoint, rotation])</span> {#empire-battle-add-ping-icon}

<div class="api-body">
<p>Puts a ping marker on the battlefield.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>x</strong> (<em>number</em>)<br><strong>y</strong> (<em>number</em>)<br><strong>z</strong> (<em>number</em>)<br><strong>type</strong> (<em>integer</em>, optional) – Marker type: 1 standard, 2 move, 3 attack, 4 defend, 5 artillery, 6 disembark, 7 notification. Default 1.<br><strong>waypoint</strong> (<em>boolean</em>, optional) – Default <code>false</code>.<br><strong>rotation</strong> (<em>number</em>, optional) – Default 0.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The type counts only when you also pass <code>waypoint</code>.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>advice_finished<span class="ignore-header api-args">()</span> {#empire-battle-advice-finished}

<div class="api-body">
<p>Whether the advisor has stopped talking.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>alliances<span class="ignore-header api-args">()</span> {#empire-battle-alliances}

<div class="api-body">
<p>The alliances in the battle.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#battle-alliances"><em>battle.alliances</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>assault_equipment<span class="ignore-header api-args">()</span> {#empire-battle-assault-equipment}

<div class="api-body">
<p>The siege vehicles.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#battle-assault-equipment"><em>battle.assault_equipment</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>buildings<span class="ignore-header api-args">()</span> {#empire-battle-buildings}

<div class="api-body">
<p>The buildings.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#battle-buildings"><em>battle.buildings</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>camera<span class="ignore-header api-args">()</span> {#empire-battle-camera}

<div class="api-body">
<p>The camera.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#battle-camera"><em>battle.camera</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>change_conflict_time_update_overridden<span class="ignore-header api-args">(stopped)</span> {#empire-battle-change-conflict-time-update-overridden}

<div class="api-body">
<p>Stops or restarts the battle clock.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>stopped</strong> (<em>boolean</em>) – <code>true</code> stops the clock.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>change_victory_countdown_limit<span class="ignore-header api-args">(seconds)</span> {#empire-battle-change-victory-countdown-limit}

<div class="api-body">
<p>Sets the time between the victory and the end of the battle.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>seconds</strong> (<em>number</em>) – Time in seconds. A negative number: the battle does not end by itself.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>cindy_playback<span class="ignore-header api-args">(path, clear_scenes[, expire_camera, queued])</span> {#empire-battle-cindy-playback}

<div class="api-body">
<p>Plays a cinematic scene, including its camera.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>path</strong> (<em>string</em>) – Path of the scene file.<br><strong>clear_scenes</strong> (<em>boolean</em>) – Remove the animated scenes when it ends.<br><strong>expire_camera</strong> (<em>boolean</em>, optional) – Release the camera when it ends. Default <code>false</code>.<br><strong>queued</strong> (<em>boolean</em>, optional) – <code>false</code> starts it at once instead of through the command queue.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>When you pass the fourth argument, the third one is ignored and counts as <code>false</code>.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>cindy_playback_no_camera<span class="ignore-header api-args">(path, clear_scenes[, queued])</span> {#empire-battle-cindy-playback-no-camera}

<div class="api-body">
<p>Plays a cinematic scene without its camera.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>path</strong> (<em>string</em>) – Path of the scene file.<br><strong>clear_scenes</strong> (<em>boolean</em>) – Remove the animated scenes when it ends.<br><strong>queued</strong> (<em>boolean</em>, optional) – <code>false</code> starts it at once instead of through the command queue.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>close_advisor<span class="ignore-header api-args">()</span> {#empire-battle-close-advisor}

<div class="api-body">
<p>Closes the current advice.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>create_ui_attack_group<span class="ignore-header api-args">(target, ...)</span> {#empire-battle-create-ui-attack-group}

<div class="api-body">
<p>Shows a group of units with a target to attack in the interface.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>target</strong> (<a href="#battle-unit"><em>battle.unit</em></a>)<br><strong>...</strong> (<a href="#battle-unit"><em>battle.unit</em></a>) – The units of the group.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>create_ui_defend_group<span class="ignore-header api-args">(x, z, ...)</span> {#empire-battle-create-ui-defend-group}

<div class="api-body">
<p>Shows a group of units with a place to defend in the interface.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>x</strong> (<em>number</em>)<br><strong>z</strong> (<em>number</em>)<br><strong>...</strong> (<a href="#battle-unit"><em>battle.unit</em></a>) – The units of the group.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>debug_drawing<span class="ignore-header api-args">()</span> {#empire-battle-debug-drawing}

<div class="api-body">
<p>Drawing on the ground, for testing.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#battle-debug-drawing"><em>battle.debug_drawing</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>disable_shortcut<span class="ignore-header api-args">(shortcut, disabled)</span> {#empire-battle-disable-shortcut}

<div class="api-body">
<p>Disables or enables a keyboard shortcut.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>shortcut</strong> (<em>string</em>) – Name of the shortcut, for example <code>toggle_pause</code>.<br><strong>disabled</strong> (<em>boolean</em>) – <code>true</code> disables it.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>enable_cinematic_camera<span class="ignore-header api-args">(enable)</span> {#empire-battle-enable-cinematic-camera}

<div class="api-body">
<p>Switches to the cinematic camera or back to the previous one.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>enable</strong> (<em>boolean</em>)</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing without exactly one argument.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>enable_cinematic_ui<span class="ignore-header api-args">(enable, show_cursor[, show_borders])</span> {#empire-battle-enable-cinematic-ui}

<div class="api-body">
<p>Hides the battle interface for a cinematic, or brings it back.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>enable</strong> (<em>boolean</em>)<br><strong>show_cursor</strong> (<em>boolean</em>)<br><strong>show_borders</strong> (<em>boolean</em>, optional) – Black borders. Default <code>false</code>.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing with fewer than two or more than three arguments.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>enable_tooltips<span class="ignore-header api-args">(enable)</span> {#empire-battle-enable-tooltips}

<div class="api-body">
<p>Turns tooltips on or off.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>enable</strong> (<em>boolean</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>end_benchmark<span class="ignore-header api-args">()</span> {#empire-battle-end-benchmark}

<div class="api-body">
<p>Makes the local player quit the battle.</p>
<div class="api-note"><p class="title">Note</p><ul><li>It does so in any battle, not only in a benchmark.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>end_current_battle_phase<span class="ignore-header api-args">()</span> {#empire-battle-end-current-battle-phase}

<div class="api-body">
<p>Ends the current phase for the local player, for example deployment.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>error<span class="ignore-header api-args">(message)</span> {#empire-battle-error}

<div class="api-body">
<p>Meant to report an error.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>message</strong> (<em>string</em>)</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing with the message: nothing is shown or logged.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>fade_volume<span class="ignore-header api-args">(type, volume, fade_time)</span> {#empire-battle-fade-volume}

<div class="api-body">
<p>Fades a volume to a new level.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>type</strong> (<em>integer</em>) – 0 music, 1 effects, 2 advisor, 3 voices, 4 interface, 5 movies, 6 voice chat, 7 master.<br><strong>volume</strong> (<em>number</em>) – Rounded to a whole number.<br><strong>fade_time</strong> (<em>number</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>get_volume<span class="ignore-header api-args">(type)</span> {#empire-battle-get-volume}

<div class="api-body">
<p>The volume set by scripts.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>type</strong> (<em>integer</em>) – 0 music, 1 effects, 2 advisor, 3 voices, 4 interface, 5 movies, 6 voice chat, 7 master.</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>highlight_component<span class="ignore-header api-args">(parent, component, enable[, square])</span> {#empire-battle-highlight-component}

<div class="api-body">
<p>Highlights a part of the interface, or removes the highlight.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>parent</strong> (<em>string</em>) – Name of a parent component.<br><strong>component</strong> (<em>string</em>) – Name of the component.<br><strong>enable</strong> (<em>boolean</em>)<br><strong>square</strong> (<em>boolean</em>, optional) – Use a square highlight. Default <code>false</code>.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Without a boolean at the end the names are not read at all.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>is_battle_over<span class="ignore-header api-args">()</span> {#empire-battle-is-battle-over}

<div class="api-body">
<p>Whether the battle has ended and the screen is frozen.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>is_benchmarking_mode<span class="ignore-header api-args">()</span> {#empire-battle-is-benchmarking-mode}

<div class="api-body">
<p>Whether the game runs a benchmark.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>is_movie_playing<span class="ignore-header api-args">()</span> {#empire-battle-is-movie-playing}

<div class="api-body">
<p>Whether a movie is playing.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>is_music_playing<span class="ignore-header api-args">(name)</span> {#empire-battle-is-music-playing}

<div class="api-body">
<p>Meant to tell whether a piece of music is playing.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>name</strong> (<em>string</em>)</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does not work: it always returns false.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>local_alliance<span class="ignore-header api-args">()</span> {#empire-battle-local-alliance}

<div class="api-body">
<p>The 1-based index of the local player's alliance, for battle.alliances item().</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>local_army<span class="ignore-header api-args">()</span> {#empire-battle-local-army}

<div class="api-body">
<p>The 1-based index of the local player's army, for battle.armies item().</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>modify_battle_speed<span class="ignore-header api-args">(speed)</span> {#empire-battle-modify-battle-speed}

<div class="api-body">
<p>Changes the battle speed and remembers the old one for restore_battle_speed().</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>speed</strong> (<em>number</em>) – A multiplier: 1 is normal speed, 2 is twice as fast.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Calling it twice in a row overwrites the remembered speed.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>out<span class="ignore-header api-args">(text)</span> {#empire-battle-out}

<div class="api-body">
<p>Meant to print a text.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>text</strong> (<em>string</em>)</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Prints nothing: the text is prepared and then thrown away.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>place_naval_mine<span class="ignore-header api-args">(position)</span> {#empire-battle-place-naval-mine}

<div class="api-body">
<p>Places a naval mine.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>position</strong> (<a href="#battle-vector"><em>battle_vector</em></a>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>play_movie<span class="ignore-header api-args">(filename, play_audio)</span> {#empire-battle-play-movie}

<div class="api-body">
<p>Plays a movie.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>filename</strong> (<em>string</em>)<br><strong>play_audio</strong> (<em>boolean</em>)</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing without exactly two arguments.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>play_music<span class="ignore-header api-args">(name)</span> {#empire-battle-play-music}

<div class="api-body">
<p>Plays a piece of music.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>name</strong> (<em>string</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>play_music_custom_fade<span class="ignore-header api-args">(name, fade_time)</span> {#empire-battle-play-music-custom-fade}

<div class="api-body">
<p>Plays a piece of music with a fade.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>name</strong> (<em>string</em>)<br><strong>fade_time</strong> (<em>number</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>random_number<span class="ignore-header api-args">()</span> {#empire-battle-random-number}

<div class="api-body">
<p>A random number from 0 to 1.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>register_battle_phase_handler<span class="ignore-header api-args">(function_name)</span> {#empire-battle-register-battle-phase-handler}

<div class="api-body">
<p>Calls your function when the battle phase changes. It gets a battle.commandevent whose get_name() is the phase.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>function_name</strong> (<em>string</em>) – Name of a global function.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The function must already exist, or a Lua error is raised. There is one handler: a new one replaces the old.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>register_command_handler<span class="ignore-header api-args">(function_name)</span> {#empire-battle-register-command-handler}

<div class="api-body">
<p>Calls your function for battle commands, such as unit orders. It gets a battle.commandevent.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>function_name</strong> (<em>string</em>) – Name of a global function.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The function must already exist, or a Lua error is raised. There is one handler: a new one replaces the old.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>register_input_handler<span class="ignore-header api-args">(function_name)</span> {#empire-battle-register-input-handler}

<div class="api-body">
<p>Calls your function when the player moves the camera. It gets the name of the input, for example <code>rotate up</code>.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>function_name</strong> (<em>string</em>) – Name of a global function.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The function must already exist, or a Lua error is raised. There is one handler: a new one replaces the old.</li><li>Names: <code>move forward</code>, <code>move forward fast</code>, <code>move backward</code>, <code>move left</code>, <code>move right</code>, <code>move up</code>, <code>move down</code>, <code>rotate left</code>, <code>rotate right</code>, <code>rotate up</code>, <code>rotate down</code>. With the mouse at the edge of the screen: <code>edge move forward</code>, <code>edge move backward</code>, <code>edge move left</code>, <code>edge move right</code>, <code>edge rotate left</code>, <code>edge rotate right</code>.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>register_repeating_timer<span class="ignore-header api-args">(function_name[, interval_ms])</span> {#empire-battle-register-repeating-timer}

<div class="api-body">
<p>Calls your function again and again. It gets the battle time in milliseconds. Stop it with unregister_timer().</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>function_name</strong> (<em>string</em>) – Name of a global function.<br><strong>interval_ms</strong> (<em>integer</em>, optional) – Time in milliseconds of battle time. Default 1000.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The function must already exist, or a Lua error is raised.</li><li>One timer per function name: registering the same name again resets the timer.</li><li>Battle time moves in steps of 100 ms, so shorter times are not more precise.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>register_singleshot_timer<span class="ignore-header api-args">(function_name[, interval_ms])</span> {#empire-battle-register-singleshot-timer}

<div class="api-body">
<p>Calls your function once after a delay. It gets the battle time in milliseconds.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>function_name</strong> (<em>string</em>) – Name of a global function.<br><strong>interval_ms</strong> (<em>integer</em>, optional) – Time in milliseconds of battle time. Default 1000.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The function must already exist, or a Lua error is raised.</li><li>One timer per function name: registering the same name again resets the timer.</li><li>Battle time moves in steps of 100 ms, so shorter times are not more precise.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>register_unit_selection_handler<span class="ignore-header api-args">(function_name)</span> {#empire-battle-register-unit-selection-handler}

<div class="api-body">
<p>Calls your function when a unit is selected or deselected. It gets the battle.unit and a boolean: true for selected.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>function_name</strong> (<em>string</em>) – Name of a global function.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The function must already exist, or a Lua error is raised. There is one handler: a new one replaces the old.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>release_escape_key<span class="ignore-header api-args">()</span> {#empire-battle-release-escape-key}

<div class="api-body">
<p>Gives the Escape key back to the game after steal_escape_key().</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>release_input_focus<span class="ignore-header api-args">()</span> {#empire-battle-release-input-focus}

<div class="api-body">
<p>Gives the shortcuts and the interface back to the player after steal_input_focus().</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>remaining_conflict_time<span class="ignore-header api-args">()</span> {#empire-battle-remaining-conflict-time}

<div class="api-body">
<p>Time left on the battle clock.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>If the battle length is set to a negative number, you get that number.</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>remove_ping_icon<span class="ignore-header api-args">(x, y, z)</span> {#empire-battle-remove-ping-icon}

<div class="api-body">
<p>Removes a ping marker.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>x</strong> (<em>number</em>)<br><strong>y</strong> (<em>number</em>)<br><strong>z</strong> (<em>number</em>)</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Also accepts one battle_vector instead of three numbers.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>restore_battle_speed<span class="ignore-header api-args">()</span> {#empire-battle-restore-battle-speed}

<div class="api-body">
<p>Goes back to the speed from before modify_battle_speed().</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>set_banners_enabled<span class="ignore-header api-args">(enabled)</span> {#empire-battle-set-banners-enabled}

<div class="api-body">
<p>Shows or hides the unit banners.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>enabled</strong> (<em>boolean</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>set_music_auto_playback<span class="ignore-header api-args">(enable)</span> {#empire-battle-set-music-auto-playback}

<div class="api-body">
<p>Sets whether the game chooses music by itself.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>enable</strong> (<em>boolean</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>set_music_loop<span class="ignore-header api-args">(enable)</span> {#empire-battle-set-music-loop}

<div class="api-body">
<p>Sets whether music loops.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>enable</strong> (<em>boolean</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>set_volume<span class="ignore-header api-args">(type, volume)</span> {#empire-battle-set-volume}

<div class="api-body">
<p>Sets a volume at once.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>type</strong> (<em>integer</em>) – 0 music, 1 effects, 2 advisor, 3 voices, 4 interface, 5 movies, 6 voice chat, 7 master.<br><strong>volume</strong> (<em>number</em>) – Rounded to a whole number.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>show_objective<span class="ignore-header api-args">(objective_key[, duration_ms, fade_ms])</span> {#empire-battle-show-objective}

<div class="api-body">
<p>Shows an objective on the screen.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>objective_key</strong> (<em>string</em>) – Key from the <code>scripted_objectives</code> table.<br><strong>duration_ms</strong> (<em>number</em>, optional) – Default 5000.<br><strong>fade_ms</strong> (<em>number</em>, optional) – Default 2000.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Takes one or three arguments; two raise a Lua error.</li><li>An unknown key shows an empty text.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>start_lighting_environment_cross_fade<span class="ignore-header api-args">(duration)</span> {#empire-battle-start-lighting-environment-cross-fade}

<div class="api-body">
<p>Starts a cross-fade of the lighting.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>duration</strong> (<em>number</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>start_terrain_effect<span class="ignore-header api-args">(name)</span> {#empire-battle-start-terrain-effect}

<div class="api-body">
<p>Starts a named effect placed on the map.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>name</strong> (<em>string</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>steal_escape_key<span class="ignore-header api-args">()</span> {#empire-battle-steal-escape-key}

<div class="api-body">
<p>Takes the Escape key from the game, so that it does not open the menu. The game calls your global function Esc_Key_Pressed() instead.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>steal_input_focus<span class="ignore-header api-args">()</span> {#empire-battle-steal-input-focus}

<div class="api-body">
<p>Takes the shortcuts and the interface away from the player. Pause and the Escape menu still work.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>stop_cindy_playback<span class="ignore-header api-args">([clear_scenes])</span> {#empire-battle-stop-cindy-playback}

<div class="api-body">
<p>Stops a cinematic scene.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>clear_scenes</strong> (<em>boolean</em>, optional) – Remove its animated scenes. Default <code>false</code>.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>stop_cindy_playback_no_camera<span class="ignore-header api-args">([clear_scenes])</span> {#empire-battle-stop-cindy-playback-no-camera}

<div class="api-body">
<p>Stops a scene started with cindy_playback_no_camera().</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>clear_scenes</strong> (<em>boolean</em>, optional) – Remove its animated scenes. Default <code>false</code>.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>stop_music<span class="ignore-header api-args">()</span> {#empire-battle-stop-music}

<div class="api-body">
<p>Stops the music.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>stop_music_custom_fade<span class="ignore-header api-args">(fade_time)</span> {#empire-battle-stop-music-custom-fade}

<div class="api-body">
<p>Stops the music with a fade.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>fade_time</strong> (<em>number</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>stop_terrain_effect<span class="ignore-header api-args">(name)</span> {#empire-battle-stop-terrain-effect}

<div class="api-body">
<p>Stops an effect started with start_terrain_effect().</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>name</strong> (<em>string</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>subtitles<span class="ignore-header api-args">()</span> {#empire-battle-subtitles}

<div class="api-body">
<p>The subtitles.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#battle-subtitles"><em>battle.subtitles</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>suppress_unit_musicians<span class="ignore-header api-args">(suppress)</span> {#empire-battle-suppress-unit-musicians}

<div class="api-body">
<p>Silences the musicians of the units.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>suppress</strong> (<em>boolean</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>suppress_unit_voices<span class="ignore-header api-args">(suppress)</span> {#empire-battle-suppress-unit-voices}

<div class="api-body">
<p>Silences the voices of the units.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>suppress</strong> (<em>boolean</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>suspend_contextual_advice<span class="ignore-header api-args">(suspend)</span> {#empire-battle-suspend-contextual-advice}

<div class="api-body">
<p>Pauses or resumes advice about the current situation.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>suspend</strong> (<em>boolean</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>trigger_projectile_launch<span class="ignore-header api-args">(projectile_key, from, to)</span> {#empire-battle-trigger-projectile-launch}

<div class="api-body">
<p>Fires a projectile from one place to another.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>projectile_key</strong> (<em>string</em>) – Key from the <code>projectiles</code> table.<br><strong>from</strong> (<a href="#battle-vector"><em>battle_vector</em></a>)<br><strong>to</strong> (<a href="#battle-vector"><em>battle_vector</em></a>)</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>An unknown key does nothing.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>ui_component<span class="ignore-header api-args">(name)</span> {#empire-battle-ui-component}

<div class="api-body">
<p>Finds a part of the interface by name.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>name</strong> (<em>string</em>)</td></tr><tr><th>Returns</th><td>nil if there is no such component. Wrap the result with <code>UIComponent()</code> before using it.</td></tr><tr><th>Return type</th><td><em>userdata</em> | <em>nil</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>unlock_achievement<span class="ignore-header api-args">(name)</span> {#empire-battle-unlock-achievement}

<div class="api-body">
<p>Unlocks an achievement for the player.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>name</strong> (<em>string</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>unregister_battle_phase_handler<span class="ignore-header api-args">()</span> {#empire-battle-unregister-battle-phase-handler}

<div class="api-body">
<p>Removes the function set with register_battle_phase_handler().</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>unregister_command_handler<span class="ignore-header api-args">()</span> {#empire-battle-unregister-command-handler}

<div class="api-body">
<p>Removes the function set with register_command_handler().</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>unregister_input_handler<span class="ignore-header api-args">()</span> {#empire-battle-unregister-input-handler}

<div class="api-body">
<p>Removes the function set with register_input_handler().</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>unregister_timer<span class="ignore-header api-args">(function_name)</span> {#empire-battle-unregister-timer}

<div class="api-body">
<p>Stops a timer.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>function_name</strong> (<em>string</em>) – The name used to register it.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Raises a Lua error if there is no such timer.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>unregister_unit_selection_handler<span class="ignore-header api-args">()</span> {#empire-battle-unregister-unit-selection-handler}

<div class="api-body">
<p>Removes the function set with register_unit_selection_handler().</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>vo_finished<span class="ignore-header api-args">()</span> {#empire-battle-vo-finished}

<div class="api-body">
<p>Meant to tell whether the voice line has ended.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does not work: it always returns true.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">empire_battle:</span>weather<span class="ignore-header api-args">()</span> {#empire-battle-weather}

<div class="api-body">
<p>The weather.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#battle-weather"><em>battle.weather</em></a></td></tr></tbody></table>
</div>

</div>

