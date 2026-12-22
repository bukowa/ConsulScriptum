---
title: "Total War: Thrones of Britannia Campaign Lua API Reference"
titleTemplate: false
description: "Total War Saga: Thrones of Britannia campaign scripting for modders: every Lua method of GAME, FACTION, CHARACTER, REGION and more, with arguments, return values and pitfalls."
pageClass: engine-api
outline: [2, 3]
---

# Thrones of Britannia Campaign API Reference {#top}

The Lua API of the Thrones of Britannia campaign, read from the game's own code: arguments, return values and the cases where a method does nothing or can crash the game. Use search (Ctrl+K) to jump to a method.

The same page for other games: [Rome II](./rome2-campaign-api) · [Attila](./attila-campaign-api).

::: warning Reverse-engineered, not official
These descriptions come from reading the game's compiled code, not from Creative Assembly documentation. They can be wrong. Test anything you depend on in game, especially the notes on crashes and edge cases.
:::

<p class="api-group">Start here</p>
<div class="api-index">
<a href="#game"><span class="name">GAME</span><span class="count">203</span><span class="text">The campaign scripting interface (scripting.game_interface): commands and queries for the whole campaign.</span></a>
<a href="#model-script-interface"><span class="name">MODEL</span><span class="count">23</span><span class="text">The campaign model: calendar, campaign settings, the world, and lookups of characters, factions and forces by CQI.</span></a>
<a href="#world-script-interface"><span class="name">WORLD</span><span class="count">9</span><span class="text">The campaign world: factions, regions, climate and created ancillaries.</span></a>
</div>

<p class="api-group">Factions and characters</p>
<div class="api-index">
<a href="#faction-script-interface"><span class="name">FACTION</span><span class="count">50</span><span class="text">A faction on the campaign map: its identity, diplomacy, economy, trade, technology, and its characters, armies and regions.</span></a>
<a href="#character-script-interface"><span class="name">CHARACTER</span><span class="count">83</span><span class="text">A character on the campaign map (general, agent or other), with its statistics, traits, family and position.</span></a>
<a href="#family-member-script-interface"><span class="name">FAMILY_MEMBER</span><span class="count">7</span><span class="text">A member of a faction's family tree, with links to the parents.</span></a>
<a href="#campaign-ai-script-interface"><span class="name">CAMPAIGN_AI</span><span class="count">12</span><span class="text">The campaign AI: read how one faction's AI feels about another, and the promotions and blocks scripts have set on that.</span></a>
<a href="#campaign-mission-script-interface"><span class="name">CAMPAIGN_MISSION</span><span class="count">5</span><span class="text">A mission issued to a faction.</span></a>
</div>

<p class="api-group">Armies</p>
<div class="api-index">
<a href="#military-force-script-interface"><span class="name">MILITARY_FORCE</span><span class="count">21</span><span class="text">An army or a navy on the campaign map, with its general and units.</span></a>
<a href="#unit-script-interface"><span class="name">UNIT</span><span class="count">17</span><span class="text">A unit in a military force on the campaign map.</span></a>
<a href="#military-force-building-script-interface"><span class="name">MILITARY_FORCE_BUILDING</span><span class="count">8</span><span class="text">A building in a force's own slot (hordes in Attila).</span></a>
<a href="#pending-battle-script-interface"><span class="name">PENDING_BATTLE</span><span class="count">30</span><span class="text">The battle about to be fought, or just fought, on the campaign map: its sides, type, autoresolve odds and results.</span></a>
</div>

<p class="api-group">Regions and settlements</p>
<div class="api-index">
<a href="#region-manager-script-interface"><span class="name">REGION_MANAGER</span><span class="count">8</span><span class="text">Looks up regions, settlements and building slots.</span></a>
<a href="#region-script-interface"><span class="name">REGION</span><span class="count">25</span><span class="text">A region on the campaign map: its settlement, buildings, slots, owner and province.</span></a>
<a href="#settlement-script-interface"><span class="name">SETTLEMENT</span><span class="count">11</span><span class="text">A settlement on the campaign map: its position, owner, region, building slots and the force garrisoned in it.</span></a>
<a href="#garrison-residence-script-interface"><span class="name">GARRISON_RESIDENCE</span><span class="count">16</span><span class="text">A place that can hold a garrison: a settlement or another region slot.</span></a>
<a href="#slot-script-interface"><span class="name">SLOT</span><span class="count">8</span><span class="text">A building slot of a region or settlement.</span></a>
<a href="#building-script-interface"><span class="name">BUILDING</span><span class="count">9</span><span class="text">A building in a region slot.</span></a>
</div>

<p class="api-group">Lists</p>
<div class="api-index">
<a href="#building-list-script-interface"><span class="name">BUILDING_LIST</span><span class="count">3</span><span class="text">A list of buildings (BUILDING_SCRIPT_INTERFACE).</span></a>
<a href="#character-list-script-interface"><span class="name">CHARACTER_LIST</span><span class="count">3</span><span class="text">A list of characters (CHARACTER_SCRIPT_INTERFACE).</span></a>
<a href="#faction-list-script-interface"><span class="name">FACTION_LIST</span><span class="count">3</span><span class="text">A list of factions (FACTION_SCRIPT_INTERFACE).</span></a>
<a href="#military-force-building-list-script-interface"><span class="name">MILITARY_FORCE_BUILDING_LIST</span><span class="count">3</span><span class="text">A list of buildings in a force's own slots (hordes in Attila), returned by military_force:buildings().</span></a>
<a href="#military-force-list-script-interface"><span class="name">MILITARY_FORCE_LIST</span><span class="count">3</span><span class="text">A list of military forces (MILITARY_FORCE_SCRIPT_INTERFACE).</span></a>
<a href="#region-list-script-interface"><span class="name">REGION_LIST</span><span class="count">3</span><span class="text">A list of regions (REGION_SCRIPT_INTERFACE).</span></a>
<a href="#slot-list-script-interface"><span class="name">SLOT_LIST</span><span class="count">5</span><span class="text">A list of building slots (SLOT_SCRIPT_INTERFACE).</span></a>
<a href="#unit-list-script-interface"><span class="name">UNIT_LIST</span><span class="count">4</span><span class="text">A list of units (UNIT_SCRIPT_INTERFACE).</span></a>
</div>

<p class="api-group">Other</p>
<div class="api-index">
<a href="#estate-script-interface"><span class="name">ESTATE</span><span class="count">4</span><span class="text">An estate that can be given to a character.</span></a>
<a href="#null-script-interface"><span class="name">NULL</span><span class="count">1</span><span class="text">What a method returns instead of an object when there is nothing to return, for example the owner of something that has none.</span></a>
<a href="#uicomponent"><span class="name">UIComponent</span><span class="count">96</span><span class="text">Method names only, from the engine dump.</span></a>
</div>

## BUILDING_LIST {#building-list-script-interface}

<p class="api-meta"><code>BUILDING_LIST_SCRIPT_INTERFACE</code> · 3 methods · <a href="#top">back to index</a></p>

A list of buildings (BUILDING_SCRIPT_INTERFACE). Iterate with num_items() and item_at(0 .. num_items() - 1).

<div class="api-method">

### <span class="ignore-header api-recv">building_list:</span>is_empty<span class="ignore-header api-args">()</span> {#building-list-script-interface-is-empty}

<div class="api-body">
<p>Whether the list has no items.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">building_list:</span>item_at<span class="ignore-header api-args">(index)</span> {#building-list-script-interface-item-at}

<div class="api-body">
<p>The item at a 0-based index.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>index</strong> (<em>integer</em>) – From 0 to num_items() - 1.</td></tr><tr><th>Returns</th><td>nil for a negative index or a wrong argument.</td></tr><tr><th>Return type</th><td><a href="#building-script-interface"><em>BUILDING_SCRIPT_INTERFACE</em></a> | <em>nil</em></td></tr></tbody></table>
<div class="api-crash"><p><strong>Crashes the game, or returns a broken object, for an index of num_items() or more: there is no upper bound check.</strong> Loop from 0 to num_items() - 1.</p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">building_list:</span>num_items<span class="ignore-header api-args">()</span> {#building-list-script-interface-num-items}

<div class="api-body">
<p>Number of items in the list.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

## BUILDING {#building-script-interface}

<p class="api-meta"><code>BUILDING_SCRIPT_INTERFACE</code> · 9 methods · <a href="#top">back to index</a></p>

A building in a region slot.

<div class="api-method">

### <span class="ignore-header api-recv">building:</span>chain<span class="ignore-header api-args">()</span> {#building-script-interface-chain}

<div class="api-body">
<p>The building's chain key.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>"" if the building has no chain.</td></tr><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">building:</span>faction<span class="ignore-header api-args">()</span> {#building-script-interface-faction}

<div class="api-body">
<p>The faction that owns the building.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#faction-script-interface"><em>FACTION_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Always returns an object, never NULL_SCRIPT_INTERFACE, so is_null_interface() cannot detect a missing value. Not confirmed in game that it can be missing.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">building:</span>is_null_interface<span class="ignore-header api-args">()</span> {#building-script-interface-is-null-interface}

<div class="api-body">
<p>Always false: only NULL_SCRIPT_INTERFACE answers true.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">building:</span>model<span class="ignore-header api-args">()</span> {#building-script-interface-model}

<div class="api-body">
<p>The campaign model.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#model-script-interface"><em>MODEL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">building:</span>name<span class="ignore-header api-args">()</span> {#building-script-interface-name}

<div class="api-body">
<p>The building's key (building_levels table).</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>"" if the building has no level data.</td></tr><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">building:</span>percent_health<span class="ignore-header api-args">()</span> {#building-script-interface-percent-health}

<div class="api-body">
<p>The building's health in percent (whole number).</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>0 if the building has no maximum health.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">building:</span>region<span class="ignore-header api-args">()</span> {#building-script-interface-region}

<div class="api-body">
<p>The region the building is in.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#region-script-interface"><em>REGION_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Always returns an object, never NULL_SCRIPT_INTERFACE, so is_null_interface() cannot detect a missing value. Not confirmed in game that it can be missing.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">building:</span>slot<span class="ignore-header api-args">()</span> {#building-script-interface-slot}

<div class="api-body">
<p>The region slot that holds the building.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#slot-script-interface"><em>SLOT_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Always returns an object, never NULL_SCRIPT_INTERFACE, so is_null_interface() cannot detect a missing value. Not confirmed in game that it can be missing.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">building:</span>superchain<span class="ignore-header api-args">()</span> {#building-script-interface-superchain}

<div class="api-body">
<p>The building's superchain key.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>"" if the building has no chain or superchain.</td></tr><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

## CAMPAIGN_AI {#campaign-ai-script-interface}

<p class="api-meta"><code>CAMPAIGN_AI_SCRIPT_INTERFACE</code> · 12 methods · <a href="#top">back to index</a></p>

The campaign AI: read how one faction's AI feels about another, and the promotions and blocks scripts have set on that.

<div class="api-method">

### <span class="ignore-header api-recv">campaign_ai:</span>is_null_interface<span class="ignore-header api-args">()</span> {#campaign-ai-script-interface-is-null-interface}

<div class="api-body">
<p>Always false: only NULL_SCRIPT_INTERFACE answers true.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">campaign_ai:</span>strategic_stance_between_factions<span class="ignore-header api-args">(faction_key, target_faction_key)</span> {#campaign-ai-script-interface-strategic-stance-between-factions}

<div class="api-body">
<p>How the AI of one faction currently feels about another faction.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Key of the faction whose AI has the stance.<br><strong>target_faction_key</strong> (<em>string</em>) – Key of the faction the stance is towards.</td></tr><tr><th>Returns</th><td>3 best friends, 2 very friendly, 1 friendly, 0 neutral, -1 unfriendly, -2 very unfriendly, -3 bitter enemies. Also 0 when a faction is not found or has no stance.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>0 means both "neutral" and "not found". Call strategic_stance_between_factions_available() first to tell them apart.</li><li>A wrong argument does not raise an error: the query runs with empty keys and gives the "not found" answer.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">campaign_ai:</span>strategic_stance_between_factions_available<span class="ignore-header api-args">(faction_key, target_faction_key)</span> {#campaign-ai-script-interface-strategic-stance-between-factions-available}

<div class="api-body">
<p>Whether the AI of one faction has a known stance towards another faction.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Key of the faction whose AI has the stance.<br><strong>target_faction_key</strong> (<em>string</em>) – Key of the faction the stance is towards.</td></tr><tr><th>Returns</th><td>false when a faction is not found or has no stance.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument does not raise an error: the query runs with empty keys and gives the "not found" answer.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">campaign_ai:</span>strategic_stance_between_factions_is_being_blocked<span class="ignore-header api-args">(faction_key, target_faction_key, stance)</span> {#campaign-ai-script-interface-strategic-stance-between-factions-is-being-blocked}

<div class="api-body">
<p>Meant to tell whether a stance is blocked, but the check is inverted (see note).</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Key of the faction whose AI has the stance.<br><strong>target_faction_key</strong> (<em>string</em>) – Key of the faction the stance is towards.<br><strong>stance</strong> (<em>integer</em>) – Stance: 3 best friends, 2 very friendly, 1 friendly, 0 neutral, -1 unfriendly, -2 very unfriendly, -3 bitter enemies. Values outside -3..3 are clamped.</td></tr><tr><th>Returns</th><td>true once the blocked-until round has passed; false while the block is still running, or when nothing is set for this pair.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument does not raise an error: the query runs with empty keys and gives the "not found" answer. If stance is not a number, a random stance is queried.</li><li>The result is inverted: true after the block has ended, false while it is active. Compare strategic_stance_between_factions_is_being_blocked_until() with the current round yourself instead.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">campaign_ai:</span>strategic_stance_between_factions_is_being_blocked_until<span class="ignore-header api-args">(faction_key, target_faction_key, stance)</span> {#campaign-ai-script-interface-strategic-stance-between-factions-is-being-blocked-until}

<div class="api-body">
<p>The round until which a stance is blocked.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Key of the faction whose AI has the stance.<br><strong>target_faction_key</strong> (<em>string</em>) – Key of the faction the stance is towards.<br><strong>stance</strong> (<em>integer</em>) – Stance: 3 best friends, 2 very friendly, 1 friendly, 0 neutral, -1 unfriendly, -2 very unfriendly, -3 bitter enemies. Values outside -3..3 are clamped.</td></tr><tr><th>Returns</th><td>0 when nothing is set for this pair.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument does not raise an error: the query runs with empty keys and gives the "not found" answer. If stance is not a number, a random stance is queried.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">campaign_ai:</span>strategic_stance_between_factions_promotion_current_level<span class="ignore-header api-args">(faction_key, target_faction_key, stance)</span> {#campaign-ai-script-interface-strategic-stance-between-factions-promotion-current-level}

<div class="api-body">
<p>The current strength of a stance promotion. It moves evenly from the start level to the end level between the start and end rounds.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Key of the faction whose AI has the stance.<br><strong>target_faction_key</strong> (<em>string</em>) – Key of the faction the stance is towards.<br><strong>stance</strong> (<em>integer</em>) – Stance: 3 best friends, 2 very friendly, 1 friendly, 0 neutral, -1 unfriendly, -2 very unfriendly, -3 bitter enemies. Values outside -3..3 are clamped.</td></tr><tr><th>Returns</th><td>0 before the start round or when nothing is set; the end level after the end round.</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument does not raise an error: the query runs with empty keys and gives the "not found" answer. If stance is not a number, a random stance is queried.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">campaign_ai:</span>strategic_stance_between_factions_promotion_end_level<span class="ignore-header api-args">(faction_key, target_faction_key, stance)</span> {#campaign-ai-script-interface-strategic-stance-between-factions-promotion-end-level}

<div class="api-body">
<p>The strength of a stance promotion at its end round and after.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Key of the faction whose AI has the stance.<br><strong>target_faction_key</strong> (<em>string</em>) – Key of the faction the stance is towards.<br><strong>stance</strong> (<em>integer</em>) – Stance: 3 best friends, 2 very friendly, 1 friendly, 0 neutral, -1 unfriendly, -2 very unfriendly, -3 bitter enemies. Values outside -3..3 are clamped.</td></tr><tr><th>Returns</th><td>0 when nothing is set for this pair.</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument does not raise an error: the query runs with empty keys and gives the "not found" answer. If stance is not a number, a random stance is queried.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">campaign_ai:</span>strategic_stance_between_factions_promotion_end_round<span class="ignore-header api-args">(faction_key, target_faction_key, stance)</span> {#campaign-ai-script-interface-strategic-stance-between-factions-promotion-end-round}

<div class="api-body">
<p>The round on which a stance promotion reaches its end level.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Key of the faction whose AI has the stance.<br><strong>target_faction_key</strong> (<em>string</em>) – Key of the faction the stance is towards.<br><strong>stance</strong> (<em>integer</em>) – Stance: 3 best friends, 2 very friendly, 1 friendly, 0 neutral, -1 unfriendly, -2 very unfriendly, -3 bitter enemies. Values outside -3..3 are clamped.</td></tr><tr><th>Returns</th><td>0 when nothing is set for this pair.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument does not raise an error: the query runs with empty keys and gives the "not found" answer. If stance is not a number, a random stance is queried.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">campaign_ai:</span>strategic_stance_between_factions_promotion_is_active<span class="ignore-header api-args">(faction_key, target_faction_key, stance)</span> {#campaign-ai-script-interface-strategic-stance-between-factions-promotion-is-active}

<div class="api-body">
<p>Whether a stance promotion currently has any effect.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Key of the faction whose AI has the stance.<br><strong>target_faction_key</strong> (<em>string</em>) – Key of the faction the stance is towards.<br><strong>stance</strong> (<em>integer</em>) – Stance: 3 best friends, 2 very friendly, 1 friendly, 0 neutral, -1 unfriendly, -2 very unfriendly, -3 bitter enemies. Values outside -3..3 are clamped.</td></tr><tr><th>Returns</th><td>false before the start round, when the current level is 0, or when nothing is set.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument does not raise an error: the query runs with empty keys and gives the "not found" answer. If stance is not a number, a random stance is queried.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">campaign_ai:</span>strategic_stance_between_factions_promotion_or_blocking_is_set<span class="ignore-header api-args">(faction_key, target_faction_key)</span> {#campaign-ai-script-interface-strategic-stance-between-factions-promotion-or-blocking-is-set}

<div class="api-body">
<p>Whether a script has set any stance promotion or block for this pair of factions.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Key of the faction whose AI has the stance.<br><strong>target_faction_key</strong> (<em>string</em>) – Key of the faction the stance is towards.</td></tr><tr><th>Returns</th><td>Also false when a faction is not found.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument does not raise an error: the query runs with empty keys and gives the "not found" answer.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">campaign_ai:</span>strategic_stance_between_factions_promotion_start_level<span class="ignore-header api-args">(faction_key, target_faction_key, stance)</span> {#campaign-ai-script-interface-strategic-stance-between-factions-promotion-start-level}

<div class="api-body">
<p>The strength of a stance promotion at its start round.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Key of the faction whose AI has the stance.<br><strong>target_faction_key</strong> (<em>string</em>) – Key of the faction the stance is towards.<br><strong>stance</strong> (<em>integer</em>) – Stance: 3 best friends, 2 very friendly, 1 friendly, 0 neutral, -1 unfriendly, -2 very unfriendly, -3 bitter enemies. Values outside -3..3 are clamped.</td></tr><tr><th>Returns</th><td>0 when nothing is set for this pair.</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument does not raise an error: the query runs with empty keys and gives the "not found" answer. If stance is not a number, a random stance is queried.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">campaign_ai:</span>strategic_stance_between_factions_promotion_start_round<span class="ignore-header api-args">(faction_key, target_faction_key, stance)</span> {#campaign-ai-script-interface-strategic-stance-between-factions-promotion-start-round}

<div class="api-body">
<p>The round on which a stance promotion starts.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Key of the faction whose AI has the stance.<br><strong>target_faction_key</strong> (<em>string</em>) – Key of the faction the stance is towards.<br><strong>stance</strong> (<em>integer</em>) – Stance: 3 best friends, 2 very friendly, 1 friendly, 0 neutral, -1 unfriendly, -2 very unfriendly, -3 bitter enemies. Values outside -3..3 are clamped.</td></tr><tr><th>Returns</th><td>0 when nothing is set for this pair.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument does not raise an error: the query runs with empty keys and gives the "not found" answer. If stance is not a number, a random stance is queried.</li></ul></div>
</div>

</div>

## CAMPAIGN_MISSION {#campaign-mission-script-interface}

<p class="api-meta"><code>CAMPAIGN_MISSION_SCRIPT_INTERFACE</code> · 5 methods · <a href="#top">back to index</a></p>

A mission issued to a faction.

<div class="api-method">

### <span class="ignore-header api-recv">campaign_mission:</span>faction<span class="ignore-header api-args">()</span> {#campaign-mission-script-interface-faction}

<div class="api-body">
<p>The faction the mission belongs to.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#faction-script-interface"><em>FACTION_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Always returns an object, never NULL_SCRIPT_INTERFACE, so is_null_interface() cannot detect a missing value. Not confirmed in game that it can be missing.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">campaign_mission:</span>is_null_interface<span class="ignore-header api-args">()</span> {#campaign-mission-script-interface-is-null-interface}

<div class="api-body">
<p>Always false: only NULL_SCRIPT_INTERFACE answers true.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">campaign_mission:</span>mission_issuer_record_key<span class="ignore-header api-args">()</span> {#campaign-mission-script-interface-mission-issuer-record-key}

<div class="api-body">
<p>Key of who issued the mission.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
<div class="api-crash"><p><strong>Can crash the game for a mission without an issuer: there is no check.</strong> Not confirmed in game that such missions exist.</p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">campaign_mission:</span>mission_record_key<span class="ignore-header api-args">()</span> {#campaign-mission-script-interface-mission-record-key}

<div class="api-body">
<p>The mission's key.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
<div class="api-crash"><p><strong>Can crash the game for a mission without mission data: there is no check.</strong> Not confirmed in game that such missions exist.</p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">campaign_mission:</span>model<span class="ignore-header api-args">()</span> {#campaign-mission-script-interface-model}

<div class="api-body">
<p>The campaign model.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#model-script-interface"><em>MODEL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Reached through the mission's faction, which is not checked first.</li></ul></div>
</div>

</div>

## CHARACTER_LIST {#character-list-script-interface}

<p class="api-meta"><code>CHARACTER_LIST_SCRIPT_INTERFACE</code> · 3 methods · <a href="#top">back to index</a></p>

A list of characters (CHARACTER_SCRIPT_INTERFACE). Iterate with num_items() and item_at(0 .. num_items() - 1).

<div class="api-method">

### <span class="ignore-header api-recv">character_list:</span>is_empty<span class="ignore-header api-args">()</span> {#character-list-script-interface-is-empty}

<div class="api-body">
<p>Whether the list has no items.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character_list:</span>item_at<span class="ignore-header api-args">(index)</span> {#character-list-script-interface-item-at}

<div class="api-body">
<p>The item at a 0-based index.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>index</strong> (<em>integer</em>) – From 0 to num_items() - 1.</td></tr><tr><th>Returns</th><td>nil for a negative index or a wrong argument.</td></tr><tr><th>Return type</th><td><a href="#character-script-interface"><em>CHARACTER_SCRIPT_INTERFACE</em></a> | <em>nil</em></td></tr></tbody></table>
<div class="api-crash"><p><strong>Crashes the game, or returns a broken object, for an index of num_items() or more: there is no upper bound check.</strong> Loop from 0 to num_items() - 1.</p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character_list:</span>num_items<span class="ignore-header api-args">()</span> {#character-list-script-interface-num-items}

<div class="api-body">
<p>Number of items in the list.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

## CHARACTER {#character-script-interface}

<p class="api-meta"><code>CHARACTER_SCRIPT_INTERFACE</code> · 83 methods · <a href="#top">back to index</a></p>

A character on the campaign map (general, agent or other), with its statistics, traits, family and position.

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>action_points_per_turn<span class="ignore-header api-args">()</span> {#character-script-interface-action-points-per-turn}

<div class="api-body">
<p>The character's action points per turn (movement range).</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>action_points_remaining_percent<span class="ignore-header api-args">()</span> {#character-script-interface-action-points-remaining-percent}

<div class="api-body">
<p>Meant to be the share of action points left, in percent; broken (see note).</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Only values near 0 or near 100; 0 when the character has no action points per turn.</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Broken: the division is done on whole numbers, so the result jumps between about 0 and about 100. Compute it yourself from action_points_per_turn() if you need a real percentage.</li><li>Which action point value the engine reads here is not fully known.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>age<span class="ignore-header api-args">()</span> {#character-script-interface-age}

<div class="api-body">
<p>The character's age.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>battles_fought<span class="ignore-header api-args">()</span> {#character-script-interface-battles-fought}

<div class="api-body">
<p>Number of battles the character has fought.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>battles_won<span class="ignore-header api-args">()</span> {#character-script-interface-battles-won}

<div class="api-body">
<p>Number of battles the character has won.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>body_guard_casulties<span class="ignore-header api-args">()</span> {#character-script-interface-body-guard-casulties}

<div class="api-body">
<p>Share of the character's bodyguard unit lost in the current pending battle.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>From 0 to 1 (not a percentage); 0 when the character is not in the pending battle or it has no results yet.</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>It does not check that the battle is still pending: it can read results left over from an earlier battle.</li><li>A bodyguard unit that started with 0 soldiers gives inf or NaN instead of a number.</li></ul></div>
<div class="api-crash"><p><strong>Can crash the game when the character does not lead a unit in the pending battle.</strong> Only call it for a character who does.</p></div>
<div class="api-crash"><p><strong>Can crash the game, or give a wrong value, for a character in a reinforcing army: it reads the wrong army's data.</strong></p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>character_type<span class="ignore-header api-args">(agent_type)</span> {#character-script-interface-character-type}

<div class="api-body">
<p>Whether the character is of the given agent type.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>agent_type</strong> (<em>string</em>) – Agent type key; exact, case-sensitive.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>It compares, it does not return the type. A wrong argument returns false without an error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>command_queue_index<span class="ignore-header api-args">()</span> {#character-script-interface-command-queue-index}

<div class="api-body">
<p>The character's index number, used to refer to it in campaign commands. Same as cqi().</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>cqi<span class="ignore-header api-args">()</span> {#character-script-interface-cqi}

<div class="api-body">
<p>The character's index number (command queue index), used to refer to it in campaign commands.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>defensive_ambush_battles_fought<span class="ignore-header api-args">()</span> {#character-script-interface-defensive-ambush-battles-fought}

<div class="api-body">
<p>Number of defensive ambush battles the character has fought.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>defensive_ambush_battles_won<span class="ignore-header api-args">()</span> {#character-script-interface-defensive-ambush-battles-won}

<div class="api-body">
<p>Number of defensive ambush battles the character has won.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>defensive_battles_fought<span class="ignore-header api-args">()</span> {#character-script-interface-defensive-battles-fought}

<div class="api-body">
<p>Number of defensive battles the character has fought.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>defensive_battles_won<span class="ignore-header api-args">()</span> {#character-script-interface-defensive-battles-won}

<div class="api-body">
<p>Number of defensive battles the character has won.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>defensive_naval_battles_fought<span class="ignore-header api-args">()</span> {#character-script-interface-defensive-naval-battles-fought}

<div class="api-body">
<p>Number of defensive naval battles the character has fought.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>defensive_naval_battles_won<span class="ignore-header api-args">()</span> {#character-script-interface-defensive-naval-battles-won}

<div class="api-body">
<p>Number of defensive naval battles the character has won.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>defensive_sieges_fought<span class="ignore-header api-args">()</span> {#character-script-interface-defensive-sieges-fought}

<div class="api-body">
<p>Number of defensive sieges the character has fought.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>defensive_sieges_won<span class="ignore-header api-args">()</span> {#character-script-interface-defensive-sieges-won}

<div class="api-body">
<p>Number of defensive sieges the character has won.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>display_position_x<span class="ignore-header api-args">()</span> {#character-script-interface-display-position-x}

<div class="api-body">
<p>X position on the campaign map where the character is drawn.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Decimal number.</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>display_position_y<span class="ignore-header api-args">()</span> {#character-script-interface-display-position-y}

<div class="api-body">
<p>Y position on the campaign map where the character is drawn.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Decimal number.</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>faction<span class="ignore-header api-args">()</span> {#character-script-interface-faction}

<div class="api-body">
<p>The faction the character belongs to.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#faction-script-interface"><em>FACTION_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Always returns a faction object, even if the character has no faction, so is_null_interface() cannot detect that case.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>family_member<span class="ignore-header api-args">()</span> {#character-script-interface-family-member}

<div class="api-body">
<p>The character's entry in the family tree.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#family-member-script-interface"><em>FAMILY_MEMBER_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Always returns a family member object, even if the character has none, so is_null_interface() cannot detect that case.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>father<span class="ignore-header api-args">()</span> {#character-script-interface-father}

<div class="api-body">
<p>The character's father.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#family-member-script-interface"><em>FAMILY_MEMBER_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>With no father the result is an empty object, not NULL_SCRIPT_INTERFACE, so is_null_interface() cannot detect it. Check has_father() first.</li><li>Unsafe on a character without family data: it is not checked first.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>forename<span class="ignore-header api-args">(db_key)</span> {#character-script-interface-forename}

<div class="api-body">
<p>Whether the character's first name is the given localisation key.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>db_key</strong> (<em>string</em>) – Localisation key of a first name; exact, case-sensitive.</td></tr><tr><th>Returns</th><td>false if the character has no first name.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>It compares, it does not return the name (use get_forename()). A wrong argument returns false without an error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>fought_in_battle<span class="ignore-header api-args">()</span> {#character-script-interface-fought-in-battle}

<div class="api-body">
<p>Whether the character's unit fought (in melee or with missiles) in the current pending battle.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>false when there is no pending battle, the character is not in it, or it has no results yet.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>garrison_residence<span class="ignore-header api-args">()</span> {#character-script-interface-garrison-residence}

<div class="api-body">
<p>The settlement or other garrisoned place the character is in.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>NULL_SCRIPT_INTERFACE when the character is not in a garrison residence.</td></tr><tr><th>Return type</th><td><a href="#garrison-residence-script-interface"><em>GARRISON_RESIDENCE_SCRIPT_INTERFACE</em></a> | <a href="#null-script-interface"><em>NULL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Check has_garrison_residence() or is_null_interface() before calling methods on the result.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>get_forename<span class="ignore-header api-args">()</span> {#character-script-interface-get-forename}

<div class="api-body">
<p>The localisation key of the character's first name.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>The key, not the displayed text; "" if the character has no first name.</td></tr><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>get_surname<span class="ignore-header api-args">()</span> {#character-script-interface-get-surname}

<div class="api-body">
<p>The localisation key of the character's family name.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>The key, not the displayed text; "" if the character has no family name.</td></tr><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>gravitas<span class="ignore-header api-args">()</span> {#character-script-interface-gravitas}

<div class="api-body">
<p>The character's political gravitas.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>has_ancillary<span class="ignore-header api-args">(ancillary_key)</span> {#character-script-interface-has-ancillary}

<div class="api-body">
<p>Whether the character has the given ancillary.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>ancillary_key</strong> (<em>string</em>) – Ancillary key (ancillaries table).</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Returns false, without an error, for an unknown key or a wrong argument.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>has_father<span class="ignore-header api-args">()</span> {#character-script-interface-has-father}

<div class="api-body">
<p>Whether the character has a father.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unsafe on a character without family data: it is not checked first.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>has_garrison_residence<span class="ignore-header api-args">()</span> {#character-script-interface-has-garrison-residence}

<div class="api-body">
<p>Whether the character is in a settlement or other garrisoned place.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>has_military_force<span class="ignore-header api-args">()</span> {#character-script-interface-has-military-force}

<div class="api-body">
<p>Whether the character commands an army or navy.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>has_mother<span class="ignore-header api-args">()</span> {#character-script-interface-has-mother}

<div class="api-body">
<p>Whether the character has a mother.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unsafe on a character without family data: it is not checked first.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>has_recruited_mercenaries<span class="ignore-header api-args">()</span> {#character-script-interface-has-recruited-mercenaries}

<div class="api-body">
<p>Whether the character has ever recruited mercenaries.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>has_region<span class="ignore-header api-args">()</span> {#character-script-interface-has-region}

<div class="api-body">
<p>Whether the character is in a region.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Always false while the campaign is still being set up.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>has_skill<span class="ignore-header api-args">(skill_key)</span> {#character-script-interface-has-skill}

<div class="api-body">
<p>Whether the given skill is among the character's active skills.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>skill_key</strong> (<em>string</em>) – Skill key; exact, case-sensitive.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument returns false without an error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>has_spouse<span class="ignore-header api-args">()</span> {#character-script-interface-has-spouse}

<div class="api-body">
<p>Whether the character is married.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unsafe on a character without family data: it is not checked first.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>has_trait<span class="ignore-header api-args">(trait_key)</span> {#character-script-interface-has-trait}

<div class="api-body">
<p>Whether the character has the given trait.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>trait_key</strong> (<em>string</em>) – Trait key.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Returns false, without an error, for an unknown key or a wrong argument.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>in_port<span class="ignore-header api-args">()</span> {#character-script-interface-in-port}

<div class="api-body">
<p>Whether the character is in a settlement or garrisoned place whose region has a port.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>It checks whether the region has a port, not whether the character is in the port itself.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>in_settlement<span class="ignore-header api-args">()</span> {#character-script-interface-in-settlement}

<div class="api-body">
<p>Whether the character is in a settlement.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>is_ambushing<span class="ignore-header api-args">()</span> {#character-script-interface-is-ambushing}

<div class="api-body">
<p>Whether the character is laying an ambush.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>is_besieging<span class="ignore-header api-args">()</span> {#character-script-interface-is-besieging}

<div class="api-body">
<p>Whether the character is laying siege.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>is_blockading<span class="ignore-header api-args">()</span> {#character-script-interface-is-blockading}

<div class="api-body">
<p>Whether the character is blockading.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>is_carrying_troops<span class="ignore-header api-args">()</span> {#character-script-interface-is-carrying-troops}

<div class="api-body">
<p>Whether the character's army or navy is carrying another army.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-crash"><p><strong>Crashes the game for a character without an army or navy (agents, characters not leading a force).</strong> Call it only when has_military_force() is true.</p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>is_deployed<span class="ignore-header api-args">()</span> {#character-script-interface-is-deployed}

<div class="api-body">
<p>Whether the character is deployed (meaning not documented by the engine).</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>is_embedded_in_military_force<span class="ignore-header api-args">()</span> {#character-script-interface-is-embedded-in-military-force}

<div class="api-body">
<p>Whether the character is carried inside a military force.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>is_faction_leader<span class="ignore-header api-args">()</span> {#character-script-interface-is-faction-leader}

<div class="api-body">
<p>Whether the character is the faction leader.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>is_heir<span class="ignore-header api-args">()</span> {#character-script-interface-is-heir}

<div class="api-body">
<p>Whether the character is the faction's heir.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>false for a character without family data.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>is_hidden<span class="ignore-header api-args">(faction_key)</span> {#character-script-interface-is-hidden}

<div class="api-body">
<p>Whether the given faction cannot see the character.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Key of the faction that is looking; "rebels" for the rebel faction.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Returns false ("not hidden"), without an error, for an unknown faction key or a wrong argument.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>is_male<span class="ignore-header api-args">()</span> {#character-script-interface-is-male}

<div class="api-body">
<p>Whether the character is male.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>is_minister<span class="ignore-header api-args">()</span> {#character-script-interface-is-minister}

<div class="api-body">
<p>Whether the character is of the minister type.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>is_null_interface<span class="ignore-header api-args">()</span> {#character-script-interface-is-null-interface}

<div class="api-body">
<p>Always false: only NULL_SCRIPT_INTERFACE answers true.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>is_politician<span class="ignore-header api-args">()</span> {#character-script-interface-is-politician}

<div class="api-body">
<p>Whether the character is a politician.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>is_seeking_wife<span class="ignore-header api-args">()</span> {#character-script-interface-is-seeking-wife}

<div class="api-body">
<p>Whether the character is looking for a wife.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unsafe on a character without family data: it is not checked first.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>logical_position_x<span class="ignore-header api-args">()</span> {#character-script-interface-logical-position-x}

<div class="api-body">
<p>X of the character's logical position on the campaign map (whole number). display_position_x() gives where it is drawn.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>logical_position_y<span class="ignore-header api-args">()</span> {#character-script-interface-logical-position-y}

<div class="api-body">
<p>Y of the character's logical position on the campaign map (whole number). display_position_y() gives where it is drawn.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>loyalty<span class="ignore-header api-args">()</span> {#character-script-interface-loyalty}

<div class="api-body">
<p>The character's loyalty.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>military_force<span class="ignore-header api-args">()</span> {#character-script-interface-military-force}

<div class="api-body">
<p>The army or navy the character commands.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>NULL_SCRIPT_INTERFACE when the character commands no force.</td></tr><tr><th>Return type</th><td><a href="#military-force-script-interface"><em>MILITARY_FORCE_SCRIPT_INTERFACE</em></a> | <a href="#null-script-interface"><em>NULL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Check has_military_force() or is_null_interface() before calling methods on the result.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>model<span class="ignore-header api-args">()</span> {#character-script-interface-model}

<div class="api-body">
<p>The campaign model.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#model-script-interface"><em>MODEL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>mother<span class="ignore-header api-args">()</span> {#character-script-interface-mother}

<div class="api-body">
<p>The character's mother.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#family-member-script-interface"><em>FAMILY_MEMBER_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>With no mother the result is an empty object, not NULL_SCRIPT_INTERFACE, so is_null_interface() cannot detect it. Check has_mother() first.</li><li>Unsafe on a character without family data: it is not checked first.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>number_of_traits<span class="ignore-header api-args">()</span> {#character-script-interface-number-of-traits}

<div class="api-body">
<p>Number of traits the character has.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>offensive_ambush_battles_fought<span class="ignore-header api-args">()</span> {#character-script-interface-offensive-ambush-battles-fought}

<div class="api-body">
<p>Number of offensive ambush battles the character has fought.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>offensive_ambush_battles_won<span class="ignore-header api-args">()</span> {#character-script-interface-offensive-ambush-battles-won}

<div class="api-body">
<p>Number of offensive ambush battles the character has won.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>offensive_battles_fought<span class="ignore-header api-args">()</span> {#character-script-interface-offensive-battles-fought}

<div class="api-body">
<p>Number of offensive battles the character has fought.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>offensive_battles_won<span class="ignore-header api-args">()</span> {#character-script-interface-offensive-battles-won}

<div class="api-body">
<p>Number of offensive battles the character has won.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>offensive_naval_battles_fought<span class="ignore-header api-args">()</span> {#character-script-interface-offensive-naval-battles-fought}

<div class="api-body">
<p>Number of offensive naval battles the character has fought.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>offensive_naval_battles_won<span class="ignore-header api-args">()</span> {#character-script-interface-offensive-naval-battles-won}

<div class="api-body">
<p>Number of offensive naval battles the character has won.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>offensive_sieges_fought<span class="ignore-header api-args">()</span> {#character-script-interface-offensive-sieges-fought}

<div class="api-body">
<p>Number of offensive sieges the character has fought.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>offensive_sieges_won<span class="ignore-header api-args">()</span> {#character-script-interface-offensive-sieges-won}

<div class="api-body">
<p>Number of offensive sieges the character has won.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>percentage_of_own_alliance_killed<span class="ignore-header api-args">()</span> {#character-script-interface-percentage-of-own-alliance-killed}

<div class="api-body">
<p>Meant to be the share of soldiers the character's side lost in the current pending battle, in percent; broken (see note).</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>0 when there are no results or the character is not in the battle.</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Broken: the division is done on whole numbers, so the result is 100 if the side lost any soldier and 0 if it lost none.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>performed_action_this_turn<span class="ignore-header api-args">()</span> {#character-script-interface-performed-action-this-turn}

<div class="api-body">
<p>Whether the character has performed an action this turn.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>rank<span class="ignore-header api-args">()</span> {#character-script-interface-rank}

<div class="api-body">
<p>The character's rank (stars).</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>region<span class="ignore-header api-args">()</span> {#character-script-interface-region}

<div class="api-body">
<p>The region the character is in.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>NULL_SCRIPT_INTERFACE when the character is not in a region.</td></tr><tr><th>Return type</th><td><a href="#region-script-interface"><em>REGION_SCRIPT_INTERFACE</em></a> | <a href="#null-script-interface"><em>NULL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Check has_region() or is_null_interface() before calling methods on the result.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>routed_in_battle<span class="ignore-header api-args">()</span> {#character-script-interface-routed-in-battle}

<div class="api-body">
<p>Whether the character's unit routed in the current pending battle.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>false when the character is not in the pending battle or it has no results yet.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>It does not check that the battle is still pending: it can read results left over from an earlier battle.</li></ul></div>
<div class="api-crash"><p><strong>Can crash the game, or give a wrong value, for a character in a reinforcing army: it reads the wrong army's data.</strong></p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>spouse<span class="ignore-header api-args">()</span> {#character-script-interface-spouse}

<div class="api-body">
<p>The character's husband or wife.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#family-member-script-interface"><em>FAMILY_MEMBER_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>With no spouse the result is an empty object, not NULL_SCRIPT_INTERFACE, so is_null_interface() cannot detect it. Check has_spouse() first.</li><li>Unsafe on a character without family data: it is not checked first.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>surname<span class="ignore-header api-args">(db_key)</span> {#character-script-interface-surname}

<div class="api-body">
<p>Whether the character's family name is the given localisation key.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>db_key</strong> (<em>string</em>) – Localisation key of a family name; exact, case-sensitive.</td></tr><tr><th>Returns</th><td>false if the character has no family name.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>It compares, it does not return the name (use get_surname()). A wrong argument returns false without an error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>trait_level<span class="ignore-header api-args">(trait_key)</span> {#character-script-interface-trait-level}

<div class="api-body">
<p>The level of the given trait on the character.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>trait_key</strong> (<em>string</em>) – Trait key.</td></tr><tr><th>Returns</th><td>-1 if the character does not have the trait, the key is unknown, or the argument is wrong.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument returns -1 without an error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>trait_points<span class="ignore-header api-args">(trait_key)</span> {#character-script-interface-trait-points}

<div class="api-body">
<p>The points the character has in the given trait.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>trait_key</strong> (<em>string</em>) – Trait key.</td></tr><tr><th>Returns</th><td>0 if the character does not have the trait or the key is unknown.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument returns 0 without an error. 0 cannot tell a missing trait from one with 0 points.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>turns_at_sea<span class="ignore-header api-args">()</span> {#character-script-interface-turns-at-sea}

<div class="api-body">
<p>Number of turns the character has been at sea.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>turns_in_enemy_regions<span class="ignore-header api-args">()</span> {#character-script-interface-turns-in-enemy-regions}

<div class="api-body">
<p>Number of turns the character has been in enemy territory.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>turns_in_own_regions<span class="ignore-header api-args">()</span> {#character-script-interface-turns-in-own-regions}

<div class="api-body">
<p>Number of turns the character has been in its own territory.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>turns_without_wife<span class="ignore-header api-args">()</span> {#character-script-interface-turns-without-wife}

<div class="api-body">
<p>Number of turns the character has been without a wife.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unsafe on a character without family data: it is not checked first.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">character:</span>won_battle<span class="ignore-header api-args">()</span> {#character-script-interface-won-battle}

<div class="api-body">
<p>Whether the character is on the winning side of the current pending battle.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>false when there is no pending battle or it is already complete.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Becomes false once the battle is complete, so read it while the battle is still pending.</li></ul></div>
</div>

</div>

## ESTATE {#estate-script-interface}

<p class="api-meta"><code>ESTATE_SCRIPT_INTERFACE</code> · 4 methods · <a href="#top">back to index</a></p>

An estate that can be given to a character. Passed by the CharacterAssignedEstate and CharacterStrippedOfEstate events.

<div class="api-method">

### <span class="ignore-header api-recv">estate:</span>estate_record_key<span class="ignore-header api-args">()</span> {#estate-script-interface-estate-record-key}

<div class="api-body">
<p>The key of the estate.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Estate key (estates table).</td></tr><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">estate:</span>is_null_interface<span class="ignore-header api-args">()</span> {#estate-script-interface-is-null-interface}

<div class="api-body">
<p>Whether this is a null object.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">estate:</span>owner<span class="ignore-header api-args">()</span> {#estate-script-interface-owner}

<div class="api-body">
<p>The character who holds the estate.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#character-script-interface"><em>CHARACTER_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">estate:</span>region<span class="ignore-header api-args">()</span> {#estate-script-interface-region}

<div class="api-body">
<p>The region the estate is in.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#region-script-interface"><em>REGION_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

## FACTION_LIST {#faction-list-script-interface}

<p class="api-meta"><code>FACTION_LIST_SCRIPT_INTERFACE</code> · 3 methods · <a href="#top">back to index</a></p>

A list of factions (FACTION_SCRIPT_INTERFACE). Iterate with num_items() and item_at(0 .. num_items() - 1).

<div class="api-method">

### <span class="ignore-header api-recv">faction_list:</span>is_empty<span class="ignore-header api-args">()</span> {#faction-list-script-interface-is-empty}

<div class="api-body">
<p>Whether the list has no items.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction_list:</span>item_at<span class="ignore-header api-args">(index)</span> {#faction-list-script-interface-item-at}

<div class="api-body">
<p>The item at a 0-based index.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>index</strong> (<em>integer</em>) – From 0 to num_items() - 1.</td></tr><tr><th>Returns</th><td>nil for a negative index or a wrong argument.</td></tr><tr><th>Return type</th><td><a href="#faction-script-interface"><em>FACTION_SCRIPT_INTERFACE</em></a> | <em>nil</em></td></tr></tbody></table>
<div class="api-crash"><p><strong>Crashes the game, or returns a broken object, for an index of num_items() or more: there is no upper bound check.</strong> Loop from 0 to num_items() - 1.</p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction_list:</span>num_items<span class="ignore-header api-args">()</span> {#faction-list-script-interface-num-items}

<div class="api-body">
<p>Number of items in the list.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

## FACTION {#faction-script-interface}

<p class="api-meta"><code>FACTION_SCRIPT_INTERFACE</code> · 50 methods · <a href="#top">back to index</a></p>

A faction on the campaign map: its identity, diplomacy, economy, trade, technology, and its characters, armies and regions.

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>allied_with<span class="ignore-header api-args">(faction)</span> {#faction-script-interface-allied-with}

<div class="api-body">
<p>Whether this faction is in a defensive or military alliance with another faction.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction</strong> (<a href="#faction-script-interface"><em>FACTION_SCRIPT_INTERFACE</em></a>) – The other faction (a faction object, not a key).</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Takes a faction object, not a faction key: passing a key string returns false without an error.</li><li>Passing another kind of object (e.g. a character) raises a Lua error.</li><li>Always false when either faction is the rebel faction, or when both are the same faction.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>ancillary_exists<span class="ignore-header api-args">(ancillary)</span> {#faction-script-interface-ancillary-exists}

<div class="api-body">
<p>Whether the given ancillary already exists for this faction (used for unique ancillaries).</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>ancillary</strong> (<em>string</em>) – Ancillary key.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument does not raise an error; the check runs with an empty key.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>at_war<span class="ignore-header api-args">()</span> {#faction-script-interface-at-war}

<div class="api-body">
<p>Whether the faction is at war with any faction.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Always false for the rebel faction.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>at_war_with<span class="ignore-header api-args">(faction)</span> {#faction-script-interface-at-war-with}

<div class="api-body">
<p>Whether this faction is at war with another faction.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction</strong> (<a href="#faction-script-interface"><em>FACTION_SCRIPT_INTERFACE</em></a>) – The other faction (a faction object, not a key).</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Takes a faction object, not a faction key: passing a key string returns false without an error.</li><li>Passing another kind of object (e.g. a character) raises a Lua error.</li><li>Always false when either faction is the rebel faction, or when both are the same faction.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>character_list<span class="ignore-header api-args">()</span> {#faction-script-interface-character-list}

<div class="api-body">
<p>All characters of the faction.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Every character of the faction.</td></tr><tr><th>Return type</th><td><a href="#character-list-script-interface"><em>CHARACTER_LIST_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>command_queue_index<span class="ignore-header api-args">()</span> {#faction-script-interface-command-queue-index}

<div class="api-body">
<p>The faction's index number, used to refer to it in campaign commands.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>culture<span class="ignore-header api-args">()</span> {#faction-script-interface-culture}

<div class="api-body">
<p>The faction's culture key.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Culture key; "rebels" for the rebel faction.</td></tr><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>ended_war_this_turn<span class="ignore-header api-args">()</span> {#faction-script-interface-ended-war-this-turn}

<div class="api-body">
<p>Whether the faction ended a war this turn.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>faction_leader<span class="ignore-header api-args">()</span> {#faction-script-interface-faction-leader}

<div class="api-body">
<p>The faction leader.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>NULL_SCRIPT_INTERFACE for the rebel faction or a faction without a leader.</td></tr><tr><th>Return type</th><td><a href="#character-script-interface"><em>CHARACTER_SCRIPT_INTERFACE</em></a> | <a href="#null-script-interface"><em>NULL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Check has_faction_leader() or is_null_interface() before calling character methods on the result.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>factions_at_war_with<span class="ignore-header api-args">()</span> {#faction-script-interface-factions-at-war-with}

<div class="api-body">
<p>The factions this faction is at war with.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#faction-list-script-interface"><em>FACTION_LIST_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-crash"><p><strong>Crashes the game when called on the rebel faction.</strong></p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>factions_trading_with<span class="ignore-header api-args">()</span> {#faction-script-interface-factions-trading-with}

<div class="api-body">
<p>The factions this faction trades with.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#faction-list-script-interface"><em>FACTION_LIST_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-crash"><p><strong>Crashes the game when called on the rebel faction.</strong></p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>has_effect_bundle<span class="ignore-header api-args">(effect_bundle_key)</span> {#faction-script-interface-has-effect-bundle}

<div class="api-body">
<p>Whether an effect bundle is active on the faction.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>effect_bundle_key</strong> (<em>string</em>) – Effect bundle key (effect_bundles table).</td></tr><tr><th>Returns</th><td>false for an unknown key.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>has_faction_leader<span class="ignore-header api-args">()</span> {#faction-script-interface-has-faction-leader}

<div class="api-body">
<p>Whether the faction has a leader.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Always false for the rebel faction.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>has_food_shortage<span class="ignore-header api-args">()</span> {#faction-script-interface-has-food-shortage}

<div class="api-body">
<p>Whether the faction eats more food than it produces.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>has_home_region<span class="ignore-header api-args">()</span> {#faction-script-interface-has-home-region}

<div class="api-body">
<p>Whether the faction has a home region (capital).</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>has_technology<span class="ignore-header api-args">(tech_key)</span> {#faction-script-interface-has-technology}

<div class="api-body">
<p>Whether the faction has researched the given technology.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>tech_key</strong> (<em>string</em>) – Technology key (technologies table).</td></tr><tr><th>Returns</th><td>true only if the technology is fully researched.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Returns false, without an error, for an unknown key, a wrong argument, and for the rebel faction.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>home_region<span class="ignore-header api-args">()</span> {#faction-script-interface-home-region}

<div class="api-body">
<p>The faction's home region (capital).</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>NULL_SCRIPT_INTERFACE if the faction has no home region (e.g. a horde).</td></tr><tr><th>Return type</th><td><a href="#region-script-interface"><em>REGION_SCRIPT_INTERFACE</em></a> | <a href="#null-script-interface"><em>NULL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Check has_home_region() or is_null_interface() before using the result.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>imperium_level<span class="ignore-header api-args">()</span> {#faction-script-interface-imperium-level}

<div class="api-body">
<p>The faction's imperium level.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>is_dead<span class="ignore-header api-args">()</span> {#faction-script-interface-is-dead}

<div class="api-body">
<p>Whether the faction has been destroyed.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>is_horde<span class="ignore-header api-args">()</span> {#faction-script-interface-is-horde}

<div class="api-body">
<p>Whether the faction is a horde.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>is_human<span class="ignore-header api-args">()</span> {#faction-script-interface-is-human}

<div class="api-body">
<p>Whether the faction is played by a human.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>is_null_interface<span class="ignore-header api-args">()</span> {#faction-script-interface-is-null-interface}

<div class="api-body">
<p>Always false: only NULL_SCRIPT_INTERFACE answers true.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>is_trading_with<span class="ignore-header api-args">(faction)</span> {#faction-script-interface-is-trading-with}

<div class="api-body">
<p>Whether this faction has trade rights with another faction.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction</strong> (<a href="#faction-script-interface"><em>FACTION_SCRIPT_INTERFACE</em></a>) – The other faction (a faction object, not a key).</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Takes a faction object, not a faction key: passing a key string returns false without an error.</li><li>Passing another kind of object (e.g. a character) raises a Lua error.</li><li>Always false when either faction is the rebel faction, or when both are the same faction.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>is_vassal_of<span class="ignore-header api-args">(faction)</span> {#faction-script-interface-is-vassal-of}

<div class="api-body">
<p>Whether the faction is a vassal of another faction.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction</strong> (<a href="#faction-script-interface"><em>FACTION_SCRIPT_INTERFACE</em></a>) – The possible overlord: a faction object, not a key.</td></tr><tr><th>Returns</th><td>false for the rebels, for the faction itself and for a wrong argument.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>losing_money<span class="ignore-header api-args">()</span> {#faction-script-interface-losing-money}

<div class="api-body">
<p>Whether the faction spent more than it earned, according to the latest turn in its economy history.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Compares regular income with regular spending; one-off income and spending are not counted.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>mercenary_pool<span class="ignore-header api-args">()</span> {#faction-script-interface-mercenary-pool}

<div class="api-body">
<p>The mercenary units available to the faction.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>A list that counts from 1. Each item is a table with unit_key, unit_count and chance.</td></tr><tr><th>Return type</th><td><em>table</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>military_force_list<span class="ignore-header api-args">()</span> {#faction-script-interface-military-force-list}

<div class="api-body">
<p>All armies and navies of the faction.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#military-force-list-script-interface"><em>MILITARY_FORCE_LIST_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>model<span class="ignore-header api-args">()</span> {#faction-script-interface-model}

<div class="api-body">
<p>The campaign model.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#model-script-interface"><em>MODEL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>name<span class="ignore-header api-args">()</span> {#faction-script-interface-name}

<div class="api-body">
<p>The faction's key.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Faction key (factions table).</td></tr><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>num_allies<span class="ignore-header api-args">()</span> {#faction-script-interface-num-allies}

<div class="api-body">
<p>Number of factions this faction is in a defensive or military alliance with.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>0 for the rebel faction.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>num_generals<span class="ignore-header api-args">()</span> {#faction-script-interface-num-generals}

<div class="api-body">
<p>Number of the faction's generals.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Counts characters whose agent type is a general.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>region_list<span class="ignore-header api-args">()</span> {#faction-script-interface-region-list}

<div class="api-body">
<p>All regions owned by the faction.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#region-list-script-interface"><em>REGION_LIST_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>research_queue_idle<span class="ignore-header api-args">()</span> {#faction-script-interface-research-queue-idle}

<div class="api-body">
<p>Whether the faction is researching nothing while some technology is available to research.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-crash"><p><strong>Crashes the game when called on the rebel faction (it has no technology manager).</strong> Skip factions whose name() is "rebels".</p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>sea_trade_route_raided<span class="ignore-header api-args">()</span> {#faction-script-interface-sea-trade-route-raided}

<div class="api-body">
<p>Does nothing: always returns false.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Cannot be used to detect raided sea trade routes.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>started_war_this_turn<span class="ignore-header api-args">()</span> {#faction-script-interface-started-war-this-turn}

<div class="api-body">
<p>Whether the faction started a war this turn.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>state_religion<span class="ignore-header api-args">()</span> {#faction-script-interface-state-religion}

<div class="api-body">
<p>The faction's state religion key.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Religion key, or "" if the faction has no state religion.</td></tr><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>state_religion_percentage<span class="ignore-header api-args">()</span> {#faction-script-interface-state-religion-percentage}

<div class="api-body">
<p>How widespread the faction's state religion currently is.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>0 if the faction has no state religion.</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>subculture<span class="ignore-header api-args">()</span> {#faction-script-interface-subculture}

<div class="api-body">
<p>The faction's subculture key.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Subculture key; "rebels" for the rebel faction.</td></tr><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>tax_category<span class="ignore-header api-args">()</span> {#faction-script-interface-tax-category}

<div class="api-body">
<p>The faction's tax setting.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>A higher number means higher taxes.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>tax_level<span class="ignore-header api-args">()</span> {#faction-script-interface-tax-level}

<div class="api-body">
<p>The faction's average tax rate over its provinces.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Whole number; 0 for the rebel faction or a faction without provinces.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Tax-exempt provinces count as 0% in the average, so they pull it down.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>total_food<span class="ignore-header api-args">()</span> {#faction-script-interface-total-food}

<div class="api-body">
<p>Food the faction produces minus the food it eats.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Negative when there is a shortage.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>trade_resource_exists<span class="ignore-header api-args">(resource_key)</span> {#faction-script-interface-trade-resource-exists}

<div class="api-body">
<p>Whether the faction has a trade resource, by producing it or importing it over an international trade route.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>resource_key</strong> (<em>string</em>) – Resource key (resources table).</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument does not raise an error; the check runs with an empty key.</li><li>The key is not checked: an unknown key may give a wrong answer (not confirmed in game).</li><li>A trade route whose starting region has no owner is not handled; the result in that case is not confirmed in game.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>trade_route_limit_reached<span class="ignore-header api-args">()</span> {#faction-script-interface-trade-route-limit-reached}

<div class="api-body">
<p>Whether the faction has no possible new trade partner.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>false if at least one faction (not rebels) is at peace with it, has no trade agreement with it yet, and can be reached by a trade route; true otherwise.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Despite the name, it does not check a trade route limit; it only looks for a possible new partner.</li></ul></div>
<div class="api-crash"><p><strong>Crashes the game when called on the rebel faction (it has no diplomacy manager).</strong> Skip factions whose name() is "rebels".</p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>trade_ship_not_in_trade_node<span class="ignore-header api-args">()</span> {#faction-script-interface-trade-ship-not-in-trade-node}

<div class="api-body">
<p>Whether the faction has an army or fleet that can trade but is not at a trade node.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>trade_value<span class="ignore-header api-args">()</span> {#faction-script-interface-trade-value}

<div class="api-body">
<p>Total current value of the faction's international trade routes.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>A route counts as 0 while a region on it is under siege or one of its ports is blockaded. 0 if the faction has no routes.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>trade_value_percent<span class="ignore-header api-args">()</span> {#faction-script-interface-trade-value-percent}

<div class="api-body">
<p>Share (in %) of the faction's trade value that comes from routes starting in its own regions.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Raids, sieges and blockades are ignored. 0 if the faction has no routes.</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>treasury<span class="ignore-header api-args">()</span> {#faction-script-interface-treasury}

<div class="api-body">
<p>Money in the faction's treasury.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>treasury_percent<span class="ignore-header api-args">()</span> {#faction-script-interface-treasury-percent}

<div class="api-body">
<p>The faction's treasury as a percentage of all factions' money combined.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>unused_international_trade_route<span class="ignore-header api-args">()</span> {#faction-script-interface-unused-international-trade-route}

<div class="api-body">
<p>Whether the faction has a possible new trade partner. The opposite of trade_route_limit_reached().</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>true if at least one faction (not rebels) is at peace with it, has no trade agreement with it yet, and can be reached by a trade route.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-crash"><p><strong>Crashes the game when called on the rebel faction (it has no diplomacy manager).</strong> Skip factions whose name() is "rebels".</p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">faction:</span>upkeep_expenditure_percent<span class="ignore-header api-args">()</span> {#faction-script-interface-upkeep-expenditure-percent}

<div class="api-body">
<p>Army and navy upkeep as a share of all spending, from the latest turn in the economy history.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>0 if there was no spending.</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Broken: the division is done on whole numbers, so the result is 0 unless upkeep is all of the spending (then 100). Do not use it as a percentage.</li></ul></div>
</div>

</div>

## FAMILY_MEMBER {#family-member-script-interface}

<p class="api-meta"><code>FAMILY_MEMBER_SCRIPT_INTERFACE</code> · 7 methods · <a href="#top">back to index</a></p>

A member of a faction's family tree, with links to the parents.

<div class="api-method">

### <span class="ignore-header api-recv">family_member:</span>come_of_age<span class="ignore-header api-args">()</span> {#family-member-script-interface-come-of-age}

<div class="api-body">
<p>Whether the family member has come of age.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">family_member:</span>father<span class="ignore-header api-args">()</span> {#family-member-script-interface-father}

<div class="api-body">
<p>The family member's father.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#family-member-script-interface"><em>FAMILY_MEMBER_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>With no father the result is an empty object, not NULL_SCRIPT_INTERFACE, and its methods are unsafe to call. Check has_father() first.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">family_member:</span>has_father<span class="ignore-header api-args">()</span> {#family-member-script-interface-has-father}

<div class="api-body">
<p>Whether the family member has a father.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">family_member:</span>has_mother<span class="ignore-header api-args">()</span> {#family-member-script-interface-has-mother}

<div class="api-body">
<p>Whether the family member has a mother.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">family_member:</span>has_trait<span class="ignore-header api-args">(trait_key)</span> {#family-member-script-interface-has-trait}

<div class="api-body">
<p>Whether the family member has the given trait.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>trait_key</strong> (<em>string</em>) – Trait key.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Returns false, without an error, for an unknown key or a wrong argument.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">family_member:</span>is_null_interface<span class="ignore-header api-args">()</span> {#family-member-script-interface-is-null-interface}

<div class="api-body">
<p>Always false: only NULL_SCRIPT_INTERFACE answers true.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">family_member:</span>mother<span class="ignore-header api-args">()</span> {#family-member-script-interface-mother}

<div class="api-body">
<p>The family member's mother.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#family-member-script-interface"><em>FAMILY_MEMBER_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>With no mother the result is an empty object, not NULL_SCRIPT_INTERFACE, and its methods are unsafe to call. Check has_mother() first.</li></ul></div>
</div>

</div>

## GAME {#game}

<p class="api-meta"><code>GAME</code> · 203 methods · <a href="#top">back to index</a></p>

The campaign scripting interface (scripting.game_interface): commands and queries for the whole campaign.

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>add_agent_experience<span class="ignore-header api-args">(character_lookup, points)</span> {#game-add-agent-experience}

<div class="api-body">
<p>Adds agent experience points to a character. Applied at once.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character_lookup</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.<br><strong>points</strong> (<em>integer</em>) – Agent experience points to add.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>If no character matches the lookup string, nothing happens and no error is raised.</li><li>A character who commands a unit gets nothing unless they are a general.</li><li>A character commanding a garrison, rebel, pirate or transport force gets nothing unless they govern a province.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>add_attack_of_opportunity_overrides<span class="ignore-header api-args">(character_lookup, attack)</span> {#game-add-attack-of-opportunity-overrides}

<div class="api-body">
<p>Adds an attack-of-opportunity override for a character.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character_lookup</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.<br><strong>attack</strong> (<em>boolean</em>) – The override's attack setting.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>If no character matches the lookup string, nothing happens and no error is raised.</li><li>Each call appends a new override; this function does not replace an earlier one for the same character.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>add_building_model_override<span class="ignore-header api-args">(slot_key, building_key, model)</span> {#game-add-building-model-override}

<div class="api-body">
<p>Shows a building in a slot with a different 3D model.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>slot_key</strong> (<em>string</em>) – Region slot key, searched in every region.<br><strong>building_key</strong> (<em>string</em>) – Building key (building_levels table).<br><strong>model</strong> (<em>string</em>) – Path of the model to show.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The override is added even when the slot or building key is unknown; it then has no effect. Check the keys first.</li><li>If several regions have a slot with this key, the last one found is used.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>add_circle_area_trigger<span class="ignore-header api-args">(x, y, radius, name, filter_string, trigger_on_enter, trigger_on_exit, trigger_once_only)</span> {#game-add-circle-area-trigger}

<div class="api-body">
<p>Adds a named circular area trigger. It fires AreaEntered and AreaExited when characters enter or leave the circle, with the trigger name in context.string.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>x</strong> (<em>number</em>) – Centre x.<br><strong>y</strong> (<em>number</em>) – Centre y.<br><strong>radius</strong> (<em>number</em>) – Radius; 0 or less becomes 0.01.<br><strong>name</strong> (<em>string</em>) – Trigger name.<br><strong>filter_string</strong> (<em>string</em>) – Filter for which characters count.<br><strong>trigger_on_enter</strong> (<em>boolean</em>) – Fire when a character enters.<br><strong>trigger_on_exit</strong> (<em>boolean</em>) – Fire when a character leaves.<br><strong>trigger_once_only</strong> (<em>boolean</em>) – Fire only once.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>All 8 arguments are required. A missing or wrong argument logs a Lua error, but the trigger is still added with wrong values.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>add_custom_battlefield<span class="ignore-header api-args">(id, x, y, radius, dump_campaign, loading_screen_override, script_path_override, battle_path, human_alliance, launch_battle_immediately, is_land_battle)</span> {#game-add-custom-battlefield}

<div class="api-body">
<p>Makes campaign battles fought inside a circle around (x, y) use your script, loading screen or battle.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>id</strong> (<em>string</em>) – Id, used to remove it later.<br><strong>x</strong> (<em>number</em>) – Centre x on the campaign map, as display_position_x() gives it.<br><strong>y</strong> (<em>number</em>) – Centre y, as display_position_y() gives it.<br><strong>radius</strong> (<em>number</em>) – Radius.<br><strong>dump_campaign</strong> (<em>boolean</em>)<br><strong>loading_screen_override</strong> (<em>string</em>) – Loading screen to show. "" keeps the normal one.<br><strong>script_path_override</strong> (<em>string</em>) – Lua file to run in the battle. "" for none.<br><strong>battle_path</strong> (<em>string</em>) – Path of the battle to use.<br><strong>human_alliance</strong> (<em>integer</em>)<br><strong>launch_battle_immediately</strong> (<em>boolean</em>)<br><strong>is_land_battle</strong> (<em>boolean</em>)</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>If several entries cover the same place, the one added first is used.</li><li>Entries are stored in the save game. Adding the same id twice keeps both, so call remove_custom_battlefield() first.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>add_development_points_to_region<span class="ignore-header api-args">(region_key, num_points)</span> {#game-add-development-points-to-region}

<div class="api-body">
<p>Adds development points to the province of a region. Applied at once.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>region_key</strong> (<em>string</em>) – Region key (regions table).<br><strong>num_points</strong> (<em>integer</em>) – Points to add.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown region key: nothing happens.</li><li>Not checked that the region's owner has a province manager; the result in that case is not confirmed in game.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>add_event_restricted_building_record<span class="ignore-header api-args">(building_key)</span> {#game-add-event-restricted-building-record}

<div class="api-body">
<p>Blocks a building for all factions until the restriction is lifted. Calling it again for the same key updates the entry.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>building_key</strong> (<em>string</em>) – Building key (building_levels table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The key is not checked: an unknown key is stored and has no effect.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>add_event_restricted_building_record_for_faction<span class="ignore-header api-args">(building_key, faction_key)</span> {#game-add-event-restricted-building-record-for-faction}

<div class="api-body">
<p>Blocks a building for one faction until the restriction is lifted. Calling it again for the same key updates the entry.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>building_key</strong> (<em>string</em>) – Building key (building_levels table).<br><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Neither key is checked: unknown keys are stored and have no effect.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>add_event_restricted_unit_record<span class="ignore-header api-args">(unit_key)</span> {#game-add-event-restricted-unit-record}

<div class="api-body">
<p>Blocks a unit from recruitment for all factions until the restriction is lifted.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>unit_key</strong> (<em>string</em>) – Unit key (main_units table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The key is not checked: an unknown key is stored and has no effect.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>add_event_restricted_unit_record_for_faction<span class="ignore-header api-args">(unit_key, faction_key)</span> {#game-add-event-restricted-unit-record-for-faction}

<div class="api-body">
<p>Blocks a unit from recruitment for one faction until the restriction is lifted.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>unit_key</strong> (<em>string</em>) – Unit key (main_units table).<br><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Neither key is checked: unknown keys are stored and have no effect.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>add_exclusion_zone<span class="ignore-header api-args">(left, top, right, bottom, exclude_armies, exclude_navies, exclude_agents, faction_key)</span> {#game-add-exclusion-zone}

<div class="api-body">
<p>Adds a rectangle that the AI's armies, navies and/or agents are told to stay out of, optionally for one faction only.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>left</strong> (<em>number</em>) – Minimum x.<br><strong>top</strong> (<em>number</em>) – Maximum y.<br><strong>right</strong> (<em>number</em>) – Maximum x.<br><strong>bottom</strong> (<em>number</em>) – Minimum y.<br><strong>exclude_armies</strong> (<em>boolean</em>) – Keep armies out.<br><strong>exclude_navies</strong> (<em>boolean</em>) – Keep navies out.<br><strong>exclude_agents</strong> (<em>boolean</em>) – Keep agents out.<br><strong>faction_key</strong> (<em>string</em>) – Faction the zone applies to; pass false or nil for all factions.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Always pass 8 arguments: with only 7 the arguments shift and exclude_agents is lost. Pass false or nil as the 8th argument for all factions.</li><li>Unknown faction key: the zone is added for no faction.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>add_location_trigger<span class="ignore-header api-args">(x, y, radius, faction_key)</span> {#game-add-location-trigger}

<div class="api-body">
<p>Adds a location trigger for a faction. It fires the LocationEntered event.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>x</strong> (<em>number</em>) – Ignored (see note).<br><strong>y</strong> (<em>number</em>) – Ignored (see note).<br><strong>radius</strong> (<em>number</em>) – Radius.<br><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>x and y are ignored: the trigger is placed at 0, 0. Do not rely on it firing at (x, y).</li><li>Unknown faction key: the trigger is still added, with no faction.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>add_marker<span class="ignore-header api-args">(id, model, x, y, z)</span> {#game-add-marker}

<div class="api-body">
<p>Shows a marker (ping) on the campaign map.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>id</strong> (<em>string</em>) – Marker id, used to remove it.<br><strong>model</strong> (<em>string</em>) – Ignored.<br><strong>x</strong> (<em>number</em>) – X position.<br><strong>y</strong> (<em>number</em>) – Y position (see note).<br><strong>z</strong> (<em>number</em>) – Z position (see note).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>model is ignored.</li><li>y and z are swapped inside the game: the y argument is used as z, and z as y.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>add_outline_area_trigger<span class="ignore-header api-args">(name, filter_string, trigger_on_enter, trigger_on_exit, trigger_once_only, ...)</span> {#game-add-outline-area-trigger}

<div class="api-body">
<p>Adds a named area trigger with a polygon outline, given as {x, y} point tables after the fixed arguments. It fires AreaEntered and AreaExited, with the trigger name in context.string.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>name</strong> (<em>string</em>) – Trigger name.<br><strong>filter_string</strong> (<em>string</em>) – Filter for which characters count.<br><strong>trigger_on_enter</strong> (<em>boolean</em>) – Fire when a character enters.<br><strong>trigger_on_exit</strong> (<em>boolean</em>) – Fire when a character leaves.<br><strong>trigger_once_only</strong> (<em>boolean</em>) – Fire only once.<br><strong>...</strong> (<em>table</em>) – Any number of point tables {x, y}.<br>5 fixed arguments, then any number of point tables.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The points are used in reverse order.</li><li>A point without a number at [1] or [2] uses 0 for it.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>add_prestige<span class="ignore-header api-args">(faction_key, prestige_type_key, value)</span> {#game-add-prestige}

<div class="api-body">
<p>Adds prestige of a given type to a faction. Applied at once.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>prestige_type_key</strong> (<em>string</em>) – One of PRESTIGE_TYPE_MILITARY, PRESTIGE_TYPE_NAVAL, PRESTIGE_TYPE_ENLIGHTENMENT, PRESTIGE_TYPE_ECONOMIC, PRESTIGE_TYPE_BONUS.<br><strong>value</strong> (<em>integer</em>) – Amount to add.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown faction key: nothing happens.</li><li>A misspelled or unknown type does not fail: the prestige is added as PRESTIGE_TYPE_REGIONS instead.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>add_restricted_building_level_record<span class="ignore-header api-args">(building_key)</span> {#game-add-restricted-building-level-record}

<div class="api-body">
<p>Forbids a building for every faction.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>building_key</strong> (<em>string</em>) – Building key (building_levels table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown building key: nothing happens.</li><li>Calling it twice adds the key twice.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>add_restricted_building_level_record_for_faction<span class="ignore-header api-args">(building_key, faction_key)</span> {#game-add-restricted-building-level-record-for-faction}

<div class="api-body">
<p>Forbids a building for one faction. Calling it again for the same key updates the entry.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>building_key</strong> (<em>string</em>) – Building key (building_levels table).<br><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Neither key is checked before it is stored: unknown keys have no effect.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>add_settlement_model_override<span class="ignore-header api-args">(settlement_key, model)</span> {#game-add-settlement-model-override}

<div class="api-body">
<p>Shows a settlement with a different 3D model.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>settlement_key</strong> (<em>string</em>) – Settlement key (campaign_map_settlements table).<br><strong>model</strong> (<em>string</em>) – Path of the model to show.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The override is added even when no settlement matches; it then has no effect.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>add_time_trigger<span class="ignore-header api-args">(id, time)</span> {#game-add-time-trigger}

<div class="api-body">
<p>Starts a named timer. When the time is up, the TimeTrigger event fires once, with the timer name in context.string.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>id</strong> (<em>string</em>) – Timer name.<br><strong>time</strong> (<em>number</em>) – Time in seconds.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>add_unit_model_overrides<span class="ignore-header api-args">(character_lookup, model)</span> {#game-add-unit-model-overrides}

<div class="api-body">
<p>Changes the 3D model of a character. Applied at once.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character_lookup</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.<br><strong>model</strong> (<em>string</em>) – Path of the model to show.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>If no character matches the lookup string, nothing happens and no error is raised.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>add_unit_to_force<span class="ignore-header api-args">(unit_key, force_cqi)</span> {#game-add-unit-to-force}

<div class="api-body">
<p>Creates a unit and adds it to an army or navy. Applied at once.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>unit_key</strong> (<em>string</em>) – main_units key.<br><strong>force_cqi</strong> (<em>integer</em>) – CQI of the army or navy.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing, without an error, if: the CQI is 0 or unknown, the unit key is unknown, a land unit is added to a navy (or a naval unit to an army), or the force is full.</li><li>Does nothing for some rebel forces.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>add_visibility_trigger<span class="ignore-header api-args">(x, y, faction_key)</span> {#game-add-visibility-trigger}

<div class="api-body">
<p>Adds a visibility trigger for a faction. It fires the LocationUnveiled event.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>x</strong> (<em>number</em>) – Ignored (see note).<br><strong>y</strong> (<em>number</em>) – Ignored (see note).<br><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>x and y are ignored: the trigger is placed at 0, 0.</li><li>Unknown faction key: the trigger is still added, with no faction.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>advance_to_next_campaign<span class="ignore-header api-args">()</span> {#game-advance-to-next-campaign}

<div class="api-body">
<p>Marks the campaign as won.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>allow_player_to_embark_navies<span class="ignore-header api-args">(permitted)</span> {#game-allow-player-to-embark-navies}

<div class="api-body">
<p>Sets whether the player may embark navies.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>permitted</strong> (<em>boolean</em>) – true to allow.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Always pass true or false: a missing or non-boolean argument stores a random value.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>apply_effect_bundle<span class="ignore-header api-args">(effect_bundle_key, faction_key, turns)</span> {#game-apply-effect-bundle}

<div class="api-body">
<p>Applies an effect bundle to a faction for a number of turns. Applied at once.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>effect_bundle_key</strong> (<em>string</em>) – Effect bundle key (effect_bundles table).<br><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>turns</strong> (<em>integer</em>) – Number of turns. 0: stays until removed.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Applying a bundle that is already active adds the turns to the ones left. If either number is 0, the bundle stays until removed.</li><li>Unknown bundle key or faction key: nothing happens, no error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>apply_effect_bundle_to_characters_force<span class="ignore-header api-args">(effect_bundle_key, character_cqi, turns, use_command_queue)</span> {#game-apply-effect-bundle-to-characters-force}

<div class="api-body">
<p>Applies an effect bundle to the army or navy a character commands.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>effect_bundle_key</strong> (<em>string</em>) – Effect bundle key (effect_bundles table).<br><strong>character_cqi</strong> (<em>integer</em>) – CQI of the character.<br><strong>turns</strong> (<em>integer</em>) – Number of turns. 0: stays until removed.<br><strong>use_command_queue</strong> (<em>boolean</em>) – true: queue the change (applied later); false: do it now.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Applying a bundle that is already active adds the turns to the ones left. If either number is 0, the bundle stays until removed.</li><li>Unknown character, a character without a force, or unknown bundle key: nothing happens.</li><li>With use_command_queue true the bundle is not on the force right after the call.</li><li>All 4 arguments are required: with only 3, nothing happens.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>apply_effect_bundle_to_force<span class="ignore-header api-args">(effect_bundle_key, force_cqi, turns)</span> {#game-apply-effect-bundle-to-force}

<div class="api-body">
<p>Applies an effect bundle to an army or navy. Applied at once.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>effect_bundle_key</strong> (<em>string</em>) – Effect bundle key (effect_bundles table).<br><strong>force_cqi</strong> (<em>integer</em>) – CQI of the army or navy.<br><strong>turns</strong> (<em>integer</em>) – Number of turns. 0: stays until removed.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Applying a bundle that is already active adds the turns to the ones left. If either number is 0, the bundle stays until removed.</li><li>A CQI of 0 or unknown, or an unknown bundle key: nothing happens.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>apply_effect_bundle_to_region<span class="ignore-header api-args">(effect_bundle_key, region_key, turns)</span> {#game-apply-effect-bundle-to-region}

<div class="api-body">
<p>Applies an effect bundle to a region for a number of turns. Applied at once.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>effect_bundle_key</strong> (<em>string</em>) – Effect bundle key (effect_bundles table).<br><strong>region_key</strong> (<em>string</em>) – Region key (regions table).<br><strong>turns</strong> (<em>integer</em>) – Number of turns. 0: stays until removed.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Applying a bundle that is already active adds the turns to the ones left. If either number is 0, the bundle stays until removed.</li><li>Unknown region key or bundle key: nothing happens.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>appoint_character_to_most_expensive_force<span class="ignore-header api-args">(character_lookup)</span> {#game-appoint-character-to-most-expensive-force}

<div class="api-body">
<p>Makes a character the general of their faction's most expensive army.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character_lookup</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>If no character matches the lookup string, nothing happens and no error is raised.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>attack<span class="ignore-header api-args">(character_lookup, target_lookup, command_queue)</span> {#game-attack}

<div class="api-body">
<p>Orders a character to attack another character. If the target is in a settlement, the settlement is attacked instead.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character_lookup</strong> (<em>string</em>) – Attacker; character lookup string, e.g. "character_cqi:123". character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.<br><strong>target_lookup</strong> (<em>string</em>) – Target; character lookup string. character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.<br><strong>command_queue</strong> (<em>boolean</em>) – true: queue the order (applied later); false: do it now.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Nothing happens if either character is not found or the attacker's faction cannot be given movement orders.</li><li>With command_queue true the attack is only queued.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>autosave_at_next_opportunity<span class="ignore-header api-args">()</span> {#game-autosave-at-next-opportunity}

<div class="api-body">
<p>Asks the game to autosave at the next opportunity.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>award_experience_level<span class="ignore-header api-args">(character_lookup, level)</span> {#game-award-experience-level}

<div class="api-body">
<p>Raises the experience level of every unit in the army a character commands. Applied at once.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character_lookup</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.<br><strong>level</strong> (<em>integer</em>) – Number of levels to add, 0 to 255. Stops at the highest level.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown character, or a character without an army: nothing happens.</li><li>Levels above 255 wrap around.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>cai_strategic_stance_manager_block_all_stances_but_that_specified_towards_target_faction<span class="ignore-header api-args">(stance_managing_faction_key, target_faction_key, stance_type)</span> {#game-cai-strategic-stance-manager-block-all-stances-but-that-specified-towards-target-faction}

<div class="api-body">
<p>Tells the campaign AI of one faction to block every strategic stance towards a target faction except the given one.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>stance_managing_faction_key</strong> (<em>string</em>) – Key of the faction whose AI is changed.<br><strong>target_faction_key</strong> (<em>string</em>) – Key of the faction the stance is towards.<br><strong>stance_type</strong> (<em>string</em>) – Stance name: CAI_STRATEGIC_STANCE_BEST_FRIENDS, _VERY_FRIENDLY, _FRIENDLY, _NEUTRAL, _UNFRIENDLY, _VERY_UNFRIENDLY or _BITTER_ENEMIES.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown faction key or stance name: nothing happens, no error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>cai_strategic_stance_manager_clear_all_blocking_between_factions<span class="ignore-header api-args">(stance_managing_faction_key, target_faction_key)</span> {#game-cai-strategic-stance-manager-clear-all-blocking-between-factions}

<div class="api-body">
<p>Clears all stance blocking that one faction's campaign AI has towards a target faction.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>stance_managing_faction_key</strong> (<em>string</em>) – Key of the faction whose AI is changed.<br><strong>target_faction_key</strong> (<em>string</em>) – Key of the faction the stance is towards.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>cai_strategic_stance_manager_clear_all_promotions_between_factions<span class="ignore-header api-args">(stance_managing_faction_key, target_faction_key)</span> {#game-cai-strategic-stance-manager-clear-all-promotions-between-factions}

<div class="api-body">
<p>Clears all stance promotions that one faction's campaign AI has towards a target faction.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>stance_managing_faction_key</strong> (<em>string</em>) – Key of the faction whose AI is changed.<br><strong>target_faction_key</strong> (<em>string</em>) – Key of the faction the stance is towards.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>cai_strategic_stance_manager_force_stance_update_between_factions<span class="ignore-header api-args">(update_attitude, stance_managing_faction_key, target_faction_key)</span> {#game-cai-strategic-stance-manager-force-stance-update-between-factions}

<div class="api-body">
<p>Forces the campaign AI of one faction to update its strategic stance towards a target faction.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>update_attitude</strong> (<em>string</em>) – "yes" or "YES" allows an attitude update; any other string does not.<br><strong>stance_managing_faction_key</strong> (<em>string</em>) – Key of the faction whose AI is changed.<br><strong>target_faction_key</strong> (<em>string</em>) – Key of the faction the stance is towards.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Argument order differs from the other cai_strategic_stance_manager_* methods: update_attitude comes first, then the managing faction, then the target faction.</li><li>update_attitude is a string, not a boolean: only "yes" or "YES" count as true.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>cai_strategic_stance_manager_promote_specified_stance_towards_target_faction<span class="ignore-header api-args">(stance_managing_faction_key, target_faction_key, stance_type)</span> {#game-cai-strategic-stance-manager-promote-specified-stance-towards-target-faction}

<div class="api-body">
<p>Tells the campaign AI of one faction to promote the given strategic stance towards a target faction.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>stance_managing_faction_key</strong> (<em>string</em>) – Key of the faction whose AI is changed.<br><strong>target_faction_key</strong> (<em>string</em>) – Key of the faction the stance is towards.<br><strong>stance_type</strong> (<em>string</em>) – Stance name: CAI_STRATEGIC_STANCE_BEST_FRIENDS, _VERY_FRIENDLY, _FRIENDLY, _NEUTRAL, _UNFRIENDLY, _VERY_UNFRIENDLY or _BITTER_ENEMIES.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown faction key or stance name: nothing happens, no error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>cai_strategic_stance_manager_promote_specified_stance_towards_target_faction_by_number<span class="ignore-header api-args">(stance_managing_faction_key, target_faction_key, stance_type)</span> {#game-cai-strategic-stance-manager-promote-specified-stance-towards-target-faction-by-number}

<div class="api-body">
<p>Same as promote_specified_stance_towards_target_faction, with the stance given as a number.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>stance_managing_faction_key</strong> (<em>string</em>) – Key of the faction whose AI is changed.<br><strong>target_faction_key</strong> (<em>string</em>) – Key of the faction the stance is towards.<br><strong>stance_type</strong> (<em>integer</em>) – Stance as a number from 3 (best friends) to -3 (bitter enemies); 0 is neutral. Values outside -3..3 are clamped.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown faction key: nothing happens, no error.</li><li>Out-of-range numbers are clamped to -3..3, not rejected.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>cai_strategic_stance_manager_set_stance_blocking_between_factions_for_a_given_stance<span class="ignore-header api-args">(stance_managing_faction_key, target_faction_key, stance_type, final_inclusive_blocking_round)</span> {#game-cai-strategic-stance-manager-set-stance-blocking-between-factions-for-a-given-stance}

<div class="api-body">
<p>Blocks one strategic stance of a faction's campaign AI towards a target faction until a given round (inclusive).</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>stance_managing_faction_key</strong> (<em>string</em>) – Key of the faction whose AI is changed.<br><strong>target_faction_key</strong> (<em>string</em>) – Key of the faction the stance is towards.<br><strong>stance_type</strong> (<em>integer</em>) – Stance as a number from 3 (best friends) to -3 (bitter enemies); 0 is neutral. Values outside -3..3 are clamped.<br><strong>final_inclusive_blocking_round</strong> (<em>integer</em>) – Last round of the block, inclusive.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown faction key: nothing happens, no error.</li><li>Out-of-range stance numbers are clamped to -3..3, not rejected.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>cai_strategic_stance_manager_set_stance_promotion_between_factions_for_a_given_stance<span class="ignore-header api-args">(stance_managing_faction_key, target_faction_key, stance_type, start_round, start_level, end_round, end_level)</span> {#game-cai-strategic-stance-manager-set-stance-promotion-between-factions-for-a-given-stance}

<div class="api-body">
<p>Makes one faction's AI favour a stance towards another faction, growing from a start level at the start round to an end level at the end round.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>stance_managing_faction_key</strong> (<em>string</em>) – Key of the faction whose AI is changed.<br><strong>target_faction_key</strong> (<em>string</em>) – Key of the faction the stance is towards.<br><strong>stance_type</strong> (<em>integer</em>) – Stance as a number from 3 (best friends) to -3 (bitter enemies); 0 is neutral. Values outside -3..3 are clamped.<br><strong>start_round</strong> (<em>integer</em>) – Round the promotion starts.<br><strong>start_level</strong> (<em>number</em>) – Strength at the start round.<br><strong>end_round</strong> (<em>integer</em>) – Round the end level is reached.<br><strong>end_level</strong> (<em>number</em>) – Strength from the end round on.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown faction key: nothing happens, no error.</li><li>Out-of-range stance numbers are clamped to -3..3, not rejected.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>cancel_actions_for<span class="ignore-header api-args">(context)</span> {#game-cancel-actions-for}

<div class="api-body">
<p>Cancels what the character of an event is currently doing (context:character()).</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>context</strong> (<em>userdata</em>) – The event context passed to an event callback.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Pass only the context of an event that has a character: other objects are not rejected.</li></ul></div>
<div class="api-crash"><p><strong>Crashes the game when called with nil.</strong> A non-object argument raises a Lua error.</p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>cancel_custom_mission<span class="ignore-header api-args">(faction_key, mission_key)</span> {#game-cancel-custom-mission}

<div class="api-body">
<p>Cancels a mission of a faction by its mission key.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>mission_key</strong> (<em>string</em>) – Mission key.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown faction key: nothing happens.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>compare_localised_string<span class="ignore-header api-args">(component, label)</span> {#game-compare-localised-string}

<div class="api-body">
<p>Whether the current text of a UI component equals the localised string for a key.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>component</strong> (<em>userdata</em>) – UI component.<br><strong>label</strong> (<em>string</em>) – Localisation key.</td></tr><tr><th>Returns</th><td>false when the key has no text.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-crash"><p><strong>Crashes the game when component is nil and the key exists.</strong> Pass a valid component.</p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>complete_scripted_mission_objective<span class="ignore-header api-args">(mission_key, objective_id, success)</span> {#game-complete-scripted-mission-objective}

<div class="api-body">
<p>Completes or fails one objective of a mission that a script controls.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>mission_key</strong> (<em>string</em>) – Mission key (missions table).<br><strong>objective_id</strong> (<em>string</em>) – Id of the scripted objective.<br><strong>success</strong> (<em>boolean</em>) – true: completed; false: failed.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown mission key: nothing happens, no error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>create_agent<span class="ignore-header api-args">(faction_key, agent_key, x, y, id, command_queue)</span> {#game-create-agent}

<div class="api-body">
<p>Creates an agent for a faction.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>agent_key</strong> (<em>string</em>) – Agent key (agents table).<br><strong>x</strong> (<em>number</em>) – Ignored (see note).<br><strong>y</strong> (<em>number</em>) – Ignored (see note).<br><strong>id</strong> (<em>string</em>) – Id given to the agent.<br><strong>command_queue</strong> (<em>boolean</em>) – true: queue the creation (applied later); false: do it now.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>x and y are ignored: the agent is created at position 0, 0.</li><li>Unknown faction key: nothing happens.</li><li>With command_queue false an unknown agent key does nothing. With command_queue true the key is not checked and the creation is only queued.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>create_force<span class="ignore-header api-args">(faction_key, unit_list, region_key, x, y, id, exclude_unique)</span> {#game-create-force}

<div class="api-body">
<p>Creates an army for a faction in a region, at a map position.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>unit_list</strong> (<em>string</em>) – Comma-separated unit keys (main_units table).<br><strong>region_key</strong> (<em>string</em>) – Region key (regions table).<br><strong>x</strong> (<em>number</em>) – Logical map x (whole number).<br><strong>y</strong> (<em>number</em>) – Logical map y (whole number).<br><strong>id</strong> (<em>string</em>) – Id given to the force.<br><strong>exclude_unique</strong> (<em>boolean</em>) – true: characters marked with set_character_unique are not picked as the general.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown faction key or region key: nothing happens.</li><li>Unknown unit keys in unit_list are skipped without an error.</li><li>Always queued: the army does not exist right after the call. The last argument is not command_queue, as it is in Attila.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>create_force_with_existing_general<span class="ignore-header api-args">(character_lookup, faction_key, unit_list, region_key, x, y, id)</span> {#game-create-force-with-existing-general}

<div class="api-body">
<p>Creates an army for a faction and puts an existing character in command.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character_lookup</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.<br><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>unit_list</strong> (<em>string</em>) – Comma-separated unit keys (main_units table).<br><strong>region_key</strong> (<em>string</em>) – Region key (regions table).<br><strong>x</strong> (<em>number</em>) – Logical map x (whole number).<br><strong>y</strong> (<em>number</em>) – Logical map y (whole number).<br><strong>id</strong> (<em>string</em>) – Id given to the force.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown character, faction or region: nothing happens.</li><li>Always queued: the army does not exist right after the call.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>create_force_with_general<span class="ignore-header api-args">(faction_key, unit_list, region_key, x, y, forename_key, clan_name_key, family_name_key, other_name_key, id, make_faction_leader)</span> {#game-create-force-with-general}

<div class="api-body">
<p>Creates an army for a faction, led by a new character.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>unit_list</strong> (<em>string</em>) – Comma-separated unit keys (main_units table).<br><strong>region_key</strong> (<em>string</em>) – Region key (regions table).<br><strong>x</strong> (<em>number</em>) – Logical map x (whole number).<br><strong>y</strong> (<em>number</em>) – Logical map y (whole number).<br><strong>forename_key</strong> (<em>string</em>)<br><strong>clan_name_key</strong> (<em>string</em>)<br><strong>family_name_key</strong> (<em>string</em>)<br><strong>other_name_key</strong> (<em>string</em>)<br><strong>id</strong> (<em>string</em>) – Id given to the force.<br><strong>make_faction_leader</strong> (<em>boolean</em>) – true: the new general becomes the faction leader.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown faction or region key: nothing happens.</li><li>Always queued: the army and its general do not exist right after the call.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>disable_elections<span class="ignore-header api-args">(disabled)</span> {#game-disable-elections}

<div class="api-body">
<p>Sets whether elections are disabled.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>disabled</strong> (<em>boolean</em>) – true disables elections.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Always pass true or false: a missing or non-boolean argument stores a random value.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>disable_end_turn<span class="ignore-header api-args">(disabled)</span> {#game-disable-end-turn}

<div class="api-body">
<p>Sets whether ending the turn is disabled.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>disabled</strong> (<em>boolean</em>) – true disables end turn. A missing or non-boolean argument gives false.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>disable_movement_for_ai_under_shroud<span class="ignore-header api-args">(player_faction_key, ai_faction)</span> {#game-disable-movement-for-ai-under-shroud}

<div class="api-body">
<p>Takes away the movement points of an AI faction's characters that the player faction cannot see.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>player_faction_key</strong> (<em>string</em>) – Player faction key.<br><strong>ai_faction</strong> (<em>string</em> | <em>userdata</em>) – AI faction key, or an event context with a faction.<br>2 arguments; the second can be a faction key or an event context.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>An unknown AI faction key is not checked.</li></ul></div>
<div class="api-crash"><p><strong>Crashes the game for an unknown player_faction_key.</strong></p></div>
<div class="api-crash"><p><strong>Crashes the game if the second argument is nil.</strong></p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>disable_movement_for_character<span class="ignore-header api-args">(character_lookup)</span> {#game-disable-movement-for-character}

<div class="api-body">
<p>Stops a character from moving. Applied at once.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character_lookup</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>If no character matches the lookup string, nothing happens and no error is raised.</li><li>It can only disable movement; use enable_movement_for_character() to undo it.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>disable_movement_for_faction<span class="ignore-header api-args">(faction_key)</span> {#game-disable-movement-for-faction}

<div class="api-body">
<p>Disables movement by script for every character the faction has at the time of the call.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Only characters in the faction at the time of the call are changed; characters it gains later can still move.</li></ul></div>
<div class="api-crash"><p><strong>Crashes the game for an unknown faction key.</strong> Pass only keys of factions that exist.</p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>disable_pathfinding_restriction<span class="ignore-header api-args">(id)</span> {#game-disable-pathfinding-restriction}

<div class="api-body">
<p>Removes the campaign pathfinder restriction with the given id.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>id</strong> (<em>integer</em>) – Restriction id.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>disable_rebellions_worldwide<span class="ignore-header api-args">(disable)</span> {#game-disable-rebellions-worldwide}

<div class="api-body">
<p>Turns rebellions off for the whole campaign (true), or back on (false).</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>disable</strong> (<em>boolean</em>) – true disables rebellions, false allows them.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>disable_saving_game<span class="ignore-header api-args">(disabled)</span> {#game-disable-saving-game}

<div class="api-body">
<p>Stops the player from saving the game (true), or allows it again (false).</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>disabled</strong> (<em>boolean</em>) – true disables saving, false allows it.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>disable_shopping_for_ai_under_shroud<span class="ignore-header api-args">(flag)</span> {#game-disable-shopping-for-ai-under-shroud}

<div class="api-body">
<p>Sets whether the AI's recruitment and construction is limited by what it cannot see (the AI's check_blocked_by_shroud setting).</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>flag</strong> (<em>boolean</em>) – true to turn it on.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>disable_shortcut<span class="ignore-header api-args">(object_id, function_id, disable)</span> {#game-disable-shortcut}

<div class="api-body">
<p>Disables or enables a keyboard shortcut handler, identified by object id and function id.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>object_id</strong> (<em>string</em>) – Shortcut object id.<br><strong>function_id</strong> (<em>string</em>) – Shortcut function id.<br><strong>disable</strong> (<em>boolean</em>) – true disables the shortcut, false enables it.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>dismiss_advice<span class="ignore-header api-args">()</span> {#game-dismiss-advice}

<div class="api-body">
<p>Closes the advice shown now.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>dismiss_advice_at_end_turn<span class="ignore-header api-args">(dismiss)</span> {#game-dismiss-advice-at-end-turn}

<div class="api-body">
<p>Sets whether advice is closed at the end of the turn.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>dismiss</strong> (<em>boolean</em>) – true to close it.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>display_turns<span class="ignore-header api-args">(show)</span> {#game-display-turns}

<div class="api-body">
<p>Shows or hides the turn number.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>show</strong> (<em>boolean</em>) – true to show.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>enable_auto_generated_missions<span class="ignore-header api-args">(enable)</span> {#game-enable-auto-generated-missions}

<div class="api-body">
<p>Turns automatically generated missions on or off.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>enable</strong> (<em>boolean</em>) – true to turn them on.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>enable_movement_for_character<span class="ignore-header api-args">(character_lookup)</span> {#game-enable-movement-for-character}

<div class="api-body">
<p>Enables movement by script again for one character.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character_lookup</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>If no character matches the lookup string, nothing happens and no error is raised.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>enable_movement_for_faction<span class="ignore-header api-args">(faction_key)</span> {#game-enable-movement-for-faction}

<div class="api-body">
<p>Enables movement by script again for every character the faction has at the time of the call.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).</td></tr></tbody></table>
<div class="api-crash"><p><strong>Crashes the game for an unknown faction key.</strong> Pass only keys of factions that exist.</p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>enable_ui<span class="ignore-header api-args">(enable)</span> {#game-enable-ui}

<div class="api-body">
<p>Turns the whole UI on or off.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>enable</strong> (<em>boolean</em>) – false disables the UI root, true enables it.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>If the UI root does not exist yet, nothing happens.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>end_turn<span class="ignore-header api-args">(forced)</span> {#game-end-turn}

<div class="api-body">
<p>Ends the current faction's turn.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>forced</strong> (<em>boolean</em>) – false: end the turn now (queued); true: end it at the next opportunity.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>With forced false the end turn is queued, not done at once.</li><li>With forced false end-turn warnings are not skipped.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>exempt_region_from_tax<span class="ignore-header api-args">(region_key, exempt)</span> {#game-exempt-region-from-tax}

<div class="api-body">
<p>Exempts the province of a region from tax, or ends the exemption.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>region_key</strong> (<em>string</em>) – Region key (regions table).<br><strong>exempt</strong> (<em>boolean</em>) – true exempts, false removes the exemption.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The change is queued, not applied at once: right after the call the game can still show the old value.</li><li>An unknown region key does nothing and raises no error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>faction_offers_peace_to_other_faction<span class="ignore-header api-args">(proposing_faction_key, receiving_faction_key)</span> {#game-faction-offers-peace-to-other-faction}

<div class="api-body">
<p>Makes one faction propose peace to another through a diplomacy negotiation. Only works when the receiving faction is human.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>proposing_faction_key</strong> (<em>string</em>) – Faction that offers peace.<br><strong>receiving_faction_key</strong> (<em>string</em>) – Faction that receives the offer; must be human.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing, with no error, when a faction key is unknown, the receiver is not human, a negotiation is already open, or peace is not available between the two factions.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>fade_volume<span class="ignore-header api-args">(time, volume, volume_type)</span> {#game-fade-volume}

<div class="api-body">
<p>Changes a sound volume gradually.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>time</strong> (<em>number</em>) – Fade time.<br><strong>volume</strong> (<em>integer</em>) – Target volume.<br><strong>volume_type</strong> (<em>integer</em>) – Volume channel id.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The order is (time, volume, volume_type).</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>force_add_ancillary<span class="ignore-header api-args">(character_lookup, ancillary_key)</span> {#game-force-add-ancillary}

<div class="api-body">
<p>Gives an ancillary to a character.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character_lookup</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.<br><strong>ancillary_key</strong> (<em>string</em>) – Ancillary key.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The change is queued, not applied at once: right after the call the game can still show the old value.</li><li>If no character matches the lookup string, nothing happens and no error is raised.</li><li>The ancillary key is not checked.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>force_add_skill<span class="ignore-header api-args">(character_lookup, skill_key)</span> {#game-force-add-skill}

<div class="api-body">
<p>Adds a skill point to one of a character's skills. The skill must be one the character can take now or already has.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character_lookup</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.<br><strong>skill_key</strong> (<em>string</em>) – Skill key.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The change is queued, not applied at once: right after the call the game can still show the old value.</li><li>If no character matches the lookup string, nothing happens and no error is raised.</li><li>If the skill is neither available to the character nor already active, nothing happens and no error is raised.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>force_add_trait<span class="ignore-header api-args">(character_lookup, trait_key, show_message)</span> {#game-force-add-trait}

<div class="api-body">
<p>Adds 1 point of a trait to a character.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character_lookup</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.<br><strong>trait_key</strong> (<em>string</em>) – Trait key.<br><strong>show_message</strong> (<em>boolean</em>) – true to show a message.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The change is queued, not applied at once: right after the call the game can still show the old value.</li><li>If no character matches the lookup string, nothing happens and no error is raised.</li><li>Always adds exactly 1 point; call it again for more. The trait key is not checked.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>force_agent_action_success_for_human<span class="ignore-header api-args">(force_success)</span> {#game-force-agent-action-success-for-human}

<div class="api-body">
<p>Makes every agent action of human players succeed.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>force_success</strong> (<em>boolean</em>) – true to turn it on.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>force_agent_action_success_for_human, force_assassination_success_for_human and force_garrison_infiltration_success_for_human share one setting: turning one off also turns off the others.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>force_assassination_success_for_human<span class="ignore-header api-args">(force_success)</span> {#game-force-assassination-success-for-human}

<div class="api-body">
<p>Makes assassinations by human players succeed (shares one setting with force_agent_action_success_for_human()).</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>force_success</strong> (<em>boolean</em>) – true to turn it on.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>force_agent_action_success_for_human, force_assassination_success_for_human and force_garrison_infiltration_success_for_human share one setting: turning one off also turns off the others.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>force_break_alliance<span class="ignore-header api-args">(faction_a_key, faction_b_key)</span> {#game-force-break-alliance}

<div class="api-body">
<p>Breaks both the defensive and the military alliance between two factions, if they have either.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_a_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>faction_b_key</strong> (<em>string</em>) – Faction key (factions table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The change is queued, not applied at once: right after the call the game can still show the old value.</li><li>If either faction key is unknown, nothing happens and no error is raised.</li><li>If the factions are neither defensive nor military allies, nothing happens.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>force_break_defensive_alliance<span class="ignore-header api-args">(faction_a_key, faction_b_key)</span> {#game-force-break-defensive-alliance}

<div class="api-body">
<p>Breaks the defensive alliance between two factions.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_a_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>faction_b_key</strong> (<em>string</em>) – Faction key (factions table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The change is queued, not applied at once: right after the call the game can still show the old value.</li><li>If either faction key is unknown, nothing happens and no error is raised.</li><li>If the factions are not defensive allies, nothing happens.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>force_break_military_alliance<span class="ignore-header api-args">(faction_a_key, faction_b_key)</span> {#game-force-break-military-alliance}

<div class="api-body">
<p>Breaks the military alliance between two factions.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_a_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>faction_b_key</strong> (<em>string</em>) – Faction key (factions table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The change is queued, not applied at once: right after the call the game can still show the old value.</li><li>If either faction key is unknown, nothing happens and no error is raised.</li><li>If the factions are not military allies, nothing happens.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>force_break_non_aggression_pact<span class="ignore-header api-args">(faction_a_key, faction_b_key)</span> {#game-force-break-non-aggression-pact}

<div class="api-body">
<p>Meant to break the non-aggression pact between two factions; broken (see note).</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_a_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>faction_b_key</strong> (<em>string</em>) – Faction key (factions table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The change is queued, not applied at once: right after the call the game can still show the old value.</li><li>If either faction key is unknown, nothing happens and no error is raised.</li><li>Broken: it only acts when the two factions are military allies. Factions with only a non-aggression pact are left unchanged.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>force_change_cai_faction_personality<span class="ignore-header api-args">(faction_key, personality_key)</span> {#game-force-change-cai-faction-personality}

<div class="api-body">
<p>Changes a faction's AI personality at once.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>personality_key</strong> (<em>string</em>) – AI personality key.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown faction or personality key: nothing happens and no error is raised.</li><li>The game does not check whether the change is safe.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>force_character_force_into_stance<span class="ignore-header api-args">(character_lookup, stance)</span> {#game-force-character-force-into-stance}

<div class="api-body">
<p>Switches the army or navy a character commands to a stance.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character_lookup</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.<br><strong>stance</strong> (<em>string</em>) – Full stance name, e.g. "MILITARY_FORCE_ACTIVE_STANCE_TYPE_MARCH". Possible endings: DEFAULT, MARCH, AMBUSH, LAND_RAID, SET_CAMP, MUSTER, DOUBLE_TIME, SEA_RAID, PATROL, ASSEMBLE_FLEET, SETTLE.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The change is queued, not applied at once: right after the call the game can still show the old value.</li><li>If no character matches the lookup string, nothing happens and no error is raised.</li><li>If the character commands no force, nothing happens.</li><li>An unknown stance name is not rejected: an invalid stance is sent and what happens is not known. Use only the names listed.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>force_declare_war<span class="ignore-header api-args">(faction_a_key, faction_b_key)</span> {#game-force-declare-war}

<div class="api-body">
<p>Makes faction A declare war on faction B.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_a_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>faction_b_key</strong> (<em>string</em>) – Faction key (factions table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The change is queued, not applied at once: right after the call the game can still show the old value.</li><li>If either faction key is unknown, nothing happens and no error is raised.</li><li>If the factions are already enemies, nothing happens.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>force_diplomacy<span class="ignore-header api-args">(faction_key, target_key, type, offer, accept)</span> {#game-force-diplomacy}

<div class="api-body">
<p>Sets which diplomatic actions one faction may offer to, and accept from, another. Applied at once.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction whose relationship is changed.<br><strong>target_key</strong> (<em>string</em>) – Other faction.<br><strong>type</strong> (<em>string</em>) – One of: trade agreement, hard military access, cancel hard military access, military alliance, regions, technology, state gift, payments, vassal, peace, war, join war, break trade, break alliance, hostages, marriage, non aggression pact, soft military access, cancel soft military access, defensive alliance, client state, form confederation, break non aggression pact, break soft military access, break defensive alliance, break vassal, break client state, state gift unilateral.<br><strong>offer</strong> (<em>boolean</em>) – true allows offering.<br><strong>accept</strong> (<em>boolean</em>) – true allows accepting.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown faction keys or an unknown type string: nothing happens and no error is raised. The type must match exactly, with spaces.</li><li>Only one direction is changed; call it again with the keys swapped for the other direction.</li><li>Returns nothing usable; do not use the result.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>force_garrison_infiltration_success_for_human<span class="ignore-header api-args">(force_success)</span> {#game-force-garrison-infiltration-success-for-human}

<div class="api-body">
<p>Makes garrison infiltrations by human players succeed (shares one setting with force_agent_action_success_for_human()).</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>force_success</strong> (<em>boolean</em>) – true to turn it on.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>force_agent_action_success_for_human, force_assassination_success_for_human and force_garrison_infiltration_success_for_human share one setting: turning one off also turns off the others.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>force_make_peace<span class="ignore-header api-args">(faction_a_key, faction_b_key)</span> {#game-force-make-peace}

<div class="api-body">
<p>Makes peace between two factions at war, and moves their armies out of each other's regions.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_a_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>faction_b_key</strong> (<em>string</em>) – Faction key (factions table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The change is queued, not applied at once: right after the call the game can still show the old value.</li><li>If either faction key is unknown, nothing happens and no error is raised.</li><li>If the factions are not enemies, nothing happens.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>force_make_trade_agreement<span class="ignore-header api-args">(faction_a_key, faction_b_key)</span> {#game-force-make-trade-agreement}

<div class="api-body">
<p>Makes a trade agreement between two factions.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_a_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>faction_b_key</strong> (<em>string</em>) – Faction key (factions table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The change is queued, not applied at once: right after the call the game can still show the old value.</li><li>If either faction key is unknown, nothing happens and no error is raised.</li><li>Does not check war or an existing agreement first.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>force_make_vassal<span class="ignore-header api-args">(proposer_key, recipient_key)</span> {#game-force-make-vassal}

<div class="api-body">
<p>Makes one faction the vassal of another. Makes peace first if they are at war, and moves their armies out of each other's regions.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>proposer_key</strong> (<em>string</em>) – Faction that becomes the master.<br><strong>recipient_key</strong> (<em>string</em>) – Faction that becomes the vassal.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The change is queued, not applied at once: right after the call the game can still show the old value.</li><li>Does nothing if a key is unknown or both keys are the same faction.</li><li>If either faction already has a master, the vassal step is skipped, but the peace and the army moves still happen.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>force_rebellion_in_region<span class="ignore-header api-args">(region_key, units, unit_list, x, y, suppress_message)</span> {#game-force-rebellion-in-region}

<div class="api-body">
<p>Starts a rebellion in a region, with random or chosen units.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>region_key</strong> (<em>string</em>) – Region key (regions table).<br><strong>units</strong> (<em>integer</em>) – Number of random rebel units. Not used when unit_list names any.<br><strong>unit_list</strong> (<em>string</em>) – Comma-separated unit keys (main_units table). Empty string: random units.<br><strong>x</strong> (<em>integer</em>) – Logical map x (whole number). 0 for both x and y: the game picks the place.<br><strong>y</strong> (<em>integer</em>) – Logical map y (whole number).<br><strong>suppress_message</strong> (<em>boolean</em>) – true: the game does not report the rebellion.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The change is queued, not applied at once: right after the call the game can still show the old value.</li><li>An unknown region key does nothing and raises no error.</li><li>x and y above 65535 give a wrong position.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>force_remove_trait<span class="ignore-header api-args">(character_lookup, trait_key)</span> {#game-force-remove-trait}

<div class="api-body">
<p>Removes a trait from a character.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character_lookup</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.<br><strong>trait_key</strong> (<em>string</em>) – Trait key.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The change is queued, not applied at once: right after the call the game can still show the old value.</li><li>If no character matches the lookup string, nothing happens and no error is raised.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>grant_faction_handover<span class="ignore-header api-args">(recipient_key, reward_faction_key, first_possible_turn, last_possible_turn, context)</span> {#game-grant-faction-handover}

<div class="api-body">
<p>Within a window of turns, may destroy one faction and hand its lands to another. Each call has a random chance; on the last turn of the window it always happens.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>recipient_key</strong> (<em>string</em>) – Faction that receives the handover.<br><strong>reward_faction_key</strong> (<em>string</em>) – Faction that is destroyed and handed over.<br><strong>first_possible_turn</strong> (<em>integer</em>) – First turn (rounds played) of the window.<br><strong>last_possible_turn</strong> (<em>integer</em>) – Last turn of the window; raised to first_possible_turn if lower.<br><strong>context</strong> (<em>userdata</em>) – Ignored.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing, without an error, if a key is unknown, the reward faction is already dead, or the current turn is outside the window.</li><li>The chance per call is about 100 / (turns left in the window) percent, so call it once per turn.</li><li>Not queued: the faction is destroyed during the call.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>grant_unit<span class="ignore-header api-args">(settlement_key, unit_key)</span> {#game-grant-unit}

<div class="api-body">
<p>Creates a unit at a settlement.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>settlement_key</strong> (<em>string</em>) – Settlement key.<br><strong>unit_key</strong> (<em>string</em>) – Unit key (main_units table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The change is queued, not applied at once: right after the call the game can still show the old value.</li><li>Unknown settlement or unit key: nothing happens and no error is raised.</li><li>The unit joins the army in the settlement (the navy, for a ship). Nothing happens if there is none or it is full.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>hide_character<span class="ignore-header api-args">(character_lookup, use_command_queue)</span> {#game-hide-character}

<div class="api-body">
<p>Hides a character (removes them from the map, marked as convalescing).</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character_lookup</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.<br><strong>use_command_queue</strong> (<em>boolean</em>) – Default true: queue it. false: do it now.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>If no character matches the lookup string, nothing happens and no error is raised.</li><li>With use_command_queue true (the default) the change is queued, not applied at once.</li><li>With use_command_queue false the character is removed during the call; do not use that character's script objects afterwards.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>infect_force_with_plague<span class="ignore-header api-args">(plague_key, character_lookup)</span> {#game-infect-force-with-plague}

<div class="api-body">
<p>Infects the army or navy a character commands with a plague. Applied at once.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>plague_key</strong> (<em>string</em>) – Plague key (plagues table).<br><strong>character_lookup</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Argument order is (plague_key, character_lookup): the plague comes first.</li><li>If no character matches the lookup string, nothing happens and no error is raised.</li><li>Nothing happens if the character commands no force, the force is a garrison, or the plague key is unknown.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>infect_region_with_plague<span class="ignore-header api-args">(plague_key, region_key)</span> {#game-infect-region-with-plague}

<div class="api-body">
<p>Infects a region with a plague. Applied at once.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>plague_key</strong> (<em>string</em>) – Plague key (plagues table).<br><strong>region_key</strong> (<em>string</em>) – Region key (regions table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Argument order is (plague_key, region_key): the plague comes first.</li><li>Unknown region or plague key: nothing happens and no error is raised.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>instant_set_building_health_percent<span class="ignore-header api-args">(region_key, building_level_or_chain_key, health_percent)</span> {#game-instant-set-building-health-percent}

<div class="api-body">
<p>Sets the health of a building in a region, found by building key or chain key. 100 or more repairs it fully. Applied at once.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>region_key</strong> (<em>string</em>) – Region key (regions table).<br><strong>building_level_or_chain_key</strong> (<em>string</em>) – Building key or building chain key.<br><strong>health_percent</strong> (<em>integer</em>) – New health percent; 100 or more repairs the building.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Only the first matching building in the region is changed.</li><li>Below 100, nothing happens if the building cannot be damaged.</li><li>Unknown region or no matching building: nothing happens and no error is raised.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>instantly_dismantle_building<span class="ignore-header api-args">(slot_key)</span> {#game-instantly-dismantle-building}

<div class="api-body">
<p>Dismantles the building in a slot at once.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>slot_key</strong> (<em>string</em>) – Slot key.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>An unknown slot key does nothing and raises no error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>instantly_repair_building<span class="ignore-header api-args">(slot_key)</span> {#game-instantly-repair-building}

<div class="api-body">
<p>Repairs the building in a slot at once.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>slot_key</strong> (<em>string</em>) – Slot key.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>An unknown slot key does nothing and raises no error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>is_new_game<span class="ignore-header api-args">()</span> {#game-is-new-game}

<div class="api-body">
<p>Whether this campaign was started as a new game (not loaded from a save).</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>join_garrison<span class="ignore-header api-args">(character_lookup, garrison_key)</span> {#game-join-garrison}

<div class="api-body">
<p>Moves a character into a settlement or building slot. Applied at once.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character_lookup</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.<br><strong>garrison_key</strong> (<em>string</em>) – Settlement key or region slot key.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown character or garrison key: nothing happens and no error is raised.</li><li>For a character carried in an army, the army's general is moved instead.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>kill_character<span class="ignore-header api-args">(character_lookup, destroy_force, command_queue)</span> {#game-kill-character}

<div class="api-body">
<p>Kills a character, or with destroy_force also destroys the army they command.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character_lookup</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.<br><strong>destroy_force</strong> (<em>boolean</em>) – true also destroys the army the character commands.<br><strong>command_queue</strong> (<em>boolean</em>) – true: queue the kill (applied later); false: do it now.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>If no character matches the lookup string, nothing happens and no error is raised.</li><li>With command_queue true the kill is queued, not applied at once.</li><li>With command_queue false the character is removed during the call; do not use that character's script objects afterwards.</li><li>With command_queue false, an immortal character dies with a different death type, and only a mortal general counts towards the faction's lost generals.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>leave_garrison<span class="ignore-header api-args">(character_lookup, x, y)</span> {#game-leave-garrison}

<div class="api-body">
<p>Does nothing: no change is made.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character_lookup</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.<br><strong>x</strong> (<em>number</em>) – Ignored.<br><strong>y</strong> (<em>number</em>) – Ignored.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Has no effect in this game version. Use move_to() to move a character out.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>load_named_value<span class="ignore-header api-args">(name, default, context)</span> {#game-load-named-value}

<div class="api-body">
<p>Reads a value saved with save_named_value(). The type of the default (string, number or boolean) decides what type is read.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>name</strong> (<em>string</em>) – Name the value was saved under.<br><strong>default</strong> (<em>string</em> | <em>integer</em> | <em>boolean</em>) – Returned when the value is missing or was saved with another type.<br><strong>context</strong> (<em>userdata</em>) – The LoadingGame event context.<br>3 arguments: name, default, context.</td></tr><tr><th>Returns</th><td>The saved value, or the default. Same type as the default.</td></tr><tr><th>Return type</th><td><em>string</em> | <em>integer</em> | <em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Returns the default if the value is missing or was saved with another type.</li><li>Numbers are saved and loaded as whole numbers.</li><li>A default that is not a string, number or boolean gives an unpredictable result.</li></ul></div>
<div class="api-crash"><p><strong>Can crash the game if context is not the LoadingGame event context.</strong> Call it only from a LoadingGame handler.</p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>lock_technology<span class="ignore-header api-args">(faction_key, technology_key)</span> {#game-lock-technology}

<div class="api-body">
<p>Locks a technology for a faction. Applied at once.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>technology_key</strong> (<em>string</em>) – Technology key (technologies table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown faction or technology key: nothing happens and no error is raised.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>make_neighbouring_regions_seen_in_shroud<span class="ignore-header api-args">()</span> {#game-make-neighbouring-regions-seen-in-shroud}

<div class="api-body">
<p>For every faction, makes the regions next to its territory seen (but not visible) in its shroud.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>make_neighbouring_regions_visible_in_shroud<span class="ignore-header api-args">()</span> {#game-make-neighbouring-regions-visible-in-shroud}

<div class="api-body">
<p>For every faction, makes the regions next to its territory visible in its shroud.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>make_region_seen_in_shroud<span class="ignore-header api-args">(faction_key, region_key)</span> {#game-make-region-seen-in-shroud}

<div class="api-body">
<p>Makes a region seen (but not visible) in a faction's shroud.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>region_key</strong> (<em>string</em>) – Region key (regions table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing, without an error, if faction_key is not a faction in the campaign.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>make_region_visible_in_shroud<span class="ignore-header api-args">(faction_key, region_key)</span> {#game-make-region-visible-in-shroud}

<div class="api-body">
<p>Makes a region visible in a faction's shroud.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>region_key</strong> (<em>string</em>) – Region key (regions table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing, without an error, if faction_key is not a faction in the campaign.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>make_sea_region_seen_in_shroud<span class="ignore-header api-args">(sea_region)</span> {#game-make-sea-region-seen-in-shroud}

<div class="api-body">
<p>Makes a sea region seen (but not visible) in every faction's shroud.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>sea_region</strong> (<em>string</em>) – Sea region key.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Applies to all factions; there is no faction argument.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>make_sea_region_visible_in_shroud<span class="ignore-header api-args">(sea_region)</span> {#game-make-sea-region-visible-in-shroud}

<div class="api-body">
<p>Makes a sea region visible in every faction's shroud.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>sea_region</strong> (<em>string</em>) – Sea region key.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Applies to all factions; there is no faction argument.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>make_son_come_of_age<span class="ignore-header api-args">(character_lookup_string)</span> {#game-make-son-come-of-age}

<div class="api-body">
<p>Does nothing: no change is made.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character_lookup_string</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Has no effect in this game version.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>model<span class="ignore-header api-args">()</span> {#game-model}

<div class="api-body">
<p>The campaign model.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#model-script-interface"><em>MODEL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>modify_next_autoresolve_battle<span class="ignore-header api-args">(attacker_win_chance, defender_win_chance, attacker_losses, defender_losses, wipe_out_loser)</span> {#game-modify-next-autoresolve-battle}

<div class="api-body">
<p>Sets the autoresolve result of the pending battle: win chances, losses, and whether the loser is wiped out.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>attacker_win_chance</strong> (<em>number</em>) – Attacker win chance.<br><strong>defender_win_chance</strong> (<em>number</em>) – Defender win chance.<br><strong>attacker_losses</strong> (<em>number</em>) – Attacker losses.<br><strong>defender_losses</strong> (<em>number</em>) – Defender losses.<br><strong>wipe_out_loser</strong> (<em>boolean</em>) – true to wipe out the losing side.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing, without an error, unless the battle is still being set up. Call it from a pending battle event before the battle is resolved.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>move_to<span class="ignore-header api-args">(character_string, x, y, command_queue)</span> {#game-move-to}

<div class="api-body">
<p>Moves a character to a logical map position. A character in a settlement leaves it to get there.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character_string</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.<br><strong>x</strong> (<em>integer</em>) – Logical map x position.<br><strong>y</strong> (<em>integer</em>) – Logical map y position.<br><strong>command_queue</strong> (<em>boolean</em>) – true: queue the move (applied later); false: do it now.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>With command_queue true the move is queued: the character has not moved when the call returns.</li><li>Does nothing, without an error, if the character is not found, the position is outside every region, or there is no valid position near it.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>optional_extras_for_episodics<span class="ignore-header api-args">()</span> {#game-optional-extras-for-episodics}

<div class="api-body">
<p>The "optional extras" text set for the campaign.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>override_attacker_win_chance_prediction<span class="ignore-header api-args">(attacker_win_chance)</span> {#game-override-attacker-win-chance-prediction}

<div class="api-body">
<p>Changes the attacker's predicted win chance shown for the pending battle.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>attacker_win_chance</strong> (<em>number</em>) – Attacker win chance.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing, without an error, unless the battle is still being set up.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>override_mission_succeeded_status<span class="ignore-header api-args">(faction_key, mission_key, success_status)</span> {#game-override-mission-succeeded-status}

<div class="api-body">
<p>Completes or cancels a faction's active mission. Works only for objectives that are completed by script.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>mission_key</strong> (<em>string</em>) – Mission key.<br><strong>success_status</strong> (<em>boolean</em>) – true: completed; false: cancelled.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing, without an error, if the faction is not found.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>override_ui<span class="ignore-header api-args">(ui_override_id, set)</span> {#game-override-ui}

<div class="api-body">
<p>Turns a UI override on or off by id.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>ui_override_id</strong> (<em>string</em>) – UI override id.<br><strong>set</strong> (<em>boolean</em>) – true to turn it on, false to turn it off.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>pending_auto_show_messages<span class="ignore-header api-args">()</span> {#game-pending-auto-show-messages}

<div class="api-body">
<p>Whether the UI has a message waiting to pop up on its own.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The answer comes from the game's UI; if the UI does not answer, the result is not defined.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>play_movie_in_ui<span class="ignore-header api-args">(movie)</span> {#game-play-movie-in-ui}

<div class="api-body">
<p>Plays a movie for every human player.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>movie</strong> (<em>string</em>) – Movie path.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Plays once per human faction.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>play_sound<span class="ignore-header api-args">(sound_event)</span> {#game-play-sound}

<div class="api-body">
<p>Plays a scripted sound event.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>sound_event</strong> (<em>string</em>) – Sound event name.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>register_instant_movie<span class="ignore-header api-args">(movie)</span> {#game-register-instant-movie}

<div class="api-body">
<p>Plays a movie at once.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>movie</strong> (<em>string</em>) – Movie path.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Too early in the game the movie is not played: it is saved as the intro movie instead, replacing any earlier one.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>register_movies<span class="ignore-header api-args">(movie)</span> {#game-register-movies}

<div class="api-body">
<p>Same as register_instant_movie(), but an empty string does nothing.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>movie</strong> (<em>string</em>) – Movie path.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Too early in the game the movie is not played: it is saved as the intro movie instead, replacing any earlier one.</li><li>Takes one movie string; "" does nothing.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>register_outro_movie<span class="ignore-header api-args">(movie)</span> {#game-register-outro-movie}

<div class="api-body">
<p>Plays a movie and quits to the menu after it.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>movie</strong> (<em>string</em>) – Movie path.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Too early in the game the movie is not played: it is saved as the intro movie instead, replacing any earlier one.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>remove_area_trigger<span class="ignore-header api-args">(name)</span> {#game-remove-area-trigger}

<div class="api-body">
<p>Removes every area trigger with the given name.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>name</strong> (<em>string</em>) – Area trigger name.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown names do nothing, without an error. The triggers are removed a bit later, not during the call.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>remove_attack_of_opportunity_overrides<span class="ignore-header api-args">(id)</span> {#game-remove-attack-of-opportunity-overrides}

<div class="api-body">
<p>Removes an attack-of-opportunity override of a character.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>id</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Removes only one override per call; call it again if a character may have several.</li><li>Does nothing, without an error, if the character is not found.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>remove_building_model_override<span class="ignore-header api-args">(slot_key, building_key)</span> {#game-remove-building-model-override}

<div class="api-body">
<p>Removes a building model override from the first region that has a slot with the given key.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>slot_key</strong> (<em>string</em>) – Region slot key.<br><strong>building_key</strong> (<em>string</em>) – Building key (building_levels table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing if no region has a slot with this key.</li><li>An unknown building_key is not checked; the result is not confirmed in game.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>remove_custom_battlefield<span class="ignore-header api-args">(id)</span> {#game-remove-custom-battlefield}

<div class="api-body">
<p>Removes a custom battlefield by id.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>id</strong> (<em>string</em>) – Custom battlefield id.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>remove_effect_bundle<span class="ignore-header api-args">(effect_bundle_key, faction_key)</span> {#game-remove-effect-bundle}

<div class="api-body">
<p>Removes an effect bundle from a faction.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>effect_bundle_key</strong> (<em>string</em>) – Effect bundle key (effect_bundles table).<br><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing, without an error, if the bundle key or the faction key is unknown.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>remove_effect_bundle_from_characters_force<span class="ignore-header api-args">(effect_bundle_key, character_cqi)</span> {#game-remove-effect-bundle-from-characters-force}

<div class="api-body">
<p>Removes an effect bundle from the army or navy a character commands.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>effect_bundle_key</strong> (<em>string</em>) – Effect bundle key (effect_bundles table).<br><strong>character_cqi</strong> (<em>integer</em>) – CQI of the character.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing, without an error, if the CQI is 0 or unknown, the character commands no force, or the bundle key is unknown.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>remove_effect_bundle_from_force<span class="ignore-header api-args">(effect_bundle_key, force_cqi)</span> {#game-remove-effect-bundle-from-force}

<div class="api-body">
<p>Removes an effect bundle from an army or navy.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>effect_bundle_key</strong> (<em>string</em>) – Effect bundle key (effect_bundles table).<br><strong>force_cqi</strong> (<em>integer</em>) – CQI of the army or navy.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing, without an error, if the CQI is 0 or unknown, or the bundle key is unknown.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>remove_effect_bundle_from_region<span class="ignore-header api-args">(effect_bundle_key, region_key)</span> {#game-remove-effect-bundle-from-region}

<div class="api-body">
<p>Removes an effect bundle from a region.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>effect_bundle_key</strong> (<em>string</em>) – Effect bundle key (effect_bundles table).<br><strong>region_key</strong> (<em>string</em>) – Region key (regions table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing, without an error, if the region key or the bundle key is unknown.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>remove_event_restricted_building_record<span class="ignore-header api-args">(building_key)</span> {#game-remove-event-restricted-building-record}

<div class="api-body">
<p>Lifts an event restriction on a building for all factions.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>building_key</strong> (<em>string</em>) – Building key.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Never fails: an unknown key is simply stored as allowed.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>remove_event_restricted_building_record_for_faction<span class="ignore-header api-args">(building_key, faction_key)</span> {#game-remove-event-restricted-building-record-for-faction}

<div class="api-body">
<p>Lifts an event restriction on a building for one faction.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>building_key</strong> (<em>string</em>) – Building key.<br><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Keys are not checked: unknown keys are simply stored as allowed.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>remove_event_restricted_unit_record<span class="ignore-header api-args">(unit_key)</span> {#game-remove-event-restricted-unit-record}

<div class="api-body">
<p>Lifts an event restriction on a unit.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>unit_key</strong> (<em>string</em>) – Unit key (main_units table).</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>remove_event_restricted_unit_record_for_faction<span class="ignore-header api-args">(unit_key, faction_key)</span> {#game-remove-event-restricted-unit-record-for-faction}

<div class="api-body">
<p>Lifts an event restriction on a unit for one faction.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>unit_key</strong> (<em>string</em>) – Unit key.<br><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Keys are not checked: unknown keys are simply stored as allowed.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>remove_location_trigger<span class="ignore-header api-args">(x, y, radius, faction)</span> {#game-remove-location-trigger}

<div class="api-body">
<p>Does nothing: no trigger is removed.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>x</strong> (<em>number</em>) – x position.<br><strong>y</strong> (<em>number</em>) – y position.<br><strong>radius</strong> (<em>number</em>) – Radius.<br><strong>faction</strong> (<em>string</em>) – Faction key (factions table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Has no effect in this game version.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>remove_marker<span class="ignore-header api-args">(id)</span> {#game-remove-marker}

<div class="api-body">
<p>Removes a map marker by id.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>id</strong> (<em>string</em>) – Marker id.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>remove_restricted_building_level_record<span class="ignore-header api-args">(building_key)</span> {#game-remove-restricted-building-level-record}

<div class="api-body">
<p>Allows a building again that add_restricted_building_level_record() forbade.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>building_key</strong> (<em>string</em>) – Building level key (building_levels table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing, without an error, if the key is unknown or not in the list. Removes only the first match.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>remove_restricted_building_level_record_for_faction<span class="ignore-header api-args">(building_key, faction_key)</span> {#game-remove-restricted-building-level-record-for-faction}

<div class="api-body">
<p>Allows a building again for one faction.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>building_key</strong> (<em>string</em>) – Building key (building_levels table).<br><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>remove_settlement_model_override<span class="ignore-header api-args">(key)</span> {#game-remove-settlement-model-override}

<div class="api-body">
<p>Removes a settlement's model override.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>key</strong> (<em>string</em>) – Settlement key (campaign_map_settlements table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing, without an error, if no settlement has this key.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>remove_time_trigger<span class="ignore-header api-args">(id)</span> {#game-remove-time-trigger}

<div class="api-body">
<p>Removes a time trigger by id.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>id</strong> (<em>string</em>) – Time trigger id.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>remove_visibility_trigger<span class="ignore-header api-args">(x, y, faction)</span> {#game-remove-visibility-trigger}

<div class="api-body">
<p>Does nothing: no trigger is removed.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>x</strong> (<em>number</em>) – x position.<br><strong>y</strong> (<em>number</em>) – y position.<br><strong>faction</strong> (<em>string</em>) – Faction key (factions table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Has no effect in this game version.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>render_campaign_to_file<span class="ignore-header api-args">(output_folder, frame_name, fps, motion_blur_frames, duration)</span> {#game-render-campaign-to-file}

<div class="api-body">
<p>Renders the campaign view to image files (for videos).</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>output_folder</strong> (<em>string</em>) – Output folder.<br><strong>frame_name</strong> (<em>string</em>) – Frame file name.<br><strong>fps</strong> (<em>integer</em>) – Frames per second.<br><strong>motion_blur_frames</strong> (<em>integer</em>) – Motion blur frames.<br><strong>duration</strong> (<em>number</em>) – Duration.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>replenish_action_points<span class="ignore-header api-args">(character_string)</span> {#game-replenish-action-points}

<div class="api-body">
<p>Refills a character's action points (movement).</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character_string</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing, without an error, if the character is not found.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>restore_shroud_from_snapshot<span class="ignore-header api-args">()</span> {#game-restore-shroud-from-snapshot}

<div class="api-body">
<p>Restores every faction's shroud from the snapshot taken by take_shroud_snapshot().</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>save_named_value<span class="ignore-header api-args">(name, value, context)</span> {#game-save-named-value}

<div class="api-body">
<p>Saves a named boolean, number or string in the save file. Call it from a SavingGame handler.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>name</strong> (<em>string</em>) – Name to save the value under.<br><strong>value</strong> (<em>boolean</em> | <em>integer</em> | <em>string</em>) – Value to save. Numbers are saved as whole numbers.<br><strong>context</strong> (<em>EVENT</em>) – The SavingGame event context.<br>3 arguments: name, value, context.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Other types (nil, table, ...) save nothing, without an error.</li><li>Numbers are saved as whole numbers: decimals are lost. Save them as strings.</li><li>Pass the SavingGame event context: other values are not checked first. Call it only from a SavingGame handler.</li><li>Outside a save event nothing is written.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>scroll_camera<span class="ignore-header api-args">(time, points)</span> {#game-scroll-camera}

<div class="api-body">
<p>Moves the campaign camera along a path through the given points.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>time</strong> (<em>number</em>) – Duration of the move.<br><strong>points</strong> (<em>table...</em>) – Two or more point tables {x, y, z}.<br>time, then two or more point tables.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>With two identical points the camera does not move.</li><li>time must be the first argument; a non-table value ends the point list.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>scroll_camera_with_direction<span class="ignore-header api-args">(time, points)</span> {#game-scroll-camera-with-direction}

<div class="api-body">
<p>Moves the campaign camera along a path through the given points, with a direction in each point.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>time</strong> (<em>number</em>) – Duration of the move.<br><strong>points</strong> (<em>table...</em>) – Two or more point tables {x, y, z, w}.<br>time, then two or more point tables.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>With two identical points the camera does not move; it only looks at that point.</li><li>time must be the first argument; a non-table value ends the point list.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>seek_exchange<span class="ignore-header api-args">(source_character_string, target_character_string, show_ui, command_queue)</span> {#game-seek-exchange}

<div class="api-body">
<p>Makes a character go to another character to exchange units.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>source_character_string</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.<br><strong>target_character_string</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.<br><strong>show_ui</strong> (<em>boolean</em>) – true: show the exchange screen; false: merge automatically.<br><strong>command_queue</strong> (<em>boolean</em>) – true: queue the order (applied later); false: do it now.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>With command_queue true the exchange is queued, not done at once.</li><li>Does nothing, without an error, if either character is not found.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_ai_uses_human_display_speed<span class="ignore-header api-args">(value)</span> {#game-set-ai-uses-human-display-speed}

<div class="api-body">
<p>Sets whether the AI uses the human display speed.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>value</strong> (<em>boolean</em>) – New setting.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_campaign_ai_force_all_factions_boardering_human_vassals_to_have_invasion_behaviour<span class="ignore-header api-args">(force_all_factions_boardering_human_vassals_to_have_invasion_behaviour)</span> {#game-set-campaign-ai-force-all-factions-boardering-human-vassals-to-have-invasion-behaviour}

<div class="api-body">
<p>Sets whether the campaign AI forces all factions bordering human vassals to have invasion behaviour.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>force_all_factions_boardering_human_vassals_to_have_invasion_behaviour</strong> (<em>boolean</em>) – New setting.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_campaign_ai_force_all_factions_boardering_humans_to_have_invasion_behaviour<span class="ignore-header api-args">(force_all_factions_boardering_humans_to_have_invasion_behaviour)</span> {#game-set-campaign-ai-force-all-factions-boardering-humans-to-have-invasion-behaviour}

<div class="api-body">
<p>Sets whether the campaign AI forces all factions bordering human factions to have invasion behaviour.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>force_all_factions_boardering_humans_to_have_invasion_behaviour</strong> (<em>boolean</em>) – New setting.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_character_experience_disabled<span class="ignore-header api-args">(disabled)</span> {#game-set-character-experience-disabled}

<div class="api-body">
<p>Turns off character experience for the whole campaign (true), or back on (false).</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>disabled</strong> (<em>boolean</em>) – true to turn it off.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_character_immortality<span class="ignore-header api-args">(character_lookup, is_immortal)</span> {#game-set-character-immortality}

<div class="api-body">
<p>Sets whether a character is immortal.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character_lookup</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.<br><strong>is_immortal</strong> (<em>boolean</em>) – true to make the character immortal.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>If no character matches the lookup string, nothing happens and no error is raised.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_character_skill_tier_limit<span class="ignore-header api-args">(tier_limit)</span> {#game-set-character-skill-tier-limit}

<div class="api-body">
<p>Sets the highest skill tier characters can reach, for the whole campaign.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>tier_limit</strong> (<em>integer</em>) – Highest tier.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_character_unique<span class="ignore-header api-args">(character_lookup, is_unique)</span> {#game-set-character-unique}

<div class="api-body">
<p>Marks a character as unique, so that create_force can leave them out when it picks a general.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character_lookup</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.<br><strong>is_unique</strong> (<em>boolean</em>) – true to mark the character, false to remove the mark.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>If no character matches the lookup string, nothing happens and no error is raised.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_event_generation_enabled<span class="ignore-header api-args">(enabled)</span> {#game-set-event-generation-enabled}

<div class="api-body">
<p>Turns random events (dilemmas, incidents, missions) on or off.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>enabled</strong> (<em>boolean</em>) – true to turn them on.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_faction_name_override<span class="ignore-header api-args">(faction_key, string_key)</span> {#game-set-faction-name-override}

<div class="api-body">
<p>Overrides a faction's displayed name with a localisation key.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>string_key</strong> (<em>string</em>) – Localisation key of the new text.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown faction key: nothing happens, no error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_faction_summary_override<span class="ignore-header api-args">(faction_key, string_key)</span> {#game-set-faction-summary-override}

<div class="api-body">
<p>Overrides a faction's displayed summary with a localisation key.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>string_key</strong> (<em>string</em>) – Localisation key of the new text.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown faction key: nothing happens, no error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_general_offered_dilemma_permitted<span class="ignore-header api-args">(permitted)</span> {#game-set-general-offered-dilemma-permitted}

<div class="api-body">
<p>Sets whether the "general offered" dilemma can appear.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>permitted</strong> (<em>boolean</em>) – true to allow it.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_ignore_end_of_turn_public_order<span class="ignore-header api-args">(ignore)</span> {#game-set-ignore-end-of-turn-public-order}

<div class="api-body">
<p>Sets whether public order is ignored at the end of the turn.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>ignore</strong> (<em>boolean</em>) – true to ignore it.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_imperium_level_change_disabled<span class="ignore-header api-args">(disabled)</span> {#game-set-imperium-level-change-disabled}

<div class="api-body">
<p>Turns off imperium level changes for the whole campaign (true), or back on (false).</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>disabled</strong> (<em>boolean</em>) – true to turn it off.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_liberation_options_disabled<span class="ignore-header api-args">(disabled)</span> {#game-set-liberation-options-disabled}

<div class="api-body">
<p>Turns off liberation options for the whole campaign (true), or back on (false).</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>disabled</strong> (<em>boolean</em>) – true to turn it off.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_looting_options_disabled_for_human<span class="ignore-header api-args">(disabled)</span> {#game-set-looting-options-disabled-for-human}

<div class="api-body">
<p>Turns off looting options for human players for the whole campaign (true), or back on (false).</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>disabled</strong> (<em>boolean</em>) – true to turn it off.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_non_scripted_ancillaries_disabled<span class="ignore-header api-args">(disabled)</span> {#game-set-non-scripted-ancillaries-disabled}

<div class="api-body">
<p>Turns off ancillaries not given by script for the whole campaign (true), or back on (false).</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>disabled</strong> (<em>boolean</em>) – true to turn it off.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_non_scripted_traits_disabled<span class="ignore-header api-args">(disabled)</span> {#game-set-non-scripted-traits-disabled}

<div class="api-body">
<p>Turns off traits not given by script for the whole campaign (true), or back on (false).</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>disabled</strong> (<em>boolean</em>) – true to turn it off.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_only_allow_basic_recruit_stance<span class="ignore-header api-args">(enable)</span> {#game-set-only-allow-basic-recruit-stance}

<div class="api-body">
<p>Sets whether only the basic recruitment stance is allowed.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>enable</strong> (<em>boolean</em>) – true to allow only the basic stance.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_public_order_disabled_for_province_for_region<span class="ignore-header api-args">(region_key, is_disabled)</span> {#game-set-public-order-disabled-for-province-for-region}

<div class="api-body">
<p>Disables or enables public order changes for the province that contains a region.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>region_key</strong> (<em>string</em>) – Region key (regions table).<br><strong>is_disabled</strong> (<em>boolean</em>) – true to stop public order changes.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown region key: nothing happens, no error.</li><li>Affects the whole province of the region, not only the region.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_public_order_of_province_for_region<span class="ignore-header api-args">(region_key, value)</span> {#game-set-public-order-of-province-for-region}

<div class="api-body">
<p>Sets the public order of the province that contains a region.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>region_key</strong> (<em>string</em>) – Region key (regions table).<br><strong>value</strong> (<em>integer</em>) – New public order.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown region key: nothing happens, no error.</li><li>The value is not limited to the normal range.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_region_abandoned<span class="ignore-header api-args">(region_key)</span> {#game-set-region-abandoned}

<div class="api-body">
<p>Abandons a region's settlement. Applied at once.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>region_key</strong> (<em>string</em>) – Region key (regions table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown region key or a region that is already abandoned: nothing happens, no error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_tax_disabled<span class="ignore-header api-args">(disabled)</span> {#game-set-tax-disabled}

<div class="api-body">
<p>Turns off tax for the whole campaign (true), or back on (false).</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>disabled</strong> (<em>boolean</em>) – true to turn it off.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_tax_rate<span class="ignore-header api-args">(faction_key, rate)</span> {#game-set-tax-rate}

<div class="api-body">
<p>Sets a faction's tax level.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>rate</strong> (<em>integer</em>) – Tax level from 0 to 4.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The change is queued, not applied at once: right after the call the game can still show the old value.</li><li>Values below 0 become 0 and above 4 become 4, without an error.</li><li>Unknown faction key: nothing happens, no error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_technology_research_disabled<span class="ignore-header api-args">(disabled)</span> {#game-set-technology-research-disabled}

<div class="api-body">
<p>Turns off technology research for the whole campaign (true), or back on (false).</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>disabled</strong> (<em>boolean</em>) – true to turn it off.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_ui_notification_of_victory_disabled<span class="ignore-header api-args">(disabled)</span> {#game-set-ui-notification-of-victory-disabled}

<div class="api-body">
<p>Turns off the UI victory notification for the whole campaign (true), or back on (false).</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>disabled</strong> (<em>boolean</em>) – true to turn it off.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_volume<span class="ignore-header api-args">(volume, volume_type)</span> {#game-set-volume}

<div class="api-body">
<p>Sets a sound volume.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>volume</strong> (<em>integer</em>) – Volume (not negative).<br><strong>volume_type</strong> (<em>integer</em>) – Volume channel id; the valid values are not known.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>set_zoom_limit<span class="ignore-header api-args">(high_zoom, low_zoom)</span> {#game-set-zoom-limit}

<div class="api-body">
<p>Sets how far the campaign camera can zoom. The order of the two values does not matter.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>high_zoom</strong> (<em>number</em>) – One zoom limit.<br><strong>low_zoom</strong> (<em>number</em>) – The other zoom limit.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The unit of the values is not known.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>show_message_event<span class="ignore-header api-args">(faction_key, title, primary_detail, secondary_detail, persistent, index)</span> {#game-show-message-event}

<div class="api-body">
<p>Shows a scripted message in a faction's event feed.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>title</strong> (<em>string</em>) – Localisation key of the title.<br><strong>primary_detail</strong> (<em>string</em>) – Localisation key of the main text.<br><strong>secondary_detail</strong> (<em>string</em>) – Localisation key of the second text.<br><strong>persistent</strong> (<em>boolean</em>) – true: the message stays; false: it disappears.<br><strong>index</strong> (<em>integer</em>) – Event index (not negative).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown faction key: no message, no error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>show_message_event_located<span class="ignore-header api-args">(faction_key, title, primary_detail, secondary_detail, x, y, persistent, index)</span> {#game-show-message-event-located}

<div class="api-body">
<p>Shows a scripted message with a map location in a faction's event feed.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>title</strong> (<em>string</em>) – Localisation key of the title.<br><strong>primary_detail</strong> (<em>string</em>) – Localisation key of the main text.<br><strong>secondary_detail</strong> (<em>string</em>) – Localisation key of the second text.<br><strong>x</strong> (<em>integer</em>) – Logical map x (whole number).<br><strong>y</strong> (<em>integer</em>) – Logical map y (whole number).<br><strong>persistent</strong> (<em>boolean</em>) – true: the message stays; false: it disappears.<br><strong>index</strong> (<em>integer</em>) – Event index (not negative).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown faction key: no message, no error.</li><li>x and y above 65535 give a wrong position.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>show_shroud<span class="ignore-header api-args">(show)</span> {#game-show-shroud}

<div class="api-body">
<p>Shows or hides the shroud (fog of war).</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>show</strong> (<em>boolean</em>) – true to show.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>shown_message<span class="ignore-header api-args">()</span> {#game-shown-message}

<div class="api-body">
<p>Does nothing: always returns false.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Always false.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Cannot be used to check anything.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>shutdown<span class="ignore-header api-args">()</span> {#game-shutdown}

<div class="api-body">
<p>Closes the game at once.</p>
<div class="api-note"><p class="title">Note</p><ul><li>The game closes without saving.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>spawn_character_into_family_tree<span class="ignore-header api-args">(faction, forename_key, family_name_key, clan_name_key, other_name_key, age, male, father_lookup, mother_lookup, is_immortal, art_set_id, make_heir, is_attila_the_hun)</span> {#game-spawn-character-into-family-tree}

<div class="api-body">
<p>Adds a new family member to a faction.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction</strong> (<em>string</em>) – Faction key (factions table).<br><strong>forename_key</strong> (<em>string</em>)<br><strong>family_name_key</strong> (<em>string</em>)<br><strong>clan_name_key</strong> (<em>string</em>)<br><strong>other_name_key</strong> (<em>string</em>)<br><strong>age</strong> (<em>integer</em>) – Age (not negative).<br><strong>male</strong> (<em>boolean</em>)<br><strong>father_lookup</strong> (<em>string</em>)<br><strong>mother_lookup</strong> (<em>string</em>)<br><strong>is_immortal</strong> (<em>boolean</em>)<br><strong>art_set_id</strong> (<em>string</em>)<br><strong>make_heir</strong> (<em>boolean</em>)<br><strong>is_attila_the_hun</strong> (<em>boolean</em>) – Made for Attila; pass false.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The arguments are not checked by this function; what happens with bad values is not known.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>speedup_active<span class="ignore-header api-args">()</span> {#game-speedup-active}

<div class="api-body">
<p>Whether the campaign speed-up is on.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>steal_user_input<span class="ignore-header api-args">(disable)</span> {#game-steal-user-input}

<div class="api-body">
<p>Turns the "steal user input" restriction on or off.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>disable</strong> (<em>boolean</em>) – true to turn it on.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>stop_camera<span class="ignore-header api-args">()</span> {#game-stop-camera}

<div class="api-body">
<p>Cancels the current campaign camera movement.</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>stop_sound<span class="ignore-header api-args">(sound_event)</span> {#game-stop-sound}

<div class="api-body">
<p>Stops a scripted sound event.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>sound_event</strong> (<em>string</em>) – Sound event name.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>stop_user_input<span class="ignore-header api-args">(disable)</span> {#game-stop-user-input}

<div class="api-body">
<p>Blocks or unblocks the player's input.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>disable</strong> (<em>boolean</em>) – true to block.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>take_shroud_snapshot<span class="ignore-header api-args">()</span> {#game-take-shroud-snapshot}

<div class="api-body">
<p>Saves every faction's current shroud, to restore it later with restore_shroud_from_snapshot().</p>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>technology_osmosis_for_playables_enable_all<span class="ignore-header api-args">()</span> {#game-technology-osmosis-for-playables-enable-all}

<div class="api-body">
<p>Turns on technology osmosis for playable factions.</p>
<div class="api-note"><p class="title">Note</p><ul><li>This method can only turn it on.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>technology_osmosis_for_playables_enable_culture<span class="ignore-header api-args">(culture)</span> {#game-technology-osmosis-for-playables-enable-culture}

<div class="api-body">
<p>Turns on technology osmosis for a culture.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>culture</strong> (<em>string</em>) – Culture key (cultures table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown culture key: nothing happens, no error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>toggle_speedup<span class="ignore-header api-args">()</span> {#game-toggle-speedup}

<div class="api-body">
<p>Switches the campaign speed-up on or off.</p>
<div class="api-note"><p class="title">Note</p><ul><li>It toggles, it does not set: call speedup_active() first if you need a known state.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>transfer_region_to_faction<span class="ignore-header api-args">(region_key, faction_key)</span> {#game-transfer-region-to-faction}

<div class="api-body">
<p>Gives a region to a faction. Applied at once.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>region_key</strong> (<em>string</em>) – Region key (regions table).<br><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing, without an error, if: a key is unknown, the faction is dead or rebel, the faction cannot capture territory, or it already owns the region.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>treasury_mod<span class="ignore-header api-args">(faction_key, amount)</span> {#game-treasury-mod}

<div class="api-body">
<p>Adds money to a faction's treasury, or takes it away. Applied at once.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>amount</strong> (<em>integer</em>) – Amount to add; a negative number takes money away.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown faction key: nothing happens, no error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>trigger_custom_dilemma<span class="ignore-header api-args">(faction_key, dilemma_key, first_choice_payload, second_choice_payload)</span> {#game-trigger-custom-dilemma}

<div class="api-body">
<p>Shows a dilemma to a faction at once, with the rewards of the two choices given by script.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>dilemma_key</strong> (<em>string</em>) – Dilemma key (dilemmas table).<br><strong>first_choice_payload</strong> (<em>string</em>) – Payload of the first choice (mission payload syntax).<br><strong>second_choice_payload</strong> (<em>string</em>) – Payload of the second choice.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Does nothing, without an error, if a key is unknown, the dilemma has no choices set up, or a payload cannot be parsed.</li><li>Give exactly one payload per string.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>trigger_custom_mission<span class="ignore-header api-args">(faction_key, mission_def)</span> {#game-trigger-custom-mission}

<div class="api-body">
<p>Gives a faction a mission defined by a script string.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>mission_def</strong> (<em>string</em>) – Mission definition string.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown faction key, or a faction without a mission manager: nothing happens, no error.</li><li>An invalid mission_def is not reported back.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>trigger_dilemma<span class="ignore-header api-args">(faction_key, dilemma_key, fire_immediately)</span> {#game-trigger-dilemma}

<div class="api-body">
<p>Triggers a dilemma for a faction.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>dilemma_key</strong> (<em>string</em>) – Dilemma key (dilemmas table).<br><strong>fire_immediately</strong> (<em>boolean</em>) – true: start it at once; false: after the delay set in the database.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>All 3 arguments are required: with only 2 (as in Attila), nothing happens.</li><li>Unknown faction or dilemma key: nothing happens, no error.</li><li>Nothing is returned, so the script cannot tell whether it fired.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>trigger_incident<span class="ignore-header api-args">(faction_key, incident_key, fire_immediately)</span> {#game-trigger-incident}

<div class="api-body">
<p>Triggers an incident for a faction.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>incident_key</strong> (<em>string</em>) – Incident key (incidents table).<br><strong>fire_immediately</strong> (<em>boolean</em>) – true: start it at once; false: after the delay set in the database.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>All 3 arguments are required: with only 2 (as in Attila), nothing happens.</li><li>Unknown faction or incident key: nothing happens, no error.</li><li>Nothing is returned, so the script cannot tell whether it fired.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>trigger_incident_with_location<span class="ignore-header api-args">(faction_key, incident_key, fire_immediately, x, y)</span> {#game-trigger-incident-with-location}

<div class="api-body">
<p>Triggers an incident for a faction, tied to a place on the map.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>incident_key</strong> (<em>string</em>) – Incident key (incidents table).<br><strong>fire_immediately</strong> (<em>boolean</em>) – true: start it at once; false: after the delay set in the database.<br><strong>x</strong> (<em>integer</em>) – Logical map x.<br><strong>y</strong> (<em>integer</em>) – Logical map y.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>x and y are used only when fire_immediately is true; with false the place is lost.</li><li>Unknown faction or incident key: nothing happens, no error.</li><li>Nothing is returned, so the script cannot tell whether it fired.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>trigger_mission<span class="ignore-header api-args">(faction_key, mission_key, fire_immediately)</span> {#game-trigger-mission}

<div class="api-body">
<p>Triggers a mission for a faction.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>mission_key</strong> (<em>string</em>) – Mission key (missions table).<br><strong>fire_immediately</strong> (<em>boolean</em>) – true: start it at once; false: after the delay set in the database.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>All 3 arguments are required: with only 2 (as in Attila), nothing happens.</li><li>Unknown faction or mission key: nothing happens, no error.</li><li>Nothing is returned, so the script cannot tell whether it fired.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>trigger_music_state<span class="ignore-header api-args">(state, value, flag, text)</span> {#game-trigger-music-state}

<div class="api-body">
<p>Sends a state change to the campaign music.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>state</strong> (<em>string</em>) – Name of the music state.<br><strong>value</strong> (<em>number</em>) – Meaning not known; the game starts from 1.<br><strong>flag</strong> (<em>boolean</em>) – Meaning not known; the game starts from false.<br><strong>text</strong> (<em>string</em>) – Meaning not known.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>All 4 arguments are required.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>unhide_character<span class="ignore-header api-args">(character_lookup, x, y, use_command_queue)</span> {#game-unhide-character}

<div class="api-body">
<p>Brings a hidden character back onto the map at a position.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character_lookup</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.<br><strong>x</strong> (<em>integer</em>) – Logical map x (whole number).<br><strong>y</strong> (<em>integer</em>) – Logical map y (whole number).<br><strong>use_command_queue</strong> (<em>boolean</em>) – Default true: queue it. false: do it now.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>With use_command_queue true the character comes back later, not during the call.</li><li>If no character matches the lookup string, nothing happens and no error is raised.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>unlock_technology<span class="ignore-header api-args">(faction_key, tech_key)</span> {#game-unlock-technology}

<div class="api-body">
<p>Unlocks a technology for a faction. Applied at once.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).<br><strong>tech_key</strong> (<em>string</em>) – Technology key (technologies table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Unknown faction or technology key: nothing happens, no error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>win_next_autoresolve_battle<span class="ignore-header api-args">(faction_key)</span> {#game-win-next-autoresolve-battle}

<div class="api-body">
<p>Forces the result of the current pending battle: the given faction's side wins.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Affects only the battle that is pending now; call it only while a battle is pending. What happens with no pending battle is not confirmed in game.</li><li>Unknown faction key, or a faction not in the battle: nothing happens, no error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">game:</span>zero_action_points<span class="ignore-header api-args">(character_lookup)</span> {#game-zero-action-points}

<div class="api-body">
<p>Sets a character's action points (movement) to zero. Applied at once.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character_lookup</strong> (<em>string</em>) – Character lookup string, e.g. "character_cqi:123". Parts are joined with commas; known keys: character_cqi, faction, forename, surname, type, ability, garrison, x, y, r.</td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>If no character matches the lookup string, nothing happens and no error is raised.</li></ul></div>
</div>

</div>

## GARRISON_RESIDENCE {#garrison-residence-script-interface}

<p class="api-meta"><code>GARRISON_RESIDENCE_SCRIPT_INTERFACE</code> · 16 methods · <a href="#top">back to index</a></p>

A place that can hold a garrison: a settlement or another region slot.

<div class="api-method">

### <span class="ignore-header api-recv">garrison_residence:</span>army<span class="ignore-header api-args">()</span> {#garrison-residence-script-interface-army}

<div class="api-body">
<p>The army garrisoned here.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>NULL_SCRIPT_INTERFACE when there is no army; check has_army() first.</td></tr><tr><th>Return type</th><td><a href="#military-force-script-interface"><em>MILITARY_FORCE_SCRIPT_INTERFACE</em></a> | <a href="#null-script-interface"><em>NULL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Without an army the result is NULL_SCRIPT_INTERFACE: calling any method other than is_null_interface() on it raises a Lua error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">garrison_residence:</span>buildings<span class="ignore-header api-args">()</span> {#garrison-residence-script-interface-buildings}

<div class="api-body">
<p>The buildings here: for a settlement, the buildings in all its slots; for another slot, its one building.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Empty slots are skipped.</td></tr><tr><th>Return type</th><td><a href="#building-list-script-interface"><em>BUILDING_LIST_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">garrison_residence:</span>can_assault<span class="ignore-header api-args">()</span> {#garrison-residence-script-interface-can-assault}

<div class="api-body">
<p>Whether the besieger can assault this place now.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>false when it is not under siege.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">garrison_residence:</span>faction<span class="ignore-header api-args">()</span> {#garrison-residence-script-interface-faction}

<div class="api-body">
<p>The faction that owns this place.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#faction-script-interface"><em>FACTION_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Always returns an object, never NULL_SCRIPT_INTERFACE, so is_null_interface() cannot detect a missing value. Not confirmed in game that it can be missing.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">garrison_residence:</span>has_army<span class="ignore-header api-args">()</span> {#garrison-residence-script-interface-has-army}

<div class="api-body">
<p>Whether an army is garrisoned here.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">garrison_residence:</span>has_navy<span class="ignore-header api-args">()</span> {#garrison-residence-script-interface-has-navy}

<div class="api-body">
<p>Whether a navy is garrisoned here.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">garrison_residence:</span>is_null_interface<span class="ignore-header api-args">()</span> {#garrison-residence-script-interface-is-null-interface}

<div class="api-body">
<p>Always false: only NULL_SCRIPT_INTERFACE answers true.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">garrison_residence:</span>is_settlement<span class="ignore-header api-args">()</span> {#garrison-residence-script-interface-is-settlement}

<div class="api-body">
<p>Whether this place is a settlement.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">garrison_residence:</span>is_slot<span class="ignore-header api-args">()</span> {#garrison-residence-script-interface-is-slot}

<div class="api-body">
<p>Whether this place is a region slot.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">garrison_residence:</span>is_under_siege<span class="ignore-header api-args">()</span> {#garrison-residence-script-interface-is-under-siege}

<div class="api-body">
<p>Whether this place is under siege.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">garrison_residence:</span>model<span class="ignore-header api-args">()</span> {#garrison-residence-script-interface-model}

<div class="api-body">
<p>The campaign model.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#model-script-interface"><em>MODEL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">garrison_residence:</span>navy<span class="ignore-header api-args">()</span> {#garrison-residence-script-interface-navy}

<div class="api-body">
<p>The navy garrisoned here.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>NULL_SCRIPT_INTERFACE when there is no navy; check has_navy() first.</td></tr><tr><th>Return type</th><td><a href="#military-force-script-interface"><em>MILITARY_FORCE_SCRIPT_INTERFACE</em></a> | <a href="#null-script-interface"><em>NULL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Without a navy the result is NULL_SCRIPT_INTERFACE: calling any method other than is_null_interface() on it raises a Lua error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">garrison_residence:</span>region<span class="ignore-header api-args">()</span> {#garrison-residence-script-interface-region}

<div class="api-body">
<p>The region this place is in.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#region-script-interface"><em>REGION_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Always returns an object, never NULL_SCRIPT_INTERFACE, so is_null_interface() cannot detect a missing value. Not confirmed in game that it can be missing.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">garrison_residence:</span>settlement_interface<span class="ignore-header api-args">()</span> {#garrison-residence-script-interface-settlement-interface}

<div class="api-body">
<p>This place as a settlement.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>NULL_SCRIPT_INTERFACE when this place is not a settlement; check is_settlement() first.</td></tr><tr><th>Return type</th><td><a href="#settlement-script-interface"><em>SETTLEMENT_SCRIPT_INTERFACE</em></a> | <a href="#null-script-interface"><em>NULL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">garrison_residence:</span>slot_interface<span class="ignore-header api-args">()</span> {#garrison-residence-script-interface-slot-interface}

<div class="api-body">
<p>This place as a region slot.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>NULL_SCRIPT_INTERFACE when this place is not a slot; check is_slot() first.</td></tr><tr><th>Return type</th><td><a href="#slot-script-interface"><em>SLOT_SCRIPT_INTERFACE</em></a> | <a href="#null-script-interface"><em>NULL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">garrison_residence:</span>unit_count<span class="ignore-header api-args">()</span> {#garrison-residence-script-interface-unit-count}

<div class="api-body">
<p>Number of units in the garrisoned army.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>0 when there is no army.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Counts only the army; units of a garrisoned navy are not included.</li></ul></div>
</div>

</div>

## MILITARY_FORCE_BUILDING_LIST {#military-force-building-list-script-interface}

<p class="api-meta"><code>MILITARY_FORCE_BUILDING_LIST_SCRIPT_INTERFACE</code> · 3 methods · <a href="#top">back to index</a></p>

A list of buildings in a force's own slots (hordes in Attila), returned by military_force:buildings(). Built when buildings() is called; it does not follow later changes to the force.

<div class="api-method">

### <span class="ignore-header api-recv">military_force_building_list:</span>is_empty<span class="ignore-header api-args">()</span> {#military-force-building-list-script-interface-is-empty}

<div class="api-body">
<p>Whether the list has no items.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force_building_list:</span>item_at<span class="ignore-header api-args">(index)</span> {#military-force-building-list-script-interface-item-at}

<div class="api-body">
<p>The item at a 0-based index.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>index</strong> (<em>integer</em>) – From 0 to num_items() - 1.</td></tr><tr><th>Returns</th><td>nil for a negative index or a wrong argument.</td></tr><tr><th>Return type</th><td><a href="#military-force-building-script-interface"><em>MILITARY_FORCE_BUILDING_SCRIPT_INTERFACE</em></a> | <em>nil</em></td></tr></tbody></table>
<div class="api-crash"><p><strong>Crashes the game, or returns a broken object, for an index of num_items() or more: there is no upper bound check.</strong> Loop from 0 to num_items() - 1.</p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force_building_list:</span>num_items<span class="ignore-header api-args">()</span> {#military-force-building-list-script-interface-num-items}

<div class="api-body">
<p>Number of items in the list.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

## MILITARY_FORCE_BUILDING {#military-force-building-script-interface}

<p class="api-meta"><code>MILITARY_FORCE_BUILDING_SCRIPT_INTERFACE</code> · 8 methods · <a href="#top">back to index</a></p>

A building in a force's own slot (hordes in Attila). Obtained from military_force:buildings().

<div class="api-method">

### <span class="ignore-header api-recv">military_force_building:</span>chain<span class="ignore-header api-args">()</span> {#military-force-building-script-interface-chain}

<div class="api-body">
<p>The building's chain key.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>"" if the building has no chain.</td></tr><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force_building:</span>faction<span class="ignore-header api-args">()</span> {#military-force-building-script-interface-faction}

<div class="api-body">
<p>The faction that owns the building.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#faction-script-interface"><em>FACTION_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Always returns a faction object, even if there were no owner, so is_null_interface() cannot detect that case. Not confirmed in game that it happens.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force_building:</span>is_null_interface<span class="ignore-header api-args">()</span> {#military-force-building-script-interface-is-null-interface}

<div class="api-body">
<p>Always false: only NULL_SCRIPT_INTERFACE answers true.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force_building:</span>military_force<span class="ignore-header api-args">()</span> {#military-force-building-script-interface-military-force}

<div class="api-body">
<p>The horde the building belongs to.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#military-force-script-interface"><em>MILITARY_FORCE_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force_building:</span>model<span class="ignore-header api-args">()</span> {#military-force-building-script-interface-model}

<div class="api-body">
<p>The campaign model.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#model-script-interface"><em>MODEL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force_building:</span>name<span class="ignore-header api-args">()</span> {#military-force-building-script-interface-name}

<div class="api-body">
<p>The building's key (building_levels table); the key military_force:building_exists() looks for.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>"" if the building has no level data.</td></tr><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force_building:</span>percent_health<span class="ignore-header api-args">()</span> {#military-force-building-script-interface-percent-health}

<div class="api-body">
<p>The building's health in percent (whole number).</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>0 if the building has no maximum health.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force_building:</span>superchain<span class="ignore-header api-args">()</span> {#military-force-building-script-interface-superchain}

<div class="api-body">
<p>The building's superchain key.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>"" if the building has no chain or superchain.</td></tr><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

## MILITARY_FORCE_LIST {#military-force-list-script-interface}

<p class="api-meta"><code>MILITARY_FORCE_LIST_SCRIPT_INTERFACE</code> · 3 methods · <a href="#top">back to index</a></p>

A list of military forces (MILITARY_FORCE_SCRIPT_INTERFACE). Iterate with num_items() and item_at(0 .. num_items() - 1).

<div class="api-method">

### <span class="ignore-header api-recv">military_force_list:</span>is_empty<span class="ignore-header api-args">()</span> {#military-force-list-script-interface-is-empty}

<div class="api-body">
<p>Whether the list has no items.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force_list:</span>item_at<span class="ignore-header api-args">(index)</span> {#military-force-list-script-interface-item-at}

<div class="api-body">
<p>The item at a 0-based index.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>index</strong> (<em>integer</em>) – From 0 to num_items() - 1.</td></tr><tr><th>Returns</th><td>nil for a negative index or a wrong argument.</td></tr><tr><th>Return type</th><td><a href="#military-force-script-interface"><em>MILITARY_FORCE_SCRIPT_INTERFACE</em></a> | <em>nil</em></td></tr></tbody></table>
<div class="api-crash"><p><strong>Crashes the game, or returns a broken object, for an index of num_items() or more: there is no upper bound check.</strong> Loop from 0 to num_items() - 1.</p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force_list:</span>num_items<span class="ignore-header api-args">()</span> {#military-force-list-script-interface-num-items}

<div class="api-body">
<p>Number of items in the list.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

## MILITARY_FORCE {#military-force-script-interface}

<p class="api-meta"><code>MILITARY_FORCE_SCRIPT_INTERFACE</code> · 21 methods · <a href="#top">back to index</a></p>

An army or a navy on the campaign map, with its general and units.

<div class="api-method">

### <span class="ignore-header api-recv">military_force:</span>active_stance<span class="ignore-header api-args">()</span> {#military-force-script-interface-active-stance}

<div class="api-body">
<p>The stance the force is in.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>The full stance name, e.g. "MILITARY_FORCE_ACTIVE_STANCE_TYPE_AMBUSH". Possible endings: DEFAULT, MARCH, AMBUSH, LAND_RAID, SET_CAMP, MUSTER, DOUBLE_TIME, SEA_RAID, PATROL, ASSEMBLE_FLEET, SETTLE.</td></tr><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force:</span>building_exists<span class="ignore-header api-args">(building_key)</span> {#military-force-script-interface-building-exists}

<div class="api-body">
<p>Whether one of the horde's buildings has the given building level key.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>building_key</strong> (<em>string</em>) – Building level key (building_levels table).</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Returns false, without an error, for a force that is not a horde or a wrong argument.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force:</span>buildings<span class="ignore-header api-args">()</span> {#military-force-script-interface-buildings}

<div class="api-body">
<p>The buildings in the force's own slots (hordes in Attila).</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Empty list for a force that is not a horde; empty slots are skipped.</td></tr><tr><th>Return type</th><td><a href="#military-force-building-list-script-interface"><em>MILITARY_FORCE_BUILDING_LIST_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force:</span>can_activate_stance<span class="ignore-header api-args">(stance)</span> {#military-force-script-interface-can-activate-stance}

<div class="api-body">
<p>Whether the force can switch to the given stance now.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>stance</strong> (<em>string</em>) – Full stance name as returned by active_stance(), e.g. "MILITARY_FORCE_ACTIVE_STANCE_TYPE_AMBUSH"; exact, case-sensitive.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Returns false, without an error, for a short or lower-case name (e.g. "AMBUSH") or a wrong argument.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force:</span>character_list<span class="ignore-header api-args">()</span> {#military-force-script-interface-character-list}

<div class="api-body">
<p>The characters in the force.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#character-list-script-interface"><em>CHARACTER_LIST_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force:</span>command_queue_index<span class="ignore-header api-args">()</span> {#military-force-script-interface-command-queue-index}

<div class="api-body">
<p>The force's index number (CQI), used to refer to it in campaign commands.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force:</span>contains_mercenaries<span class="ignore-header api-args">()</span> {#military-force-script-interface-contains-mercenaries}

<div class="api-body">
<p>Whether any unit of the force was recruited as a mercenary.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force:</span>faction<span class="ignore-header api-args">()</span> {#military-force-script-interface-faction}

<div class="api-body">
<p>The faction that owns the force.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#faction-script-interface"><em>FACTION_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Always returns a faction object, even if there were no owner, so is_null_interface() cannot detect that case. Not confirmed in game that it happens.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force:</span>garrison_residence<span class="ignore-header api-args">()</span> {#military-force-script-interface-garrison-residence}

<div class="api-body">
<p>The settlement or fort the force is garrisoned in.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>NULL_SCRIPT_INTERFACE when the force is not in a garrison; check has_garrison_residence() first.</td></tr><tr><th>Return type</th><td><a href="#garrison-residence-script-interface"><em>GARRISON_RESIDENCE_SCRIPT_INTERFACE</em></a> | <a href="#null-script-interface"><em>NULL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Without a garrison the result is NULL_SCRIPT_INTERFACE: calling any method other than is_null_interface() on it raises a Lua error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force:</span>general_character<span class="ignore-header api-args">()</span> {#military-force-script-interface-general-character}

<div class="api-body">
<p>The force's general.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>NULL_SCRIPT_INTERFACE when the force has no general; check has_general() first.</td></tr><tr><th>Return type</th><td><a href="#character-script-interface"><em>CHARACTER_SCRIPT_INTERFACE</em></a> | <a href="#null-script-interface"><em>NULL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Without a general the result is NULL_SCRIPT_INTERFACE: calling any method other than is_null_interface() on it raises a Lua error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force:</span>has_garrison_residence<span class="ignore-header api-args">()</span> {#military-force-script-interface-has-garrison-residence}

<div class="api-body">
<p>Whether the force is garrisoned in a settlement or fort.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force:</span>has_general<span class="ignore-header api-args">()</span> {#military-force-script-interface-has-general}

<div class="api-body">
<p>Whether the force has a general.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force:</span>is_armed_citizenry<span class="ignore-header api-args">()</span> {#military-force-script-interface-is-armed-citizenry}

<div class="api-body">
<p>Whether the force is the garrison that comes with a settlement, not an army that was recruited.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force:</span>is_army<span class="ignore-header api-args">()</span> {#military-force-script-interface-is-army}

<div class="api-body">
<p>Whether the force is a land force; the exact opposite of is_navy().</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force:</span>is_horde<span class="ignore-header api-args">()</span> {#military-force-script-interface-is-horde}

<div class="api-body">
<p>Whether the force is a horde (it has building slots).</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force:</span>is_navy<span class="ignore-header api-args">()</span> {#military-force-script-interface-is-navy}

<div class="api-body">
<p>Whether the force is a naval force.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force:</span>is_null_interface<span class="ignore-header api-args">()</span> {#military-force-script-interface-is-null-interface}

<div class="api-body">
<p>Always false: only NULL_SCRIPT_INTERFACE answers true.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force:</span>model<span class="ignore-header api-args">()</span> {#military-force-script-interface-model}

<div class="api-body">
<p>The campaign model.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#model-script-interface"><em>MODEL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force:</span>morale<span class="ignore-header api-args">()</span> {#military-force-script-interface-morale}

<div class="api-body">
<p>Morale of the force.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Rounded to a whole number.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force:</span>unit_list<span class="ignore-header api-args">()</span> {#military-force-script-interface-unit-list}

<div class="api-body">
<p>The force's units.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#unit-list-script-interface"><em>UNIT_LIST_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">military_force:</span>upkeep<span class="ignore-header api-args">()</span> {#military-force-script-interface-upkeep}

<div class="api-body">
<p>The force's upkeep, with all upkeep effects applied.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

## MODEL {#model-script-interface}

<p class="api-meta"><code>MODEL_SCRIPT_INTERFACE</code> · 23 methods · <a href="#top">back to index</a></p>

The campaign model: calendar, campaign settings, the world, and lookups of characters, factions and forces by CQI.

<div class="api-method">

### <span class="ignore-header api-recv">model:</span>campaign_ai<span class="ignore-header api-args">()</span> {#model-script-interface-campaign-ai}

<div class="api-body">
<p>The campaign AI.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#campaign-ai-script-interface"><em>CAMPAIGN_AI_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">model:</span>campaign_name<span class="ignore-header api-args">(campaign_name)</span> {#model-script-interface-campaign-name}

<div class="api-body">
<p>Whether the current campaign's key is the given one. Despite the name, it does not return the name.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>campaign_name</strong> (<em>string</em>) – Campaign key to compare with.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Returns a boolean, not a string. A wrong argument returns false without an error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">model:</span>campaign_type<span class="ignore-header api-args">()</span> {#model-script-interface-campaign-type}

<div class="api-body">
<p>The campaign type.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>0 single player, 1 single player short, 2 multiplayer versus, 3 multiplayer versus short, 4 multiplayer co-op, 5 multiplayer co-op short.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">model:</span>character_can_reach_character<span class="ignore-header api-args">(character, target)</span> {#model-script-interface-character-can-reach-character}

<div class="api-body">
<p>Whether the first character can reach the second with the movement points it has left this turn.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>character</strong> (<a href="#character-script-interface"><em>CHARACTER_SCRIPT_INTERFACE</em></a>) – The character that moves.<br><strong>target</strong> (<a href="#character-script-interface"><em>CHARACTER_SCRIPT_INTERFACE</em></a>) – The character to reach.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument count or a non-object argument returns false without an error.</li><li>Passing another kind of object (e.g. a faction) raises a Lua error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">model:</span>character_for_command_queue_index<span class="ignore-header api-args">(cqi)</span> {#model-script-interface-character-for-command-queue-index}

<div class="api-body">
<p>The character with the given CQI.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>cqi</strong> (<em>integer</em>) – Command queue index (CQI); greater than 0.</td></tr><tr><th>Returns</th><td>NULL_SCRIPT_INTERFACE if there is no such character.</td></tr><tr><th>Return type</th><td><a href="#character-script-interface"><em>CHARACTER_SCRIPT_INTERFACE</em></a> | <a href="#null-script-interface"><em>NULL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument or a CQI of 0 or less returns NULL_SCRIPT_INTERFACE without an error. Check the result with is_null_interface().</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">model:</span>date_and_week_in_range<span class="ignore-header api-args">(start_week, start_year, end_week, end_year)</span> {#model-script-interface-date-and-week-in-range}

<div class="api-body">
<p>Whether the current date is between two dates given as week and year (both ends included).</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>start_week</strong> (<em>integer</em>) – Week of the start date.<br><strong>start_year</strong> (<em>integer</em>) – Year of the start date.<br><strong>end_week</strong> (<em>integer</em>) – Week of the end date.<br><strong>end_year</strong> (<em>integer</em>) – Year of the end date.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Note the order: week, year, week, year.</li><li>A wrong argument does not raise an error: the missing values are taken as 0.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">model:</span>date_in_range<span class="ignore-header api-args">(start_year, end_year)</span> {#model-script-interface-date-in-range}

<div class="api-body">
<p>Whether the current year is between two years (both ends included).</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>start_year</strong> (<em>integer</em>) – First year.<br><strong>end_year</strong> (<em>integer</em>) – Last year.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument returns false without an error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">model:</span>difficulty_level<span class="ignore-header api-args">()</span> {#model-script-interface-difficulty-level}

<div class="api-body">
<p>The campaign difficulty chosen by the local player.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>0 if the local faction is not found.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Uses the Lua global LocalFaction (set by CA's campaign scripts) to find the local faction. If it is not set to a valid faction key, the default result is returned.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">model:</span>faction_for_command_queue_index<span class="ignore-header api-args">(cqi)</span> {#model-script-interface-faction-for-command-queue-index}

<div class="api-body">
<p>The faction with the given CQI.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>cqi</strong> (<em>integer</em>) – Command queue index (CQI); greater than 0.</td></tr><tr><th>Returns</th><td>NULL_SCRIPT_INTERFACE if there is no such faction.</td></tr><tr><th>Return type</th><td><a href="#faction-script-interface"><em>FACTION_SCRIPT_INTERFACE</em></a> | <a href="#null-script-interface"><em>NULL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument or a CQI of 0 or less returns NULL_SCRIPT_INTERFACE without an error. Check the result with is_null_interface().</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">model:</span>faction_is_local<span class="ignore-header api-args">(faction)</span> {#model-script-interface-faction-is-local}

<div class="api-body">
<p>Whether the given faction is the one played on this computer.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction</strong> (<em>string</em>) – Faction key.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Uses the Lua global LocalFaction (set by CA's campaign scripts) to find the local faction. If it is not set to a valid faction key, the default result is returned.</li><li>A wrong argument returns false without an error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">model:</span>has_character_command_queue_index<span class="ignore-header api-args">(cqi)</span> {#model-script-interface-has-character-command-queue-index}

<div class="api-body">
<p>Whether a character with the given CQI exists.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>cqi</strong> (<em>integer</em>) – Command queue index (CQI); greater than 0.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument or a CQI of 0 or less returns false without an error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">model:</span>has_faction_command_queue_index<span class="ignore-header api-args">(cqi)</span> {#model-script-interface-has-faction-command-queue-index}

<div class="api-body">
<p>Whether a faction with the given CQI exists.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>cqi</strong> (<em>integer</em>) – Command queue index (CQI); greater than 0.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument or a CQI of 0 or less returns false without an error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">model:</span>has_military_force_command_queue_index<span class="ignore-header api-args">(cqi)</span> {#model-script-interface-has-military-force-command-queue-index}

<div class="api-body">
<p>Whether an army or navy with the given CQI exists.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>cqi</strong> (<em>integer</em>) – Command queue index (CQI); greater than 0.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument or a CQI of 0 or less returns false without an error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">model:</span>is_multiplayer<span class="ignore-header api-args">()</span> {#model-script-interface-is-multiplayer}

<div class="api-body">
<p>Whether this is a multiplayer campaign.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">model:</span>is_null_interface<span class="ignore-header api-args">()</span> {#model-script-interface-is-null-interface}

<div class="api-body">
<p>Always false: only NULL_SCRIPT_INTERFACE answers true.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">model:</span>is_player_turn<span class="ignore-header api-args">()</span> {#model-script-interface-is-player-turn}

<div class="api-body">
<p>Whether it is the local player's turn.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>false if the local faction is not found.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Uses the Lua global LocalFaction (set by CA's campaign scripts) to find the local faction. If it is not set to a valid faction key, the default result is returned.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">model:</span>military_force_for_command_queue_index<span class="ignore-header api-args">(cqi)</span> {#model-script-interface-military-force-for-command-queue-index}

<div class="api-body">
<p>The army or navy with the given CQI.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>cqi</strong> (<em>integer</em>) – Command queue index (CQI); greater than 0.</td></tr><tr><th>Returns</th><td>NULL_SCRIPT_INTERFACE if there is no such force.</td></tr><tr><th>Return type</th><td><a href="#military-force-script-interface"><em>MILITARY_FORCE_SCRIPT_INTERFACE</em></a> | <a href="#null-script-interface"><em>NULL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument or a CQI of 0 or less returns NULL_SCRIPT_INTERFACE without an error. Check the result with is_null_interface().</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">model:</span>pending_battle<span class="ignore-header api-args">()</span> {#model-script-interface-pending-battle}

<div class="api-body">
<p>The pending battle (the battle about to be fought or just fought).</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#pending-battle-script-interface"><em>PENDING_BATTLE_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">model:</span>player_steam_id_is_odd<span class="ignore-header api-args">()</span> {#model-script-interface-player-steam-id-is-odd}

<div class="api-body">
<p>A true/false value computed from the player's Steam ID. Whether it really means "the ID is odd" is not known.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">model:</span>random_percent<span class="ignore-header api-args">(chance)</span> {#model-script-interface-random-percent}

<div class="api-body">
<p>Rolls a random chance: true with the given percent probability.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>chance</strong> (<em>integer</em>) – Chance of true in percent: 0 never, 100 always.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument returns false without an error (it is taken as 0%).</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">model:</span>season<span class="ignore-header api-args">()</span> {#model-script-interface-season}

<div class="api-body">
<p>The current season of the campaign calendar.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>0 spring, 1 summer, 2 autumn, 3 winter.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">model:</span>turn_number<span class="ignore-header api-args">()</span> {#model-script-interface-turn-number}

<div class="api-body">
<p>The current turn number; the first turn is 1.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">model:</span>world<span class="ignore-header api-args">()</span> {#model-script-interface-world}

<div class="api-body">
<p>The campaign world.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#world-script-interface"><em>WORLD_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

## NULL {#null-script-interface}

<p class="api-meta"><code>NULL_SCRIPT_INTERFACE</code> · 1 methods · <a href="#top">back to index</a></p>

What a method returns instead of an object when there is nothing to return, for example the owner of something that has none. It has a single method, so check is_null_interface() before calling any other.

<div class="api-method">

### <span class="ignore-header api-recv">null:</span>is_null_interface<span class="ignore-header api-args">()</span> {#null-script-interface-is-null-interface}

<div class="api-body">
<p>Always true. Other objects have the same method and return false.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

## PENDING_BATTLE {#pending-battle-script-interface}

<p class="api-meta"><code>PENDING_BATTLE_SCRIPT_INTERFACE</code> · 30 methods · <a href="#top">back to index</a></p>

The battle about to be fought, or just fought, on the campaign map: its sides, type, autoresolve odds and results.

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>ambush_battle<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-ambush-battle}

<div class="api-body">
<p>Whether the battle is an ambush.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>attacker<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-attacker}

<div class="api-body">
<p>The attacking side's main character.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>NULL_SCRIPT_INTERFACE when there is none.</td></tr><tr><th>Return type</th><td><a href="#character-script-interface"><em>CHARACTER_SCRIPT_INTERFACE</em></a> | <a href="#null-script-interface"><em>NULL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Check has_attacker() or is_null_interface() first.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>attacker_battle_result<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-attacker-battle-result}

<div class="api-body">
<p>How the battle ended for the attacker.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>One of close_victory, decisive_victory, heroic_victory, pyrrhic_victory, close_defeat, decisive_defeat, crushing_defeat, valiant_defeat; "" before the battle has results and for a draw.</td></tr><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Returns "", not nil, when there is no result. Compare with "".</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>attacker_commander_fought_in_battle<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-attacker-commander-fought-in-battle}

<div class="api-body">
<p>Whether the attacker's commander fought (in melee or with missiles).</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Returns false before the battle has results.</li><li>Does not check that the attacking side has an army and units; the result for an empty side is not confirmed in game.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>attacker_commander_fought_in_melee<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-attacker-commander-fought-in-melee}

<div class="api-body">
<p>Whether the attacker's commander fought in melee.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Returns false before the battle has results.</li><li>Does not check that the attacking side has an army and units; the result for an empty side is not confirmed in game.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>attacker_is_stronger<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-attacker-is-stronger}

<div class="api-body">
<p>Whether autoresolve gives the attacker a better chance to win than the defender.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>false when the chances are equal.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Before autoresolve has calculated the odds both sides are 50, so this returns false.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>attacker_strength<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-attacker-strength}

<div class="api-body">
<p>The attacker's chance to win in autoresolve, in percent.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>0 to 100; 50 before autoresolve has calculated the odds.</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>This is the autoresolve win chance, not the size of the army.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>battle_type<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-battle-type}

<div class="api-body">
<p>The battle type.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>One of land_normal, land_ambush, land_bridge, fort_standard, fort_sally, fort_relief, settlement_standard, settlement_sally, settlement_relief, settlement_unfortified, town_normal, naval_normal, naval_blockade, naval_breakout, port_assault, battle_arena, unspecified, coastal_battle, unfortified_port; "error" for an unknown type.</td></tr><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>contested_garrison<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-contested-garrison}

<div class="api-body">
<p>The settlement or fort the battle is fought over.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>NULL_SCRIPT_INTERFACE when the battle is not over a settlement or fort.</td></tr><tr><th>Return type</th><td><a href="#garrison-residence-script-interface"><em>GARRISON_RESIDENCE_SCRIPT_INTERFACE</em></a> | <a href="#null-script-interface"><em>NULL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Check has_contested_garrison() first.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>defender<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-defender}

<div class="api-body">
<p>The defending side's main character.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>NULL_SCRIPT_INTERFACE when there is none.</td></tr><tr><th>Return type</th><td><a href="#character-script-interface"><em>CHARACTER_SCRIPT_INTERFACE</em></a> | <a href="#null-script-interface"><em>NULL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Check has_defender() or is_null_interface() first.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>defender_battle_result<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-defender-battle-result}

<div class="api-body">
<p>How the battle ended for the defender.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>One of close_victory, decisive_victory, heroic_victory, pyrrhic_victory, close_defeat, decisive_defeat, crushing_defeat, valiant_defeat; "" before the battle has results and for a draw.</td></tr><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Returns "", not nil, when there is no result. Compare with "".</li><li>Does not check that the battle results have a defending side.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>defender_commander_fought_in_battle<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-defender-commander-fought-in-battle}

<div class="api-body">
<p>Whether the defender's commander fought (in melee or with missiles).</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Returns false before the battle has results.</li><li>Does not check that the defending side has an army and units; the result for an empty side is not confirmed in game.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>defender_commander_fought_in_melee<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-defender-commander-fought-in-melee}

<div class="api-body">
<p>Whether the defender's commander fought in melee.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Returns false before the battle has results.</li><li>Does not check that the defending side has an army and units; the result for an empty side is not confirmed in game.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>defender_strength<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-defender-strength}

<div class="api-body">
<p>The defender's chance to win in autoresolve, in percent.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>0 to 100; 50 before autoresolve has calculated the odds.</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>This is the autoresolve win chance, not the size of the army.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>failed_ambush_battle<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-failed-ambush-battle}

<div class="api-body">
<p>Whether the battle comes from a failed ambush.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>has_attacker<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-has-attacker}

<div class="api-body">
<p>Whether the battle has a main attacking character.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>has_contested_garrison<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-has-contested-garrison}

<div class="api-body">
<p>Whether the battle is fought over a settlement or fort.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>has_defender<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-has-defender}

<div class="api-body">
<p>Whether the battle has a main defending character.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>is_active<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-is-active}

<div class="api-body">
<p>Whether the battle is in progress (set up but not yet complete).</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>is_null_interface<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-is-null-interface}

<div class="api-body">
<p>Always false: only NULL_SCRIPT_INTERFACE answers true.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>model<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-model}

<div class="api-body">
<p>The campaign model.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#model-script-interface"><em>MODEL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>naval_battle<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-naval-battle}

<div class="api-body">
<p>Whether every general on both sides is at sea.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Also true when there are no generals at all.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A battle between an army and a fleet returns false. Use battle_type() to tell naval battle types apart.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>night_battle<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-night-battle}

<div class="api-body">
<p>Whether the battle is fought at night.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>percentage_of_attacker_killed<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-percentage-of-attacker-killed}

<div class="api-body">
<p>Meant to be the share of attacking soldiers killed, in percent; broken (see note).</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>0 before the battle has results.</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Broken: the division is done on whole numbers, so the result is 100 if the side lost any soldier and 0 if it lost none. Count soldiers yourself if you need the real share.</li><li>0 before results exist, so it does not tell whether the battle was fought.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>percentage_of_attacker_routed<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-percentage-of-attacker-routed}

<div class="api-body">
<p>Meant to be the share of attacking units that routed; broken (see note).</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>0 before the battle has results.</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Broken and inverted: it gives the share of units that did NOT rout, from 0 to 1 (not a percentage), and because the division is done on whole numbers it is 1 unless every unit routed (then 0).</li><li>0 before results exist, the same value as when every unit routed.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>percentage_of_defender_killed<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-percentage-of-defender-killed}

<div class="api-body">
<p>Meant to be the share of defending soldiers killed, in percent; broken (see note).</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>0 before the battle has results.</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Broken: the division is done on whole numbers, so the result is 100 if the side lost any soldier and 0 if it lost none. Count soldiers yourself if you need the real share.</li><li>0 before results exist, so it does not tell whether the battle was fought.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>percentage_of_defender_routed<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-percentage-of-defender-routed}

<div class="api-body">
<p>Meant to be the share of defending units that routed; broken (see note).</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>0 before the battle has results.</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Broken and inverted: it gives the share of units that did NOT rout, from 0 to 1 (not a percentage), and because the division is done on whole numbers it is 1 unless every unit routed (then 0).</li><li>0 before results exist, the same value as when every unit routed.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>secondary_attackers<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-secondary-attackers}

<div class="api-body">
<p>The other characters on the attacking side.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Empty when nobody joined. The main attacker is not in it.</td></tr><tr><th>Return type</th><td><a href="#character-list-script-interface"><em>CHARACTER_LIST_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>secondary_defenders<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-secondary-defenders}

<div class="api-body">
<p>The other characters on the defending side.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Empty when nobody joined. The main defender is not in it.</td></tr><tr><th>Return type</th><td><a href="#character-list-script-interface"><em>CHARACTER_LIST_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">pending_battle:</span>seige_battle<span class="ignore-header api-args">()</span> {#pending-battle-script-interface-seige-battle}

<div class="api-body">
<p>Whether the battle is an assault on a settlement (walled or not). The name is misspelled ("seige") in the game.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>false for sally-outs, relief battles, fort battles and port assaults; use battle_type() for those.</li></ul></div>
</div>

</div>

## REGION_LIST {#region-list-script-interface}

<p class="api-meta"><code>REGION_LIST_SCRIPT_INTERFACE</code> · 3 methods · <a href="#top">back to index</a></p>

A list of regions (REGION_SCRIPT_INTERFACE). Iterate with num_items() and item_at(0 .. num_items() - 1).

<div class="api-method">

### <span class="ignore-header api-recv">region_list:</span>is_empty<span class="ignore-header api-args">()</span> {#region-list-script-interface-is-empty}

<div class="api-body">
<p>Whether the list has no items.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region_list:</span>item_at<span class="ignore-header api-args">(index)</span> {#region-list-script-interface-item-at}

<div class="api-body">
<p>The item at a 0-based index.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>index</strong> (<em>integer</em>) – From 0 to num_items() - 1.</td></tr><tr><th>Returns</th><td>nil for a negative index or a wrong argument.</td></tr><tr><th>Return type</th><td><a href="#region-script-interface"><em>REGION_SCRIPT_INTERFACE</em></a> | <em>nil</em></td></tr></tbody></table>
<div class="api-crash"><p><strong>Crashes the game, or returns a broken object, for an index of num_items() or more: there is no upper bound check.</strong> Loop from 0 to num_items() - 1.</p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region_list:</span>num_items<span class="ignore-header api-args">()</span> {#region-list-script-interface-num-items}

<div class="api-body">
<p>Number of items in the list.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

## REGION_MANAGER {#region-manager-script-interface}

<p class="api-meta"><code>REGION_MANAGER_SCRIPT_INTERFACE</code> · 8 methods · <a href="#top">back to index</a></p>

Looks up regions, settlements and building slots.

<div class="api-method">

### <span class="ignore-header api-recv">region_manager:</span>faction_region_list<span class="ignore-header api-args">(faction_key)</span> {#region-manager-script-interface-faction-region-list}

<div class="api-body">
<p>The regions owned by the given faction.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).</td></tr><tr><th>Returns</th><td>nil when the faction key is unknown or the argument is wrong.</td></tr><tr><th>Return type</th><td><a href="#region-list-script-interface"><em>REGION_LIST_SCRIPT_INTERFACE</em></a> | <em>nil</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Returns nil (not an empty list) for an unknown faction key or a wrong argument; calling :num_items() on nil raises a Lua error. Check for nil.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region_manager:</span>is_null_interface<span class="ignore-header api-args">()</span> {#region-manager-script-interface-is-null-interface}

<div class="api-body">
<p>Always false: only NULL_SCRIPT_INTERFACE answers true.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region_manager:</span>model<span class="ignore-header api-args">()</span> {#region-manager-script-interface-model}

<div class="api-body">
<p>The campaign model.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#model-script-interface"><em>MODEL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region_manager:</span>region_by_key<span class="ignore-header api-args">(region_key)</span> {#region-manager-script-interface-region-by-key}

<div class="api-body">
<p>The region with the given key.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>region_key</strong> (<em>string</em>) – Region key (regions table).</td></tr><tr><th>Returns</th><td>NULL_SCRIPT_INTERFACE when no region has this key.</td></tr><tr><th>Return type</th><td><a href="#region-script-interface"><em>REGION_SCRIPT_INTERFACE</em></a> | <a href="#null-script-interface"><em>NULL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>An unknown key returns NULL_SCRIPT_INTERFACE; check is_null_interface() before using the result.</li><li>A wrong argument returns NULL_SCRIPT_INTERFACE without an error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region_manager:</span>region_list<span class="ignore-header api-args">()</span> {#region-manager-script-interface-region-list}

<div class="api-body">
<p>All regions.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#region-list-script-interface"><em>REGION_LIST_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region_manager:</span>resource_exists_anywhere<span class="ignore-header api-args">(resource_key)</span> {#region-manager-script-interface-resource-exists-anywhere}

<div class="api-body">
<p>Meant to tell whether a resource exists in any region; broken, always returns false.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>resource_key</strong> (<em>string</em>) – Resource key (resources table); ignored.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Always false, even if the resource exists. Check the regions yourself instead.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region_manager:</span>settlement_by_key<span class="ignore-header api-args">(settlement_key)</span> {#region-manager-script-interface-settlement-by-key}

<div class="api-body">
<p>The settlement with the given key.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>settlement_key</strong> (<em>string</em>) – Settlement key.</td></tr><tr><th>Returns</th><td>NULL_SCRIPT_INTERFACE when no settlement has this key.</td></tr><tr><th>Return type</th><td><a href="#settlement-script-interface"><em>SETTLEMENT_SCRIPT_INTERFACE</em></a> | <a href="#null-script-interface"><em>NULL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>An unknown key returns NULL_SCRIPT_INTERFACE; check is_null_interface() before using the result.</li><li>A wrong argument returns NULL_SCRIPT_INTERFACE without an error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region_manager:</span>slot_by_key<span class="ignore-header api-args">(slot_key)</span> {#region-manager-script-interface-slot-by-key}

<div class="api-body">
<p>The building slot with the given key.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>slot_key</strong> (<em>string</em>) – Slot key, as returned by slot:name().</td></tr><tr><th>Returns</th><td>NULL_SCRIPT_INTERFACE when no slot has this key.</td></tr><tr><th>Return type</th><td><a href="#slot-script-interface"><em>SLOT_SCRIPT_INTERFACE</em></a> | <a href="#null-script-interface"><em>NULL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>An unknown key returns NULL_SCRIPT_INTERFACE; check is_null_interface() before using the result.</li><li>A wrong argument returns NULL_SCRIPT_INTERFACE without an error.</li></ul></div>
</div>

</div>

## REGION {#region-script-interface}

<p class="api-meta"><code>REGION_SCRIPT_INTERFACE</code> · 25 methods · <a href="#top">back to index</a></p>

A region on the campaign map: its settlement, buildings, slots, owner and province.

<div class="api-method">

### <span class="ignore-header api-recv">region:</span>adjacent_region_list<span class="ignore-header api-args">()</span> {#region-script-interface-adjacent-region-list}

<div class="api-body">
<p>The regions adjacent to this one.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#region-list-script-interface"><em>REGION_LIST_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region:</span>building_exists<span class="ignore-header api-args">(building_key)</span> {#region-script-interface-building-exists}

<div class="api-body">
<p>Whether a building with the given key stands in the region.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>building_key</strong> (<em>string</em>) – Building key (building_levels table).</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument returns false without an error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region:</span>building_superchain_exists<span class="ignore-header api-args">(superchain_key)</span> {#region-script-interface-building-superchain-exists}

<div class="api-body">
<p>Whether a building of the given superchain stands in the region.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>superchain_key</strong> (<em>string</em>) – Building superchain key.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument returns false without an error.</li></ul></div>
<div class="api-crash"><p><strong>Can crash the game if a building in the region has no chain data (not confirmed in game that this happens).</strong></p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region:</span>garrison_residence<span class="ignore-header api-args">()</span> {#region-script-interface-garrison-residence}

<div class="api-body">
<p>The region's settlement, as a garrisoned place.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>The same settlement that settlement() returns.</td></tr><tr><th>Return type</th><td><a href="#garrison-residence-script-interface"><em>GARRISON_RESIDENCE_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region:</span>governor<span class="ignore-header api-args">()</span> {#region-script-interface-governor}

<div class="api-body">
<p>The governor of the region's province.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#character-script-interface"><em>CHARACTER_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-crash"><p><strong>With no governor the result is an empty character object, not NULL_SCRIPT_INTERFACE; calling methods on it can crash the game.</strong> Call has_governor() first.</p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region:</span>has_governor<span class="ignore-header api-args">()</span> {#region-script-interface-has-governor}

<div class="api-body">
<p>Whether the region's province has a governor.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region:</span>is_null_interface<span class="ignore-header api-args">()</span> {#region-script-interface-is-null-interface}

<div class="api-body">
<p>Always false: only NULL_SCRIPT_INTERFACE answers true.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region:</span>is_province_capital<span class="ignore-header api-args">()</span> {#region-script-interface-is-province-capital}

<div class="api-body">
<p>Whether the region is the capital of its province.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region:</span>last_building_constructed_key<span class="ignore-header api-args">()</span> {#region-script-interface-last-building-constructed-key}

<div class="api-body">
<p>Key of the last building built in the region.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region:</span>majority_religion<span class="ignore-header api-args">()</span> {#region-script-interface-majority-religion}

<div class="api-body">
<p>The most common religion in the region's province, as counted at the start of the turn.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Religion key; "" if there is none.</td></tr><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Not checked that the region belongs to a province; the result for such a region is not confirmed in game.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region:</span>majority_religion_percentage<span class="ignore-header api-args">()</span> {#region-script-interface-majority-religion-percentage}

<div class="api-body">
<p>Share of the most common religion in the region's province, in percent, as counted at the start of the turn.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Not checked that the region belongs to a province; the result for such a region is not confirmed in game.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region:</span>model<span class="ignore-header api-args">()</span> {#region-script-interface-model}

<div class="api-body">
<p>The campaign model.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#model-script-interface"><em>MODEL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region:</span>name<span class="ignore-header api-args">()</span> {#region-script-interface-name}

<div class="api-body">
<p>The region's key.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Region key (regions table).</td></tr><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region:</span>num_buildings<span class="ignore-header api-args">()</span> {#region-script-interface-num-buildings}

<div class="api-body">
<p>Number of buildings in the region.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region:</span>owning_faction<span class="ignore-header api-args">()</span> {#region-script-interface-owning-faction}

<div class="api-body">
<p>The faction that owns the region.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#faction-script-interface"><em>FACTION_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-crash"><p><strong>If the region has no owner, the result is an empty faction object, not NULL_SCRIPT_INTERFACE; calling methods on it can crash the game.</strong></p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region:</span>province_name<span class="ignore-header api-args">()</span> {#region-script-interface-province-name}

<div class="api-body">
<p>The key of the region's province.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region:</span>public_order<span class="ignore-header api-args">()</span> {#region-script-interface-public-order}

<div class="api-body">
<p>Current public order in the region's province.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region:</span>region_wealth_change_percent<span class="ignore-header api-args">()</span> {#region-script-interface-region-wealth-change-percent}

<div class="api-body">
<p>The region's wealth change, in percent.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region:</span>resource_exists<span class="ignore-header api-args">(resource_key)</span> {#region-script-interface-resource-exists}

<div class="api-body">
<p>Meant to tell whether the region has a resource; broken, always returns false.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>resource_key</strong> (<em>string</em>) – Resource key (resources table).</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Always false, even if the resource exists. Do not use it.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region:</span>sanitation<span class="ignore-header api-args">()</span> {#region-script-interface-sanitation}

<div class="api-body">
<p>Total sanitation of the region.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region:</span>settlement<span class="ignore-header api-args">()</span> {#region-script-interface-settlement}

<div class="api-body">
<p>The region's settlement.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#settlement-script-interface"><em>SETTLEMENT_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region:</span>slot_list<span class="ignore-header api-args">()</span> {#region-script-interface-slot-list}

<div class="api-body">
<p>All building slots of the region, including empty ones.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#slot-list-script-interface"><em>SLOT_LIST_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region:</span>slot_type_exists<span class="ignore-header api-args">(slot_key)</span> {#region-script-interface-slot-type-exists}

<div class="api-body">
<p>Whether the region has a slot of the given slot type.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>slot_key</strong> (<em>string</em>) – Slot type key.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument returns false without an error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region:</span>squalor<span class="ignore-header api-args">()</span> {#region-script-interface-squalor}

<div class="api-body">
<p>Total squalor of the region.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">region:</span>town_wealth_growth<span class="ignore-header api-args">()</span> {#region-script-interface-town-wealth-growth}

<div class="api-body">
<p>The region's town wealth growth.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

## SETTLEMENT {#settlement-script-interface}

<p class="api-meta"><code>SETTLEMENT_SCRIPT_INTERFACE</code> · 11 methods · <a href="#top">back to index</a></p>

A settlement on the campaign map: its position, owner, region, building slots and the force garrisoned in it.

<div class="api-method">

### <span class="ignore-header api-recv">settlement:</span>commander<span class="ignore-header api-args">()</span> {#settlement-script-interface-commander}

<div class="api-body">
<p>The general of the army stationed in the settlement.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>NULL_SCRIPT_INTERFACE when there is no army or it has no general; check has_commander() first.</td></tr><tr><th>Return type</th><td><a href="#character-script-interface"><em>CHARACTER_SCRIPT_INTERFACE</em></a> | <a href="#null-script-interface"><em>NULL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Without a commander the result is NULL_SCRIPT_INTERFACE: calling any method other than is_null_interface() on it raises a Lua error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">settlement:</span>display_position_x<span class="ignore-header api-args">()</span> {#settlement-script-interface-display-position-x}

<div class="api-body">
<p>X position on the campaign map where the settlement is drawn.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Decimal number.</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">settlement:</span>display_position_y<span class="ignore-header api-args">()</span> {#settlement-script-interface-display-position-y}

<div class="api-body">
<p>Y position on the campaign map where the settlement is drawn.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>Decimal number.</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">settlement:</span>faction<span class="ignore-header api-args">()</span> {#settlement-script-interface-faction}

<div class="api-body">
<p>The faction that owns the settlement.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#faction-script-interface"><em>FACTION_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Always returns a faction object, even if there were no owner, so is_null_interface() cannot detect that case. Not confirmed in game that it happens.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">settlement:</span>has_commander<span class="ignore-header api-args">()</span> {#settlement-script-interface-has-commander}

<div class="api-body">
<p>Whether an army with a general is stationed in the settlement.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">settlement:</span>is_null_interface<span class="ignore-header api-args">()</span> {#settlement-script-interface-is-null-interface}

<div class="api-body">
<p>Always false: only NULL_SCRIPT_INTERFACE answers true.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">settlement:</span>logical_position_x<span class="ignore-header api-args">()</span> {#settlement-script-interface-logical-position-x}

<div class="api-body">
<p>X of the settlement's logical position on the campaign map (whole number). display_position_x() gives where it is drawn.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">settlement:</span>logical_position_y<span class="ignore-header api-args">()</span> {#settlement-script-interface-logical-position-y}

<div class="api-body">
<p>Y of the settlement's logical position on the campaign map (whole number). display_position_y() gives where it is drawn.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">settlement:</span>model<span class="ignore-header api-args">()</span> {#settlement-script-interface-model}

<div class="api-body">
<p>The campaign model.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#model-script-interface"><em>MODEL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">settlement:</span>region<span class="ignore-header api-args">()</span> {#settlement-script-interface-region}

<div class="api-body">
<p>The region the settlement belongs to.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#region-script-interface"><em>REGION_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">settlement:</span>slot_list<span class="ignore-header api-args">()</span> {#settlement-script-interface-slot-list}

<div class="api-body">
<p>The settlement's building slots.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#slot-list-script-interface"><em>SLOT_LIST_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

## SLOT_LIST {#slot-list-script-interface}

<p class="api-meta"><code>SLOT_LIST_SCRIPT_INTERFACE</code> · 5 methods · <a href="#top">back to index</a></p>

A list of building slots (SLOT_SCRIPT_INTERFACE). Iterate with num_items() and item_at(0 .. num_items() - 1).

<div class="api-method">

### <span class="ignore-header api-recv">slot_list:</span>buliding_type_exists<span class="ignore-header api-args">(building_key)</span> {#slot-list-script-interface-buliding-type-exists}

<div class="api-body">
<p>Whether any slot in the list holds a building with the given key.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>building_key</strong> (<em>string</em>) – Building key (building_levels table).</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>The name is misspelled in the game: call buliding_type_exists, not building_type_exists.</li><li>A wrong argument returns false, the same as "not found", without an error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">slot_list:</span>is_empty<span class="ignore-header api-args">()</span> {#slot-list-script-interface-is-empty}

<div class="api-body">
<p>Whether the list has no items.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">slot_list:</span>item_at<span class="ignore-header api-args">(index)</span> {#slot-list-script-interface-item-at}

<div class="api-body">
<p>The item at a 0-based index.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>index</strong> (<em>integer</em>) – From 0 to num_items() - 1.</td></tr><tr><th>Returns</th><td>nil for a negative index or a wrong argument.</td></tr><tr><th>Return type</th><td><a href="#slot-script-interface"><em>SLOT_SCRIPT_INTERFACE</em></a> | <em>nil</em></td></tr></tbody></table>
<div class="api-crash"><p><strong>Crashes the game, or returns a broken object, for an index of num_items() or more: there is no upper bound check.</strong> Loop from 0 to num_items() - 1.</p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">slot_list:</span>num_items<span class="ignore-header api-args">()</span> {#slot-list-script-interface-num-items}

<div class="api-body">
<p>Number of items in the list.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">slot_list:</span>slot_type_exists<span class="ignore-header api-args">(slot_key)</span> {#slot-list-script-interface-slot-type-exists}

<div class="api-body">
<p>Whether any slot in the list has the given slot type key.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>slot_key</strong> (<em>string</em>) – Slot type key.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument returns false, the same as "not found", without an error.</li></ul></div>
</div>

</div>

## SLOT {#slot-script-interface}

<p class="api-meta"><code>SLOT_SCRIPT_INTERFACE</code> · 8 methods · <a href="#top">back to index</a></p>

A building slot of a region or settlement.

<div class="api-method">

### <span class="ignore-header api-recv">slot:</span>building<span class="ignore-header api-args">()</span> {#slot-script-interface-building}

<div class="api-body">
<p>The building in the slot.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>NULL_SCRIPT_INTERFACE for an empty slot; check has_building() first.</td></tr><tr><th>Return type</th><td><a href="#building-script-interface"><em>BUILDING_SCRIPT_INTERFACE</em></a> | <a href="#null-script-interface"><em>NULL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Without a building the result is NULL_SCRIPT_INTERFACE: calling any method other than is_null_interface() on it raises a Lua error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">slot:</span>faction<span class="ignore-header api-args">()</span> {#slot-script-interface-faction}

<div class="api-body">
<p>The faction that owns the slot.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#faction-script-interface"><em>FACTION_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Always returns a faction object, even if there were no owner, so is_null_interface() cannot detect that case. Not confirmed in game that it happens.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">slot:</span>has_building<span class="ignore-header api-args">()</span> {#slot-script-interface-has-building}

<div class="api-body">
<p>Whether the slot holds a building.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">slot:</span>is_null_interface<span class="ignore-header api-args">()</span> {#slot-script-interface-is-null-interface}

<div class="api-body">
<p>Always false: only NULL_SCRIPT_INTERFACE answers true.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">slot:</span>model<span class="ignore-header api-args">()</span> {#slot-script-interface-model}

<div class="api-body">
<p>The campaign model.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#model-script-interface"><em>MODEL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">slot:</span>name<span class="ignore-header api-args">()</span> {#slot-script-interface-name}

<div class="api-body">
<p>The slot's key.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">slot:</span>region<span class="ignore-header api-args">()</span> {#slot-script-interface-region}

<div class="api-body">
<p>The region the slot belongs to.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#region-script-interface"><em>REGION_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">slot:</span>type<span class="ignore-header api-args">()</span> {#slot-script-interface-type}

<div class="api-body">
<p>The slot's type key.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

## UIComponent {#uicomponent}

<p class="api-meta"><code>UIComponent</code> · Method names only, from the engine dump; not yet read from the game's code. <a href="#top">back to index</a></p>

<div class="api-methods names">
<span>Address</span>
<span>Adopt</span>
<span>AttachCustomControl</span>
<span>Bounds</span>
<span>CallbackId</span>
<span>ChildCount</span>
<span>ClearSound</span>
<span>CreateComponent</span>
<span>CurrentAnimationId</span>
<span>CurrentState</span>
<span>CurrentStateUI</span>
<span>DestroyChildren</span>
<span>Dimensions</span>
<span>Divorce</span>
<span>DockingPoint</span>
<span>Find</span>
<span>FindPositionIntoCurrentText</span>
<span>FindTextSnapPosition</span>
<span>ForceEvent</span>
<span>GetProperty</span>
<span>GetStateText</span>
<span>GetStateTextDetails</span>
<span>GetTooltipText</span>
<span>GlobalExists</span>
<span>HasInterface</span>
<span>Height</span>
<span>Highlight</span>
<span>Id</span>
<span>InterfaceFunction</span>
<span>IsCharPrintable</span>
<span>IsDragged</span>
<span>IsInteractive</span>
<span>IsMouseOverChildren</span>
<span>IsMoveable</span>
<span>Layout</span>
<span>LockPriority</span>
<span>LuaCall</span>
<span>MoveTo</span>
<span>Opacity</span>
<span>Parent</span>
<span>PopulateTextures</span>
<span>Position</span>
<span>Priority</span>
<span>PropagateImageColour</span>
<span>PropagateOpacity</span>
<span>PropagatePriority</span>
<span>PropagateVisibility</span>
<span>ReorderChildren</span>
<span>Resize</span>
<span>RestoreUIHeirarchy</span>
<span>RunScript</span>
<span>SaveUIHeirarchy</span>
<span>SequentialFind</span>
<span>SetDisabled</span>
<span>SetDockingPoint</span>
<span>SetDragged</span>
<span>SetEventCallback</span>
<span>SetGlobal</span>
<span>SetImageColour</span>
<span>SetImageRotation</span>
<span>SetInteractive</span>
<span>SetMoveable</span>
<span>SetOpacity</span>
<span>SetProperty</span>
<span>SetState</span>
<span>SetStateColours</span>
<span>SetStateText</span>
<span>SetStateTextDetails</span>
<span>SetStateTextXOffset</span>
<span>SetTooltipText</span>
<span>SetTooltipTextWithRLSKey</span>
<span>SetVisible</span>
<span>ShaderTechniqueGet</span>
<span>ShaderTechniqueSet</span>
<span>ShaderVarsGet</span>
<span>ShaderVarsSet</span>
<span>SimulateClick</span>
<span>SimulateKey</span>
<span>SimulateLClick</span>
<span>SimulateMouseMove</span>
<span>SimulateMouseOff</span>
<span>SimulateMouseOn</span>
<span>SimulateRClick</span>
<span>StealInputFocus</span>
<span>StealShortcutKey</span>
<span>TextDimensions</span>
<span>TextShaderTechniqueSet</span>
<span>TextShaderVarsGet</span>
<span>TextShaderVarsSet</span>
<span>TriggerAnimation</span>
<span>TriggerShortcut</span>
<span>UnLockPriority</span>
<span>Visible</span>
<span>Width</span>
<span>WidthOfTextLine</span>
<span>new</span>
</div>

## UNIT_LIST {#unit-list-script-interface}

<p class="api-meta"><code>UNIT_LIST_SCRIPT_INTERFACE</code> · 4 methods · <a href="#top">back to index</a></p>

A list of units (UNIT_SCRIPT_INTERFACE). Iterate with num_items() and item_at(0 .. num_items() - 1).

<div class="api-method">

### <span class="ignore-header api-recv">unit_list:</span>has_unit<span class="ignore-header api-args">(unit_key)</span> {#unit-list-script-interface-has-unit}

<div class="api-body">
<p>Whether any unit in the list has the given unit key.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>unit_key</strong> (<em>string</em>) – Unit key (main_units table).</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument returns false, the same as "not found", without an error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_list:</span>is_empty<span class="ignore-header api-args">()</span> {#unit-list-script-interface-is-empty}

<div class="api-body">
<p>Whether the list has no items.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_list:</span>item_at<span class="ignore-header api-args">(index)</span> {#unit-list-script-interface-item-at}

<div class="api-body">
<p>The item at a 0-based index.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>index</strong> (<em>integer</em>) – From 0 to num_items() - 1.</td></tr><tr><th>Returns</th><td>nil for a negative index or a wrong argument.</td></tr><tr><th>Return type</th><td><a href="#unit-script-interface"><em>UNIT_SCRIPT_INTERFACE</em></a> | <em>nil</em></td></tr></tbody></table>
<div class="api-crash"><p><strong>Crashes the game, or returns a broken object, for an index of num_items() or more: there is no upper bound check.</strong> Loop from 0 to num_items() - 1.</p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit_list:</span>num_items<span class="ignore-header api-args">()</span> {#unit-list-script-interface-num-items}

<div class="api-body">
<p>Number of items in the list.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

## UNIT {#unit-script-interface}

<p class="api-meta"><code>UNIT_SCRIPT_INTERFACE</code> · 17 methods · <a href="#top">back to index</a></p>

A unit in a military force on the campaign map.

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>can_upgrade_unit<span class="ignore-header api-args">()</span> {#unit-script-interface-can-upgrade-unit}

<div class="api-body">
<p>Whether a technology upgrade can be applied to the unit right now.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>false does not mean there is no upgrade: it is also false when the faction lacks money, the army is in the wrong stance, or it is outside its own territory. The reason is not returned.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>can_upgrade_unit_equipment<span class="ignore-header api-args">()</span> {#unit-script-interface-can-upgrade-unit-equipment}

<div class="api-body">
<p>Whether an equipment upgrade can be applied to the unit right now.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>false does not mean there is no upgrade: it is also false for lack of money, wrong stance, damaged equipment or being outside own territory. The reason is not returned.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>cqi<span class="ignore-header api-args">()</span> {#unit-script-interface-cqi}

<div class="api-body">
<p>The unit's command queue index: a number that identifies it.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>faction<span class="ignore-header api-args">()</span> {#unit-script-interface-faction}

<div class="api-body">
<p>The faction that owns the unit.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#faction-script-interface"><em>FACTION_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Always returns a faction object, even if there were no owner, so is_null_interface() cannot detect that case. Not confirmed in game that it happens.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>force_commander<span class="ignore-header api-args">()</span> {#unit-script-interface-force-commander}

<div class="api-body">
<p>The general of the force the unit belongs to.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>NULL_SCRIPT_INTERFACE when there is none; check has_force_commander() first.</td></tr><tr><th>Return type</th><td><a href="#character-script-interface"><em>CHARACTER_SCRIPT_INTERFACE</em></a> | <a href="#null-script-interface"><em>NULL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Without a force commander the result is NULL_SCRIPT_INTERFACE: calling any method other than is_null_interface() on it raises a Lua error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>has_force_commander<span class="ignore-header api-args">()</span> {#unit-script-interface-has-force-commander}

<div class="api-body">
<p>Whether the unit's force has a commander.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>has_unit_commander<span class="ignore-header api-args">()</span> {#unit-script-interface-has-unit-commander}

<div class="api-body">
<p>Whether the unit itself is led by a character.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>is_land_unit<span class="ignore-header api-args">()</span> {#unit-script-interface-is-land-unit}

<div class="api-body">
<p>Whether the unit is a land unit; the exact opposite of is_naval_unit().</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>is_naval_unit<span class="ignore-header api-args">()</span> {#unit-script-interface-is-naval-unit}

<div class="api-body">
<p>Whether the unit is not a land unit; the exact opposite of is_land_unit().</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>is_null_interface<span class="ignore-header api-args">()</span> {#unit-script-interface-is-null-interface}

<div class="api-body">
<p>Always false: only NULL_SCRIPT_INTERFACE answers true.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>military_force<span class="ignore-header api-args">()</span> {#unit-script-interface-military-force}

<div class="api-body">
<p>The army or navy the unit belongs to.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#military-force-script-interface"><em>MILITARY_FORCE_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-crash"><p><strong>Can crash the game for a unit that does not belong to a force: this is not checked.</strong> Not confirmed in game that script can reach such units.</p></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>model<span class="ignore-header api-args">()</span> {#unit-script-interface-model}

<div class="api-body">
<p>The campaign model.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#model-script-interface"><em>MODEL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>percentage_proportion_of_full_strength<span class="ignore-header api-args">()</span> {#unit-script-interface-percentage-proportion-of-full-strength}

<div class="api-body">
<p>The unit's current strength as a percentage of full strength.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>0 to 100.</td></tr><tr><th>Return type</th><td><em>number</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>unit_category<span class="ignore-header api-args">()</span> {#unit-script-interface-unit-category}

<div class="api-body">
<p>The unit's category key.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>unit_class<span class="ignore-header api-args">()</span> {#unit-script-interface-unit-class}

<div class="api-body">
<p>The unit's class key.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>unit_commander<span class="ignore-header api-args">()</span> {#unit-script-interface-unit-commander}

<div class="api-body">
<p>The character who leads this unit.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>NULL_SCRIPT_INTERFACE when the unit has no commander; check has_unit_commander() first.</td></tr><tr><th>Return type</th><td><a href="#character-script-interface"><em>CHARACTER_SCRIPT_INTERFACE</em></a> | <a href="#null-script-interface"><em>NULL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>Without a unit commander the result is NULL_SCRIPT_INTERFACE: calling any method other than is_null_interface() on it raises a Lua error.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">unit:</span>unit_key<span class="ignore-header api-args">()</span> {#unit-script-interface-unit-key}

<div class="api-body">
<p>The unit's key (main_units table).</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>string</em></td></tr></tbody></table>
</div>

</div>

## WORLD {#world-script-interface}

<p class="api-meta"><code>WORLD_SCRIPT_INTERFACE</code> · 9 methods · <a href="#top">back to index</a></p>

The campaign world: factions, regions, climate and created ancillaries.

<div class="api-method">

### <span class="ignore-header api-recv">world:</span>ancillary_exists<span class="ignore-header api-args">(ancillary_key)</span> {#world-script-interface-ancillary-exists}

<div class="api-body">
<p>Whether an ancillary with this key has been created anywhere in the world.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>ancillary_key</strong> (<em>string</em>) – Ancillary key; exact match.</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument does not raise an error; it is treated as an unknown key.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">world:</span>climate_phase_index<span class="ignore-header api-args">()</span> {#world-script-interface-climate-phase-index}

<div class="api-body">
<p>The index of the current climate phase.</p>
<table class="api-fields"><tbody><tr><th>Returns</th><td>0 when the climate has no phases.</td></tr><tr><th>Return type</th><td><em>integer</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">world:</span>faction_by_key<span class="ignore-header api-args">(faction_key)</span> {#world-script-interface-faction-by-key}

<div class="api-body">
<p>The faction with the given key.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).</td></tr><tr><th>Returns</th><td>NULL_SCRIPT_INTERFACE when no faction has this key; check faction_exists() first.</td></tr><tr><th>Return type</th><td><a href="#faction-script-interface"><em>FACTION_SCRIPT_INTERFACE</em></a> | <a href="#null-script-interface"><em>NULL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument does not raise an error; it is treated as an unknown key.</li><li>An unknown key returns NULL_SCRIPT_INTERFACE; check is_null_interface() before using the result.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">world:</span>faction_exists<span class="ignore-header api-args">(faction_key)</span> {#world-script-interface-faction-exists}

<div class="api-body">
<p>Whether a faction with the given key exists in the world.</p>
<table class="api-fields"><tbody><tr><th>Parameters</th><td><strong>faction_key</strong> (<em>string</em>) – Faction key (factions table).</td></tr><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
<div class="api-note"><p class="title">Note</p><ul><li>A wrong argument does not raise an error; it is treated as an unknown key.</li></ul></div>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">world:</span>faction_list<span class="ignore-header api-args">()</span> {#world-script-interface-faction-list}

<div class="api-body">
<p>All factions in the world.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#faction-list-script-interface"><em>FACTION_LIST_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">world:</span>is_null_interface<span class="ignore-header api-args">()</span> {#world-script-interface-is-null-interface}

<div class="api-body">
<p>Always false: only NULL_SCRIPT_INTERFACE answers true.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><em>boolean</em></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">world:</span>model<span class="ignore-header api-args">()</span> {#world-script-interface-model}

<div class="api-body">
<p>The campaign model.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#model-script-interface"><em>MODEL_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">world:</span>region_manager<span class="ignore-header api-args">()</span> {#world-script-interface-region-manager}

<div class="api-body">
<p>The region manager, for looking up regions, settlements and slots.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#region-manager-script-interface"><em>REGION_MANAGER_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### <span class="ignore-header api-recv">world:</span>whose_turn_is_it<span class="ignore-header api-args">()</span> {#world-script-interface-whose-turn-is-it}

<div class="api-body">
<p>The faction whose turn it is now.</p>
<table class="api-fields"><tbody><tr><th>Return type</th><td><a href="#faction-script-interface"><em>FACTION_SCRIPT_INTERFACE</em></a></td></tr></tbody></table>
</div>

</div>

