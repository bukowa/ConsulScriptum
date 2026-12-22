---
title: "Total War: Rome 2 Lua Events List"
titleTemplate: false
description: "All script events of Total War: Rome II and the values each one passes to your Lua function."
pageClass: engine-api
outline: [2, 3]
---

# Rome II Event Reference {#top}

The same page for other games: [Attila](./attila-events) · [Thrones of Britannia](./tob-events).

The events the game can report to your script, and what it hands to your function in `context`.

::: warning Reverse-engineered, not official
This list comes from reading the game's compiled code, not from Creative Assembly documentation. It can be wrong. Test anything you depend on in game.
:::

To react to an event, add a function to its table:

```lua
events.FactionTurnStart = events.FactionTurnStart or {}

table.insert(events.FactionTurnStart, function(context)
    local faction = context:faction()
    consul.console.write(faction:name())
end)
```

The first line creates the table if the game's scripts did not.

`context.string` and `context.component` are plain values: read them with a dot and no brackets.

Hover over an underlined type for a short explanation. Dimmed names below probably never fire.

<p class="api-group">Campaign and turns</p>
<div class="api-methods names">
<a href="#campaigneffectsbundleawarded">Campaign<wbr>Effects<wbr>Bundle<wbr>Awarded</a>
<a href="#firsttickafternewcampaignstarted">First<wbr>Tick<wbr>After<wbr>New<wbr>Campaign<wbr>Started</a>
<a href="#firsttickafterworldcreated">First<wbr>Tick<wbr>After<wbr>World<wbr>Created</a>
<a href="#loadinggame">Loading<wbr>Game</a>
<a href="#locationentered">Location<wbr>Entered</a>
<a href="#locationunveiled">Location<wbr>Unveiled</a>
<a href="#modelcreated">Model<wbr>Created</a>
<a href="#newcampaignstarted">New<wbr>Campaign<wbr>Started</a>
<a href="#newsession">New<wbr>Session</a>
<a href="#savinggame">Saving<wbr>Game</a>
<a href="#testevent" class="dead">Test<wbr>Event</a>
<a href="#timetrigger">Time<wbr>Trigger</a>
<a href="#worldcreated">World<wbr>Created</a>
</div>

<p class="api-group">Characters</p>
<div class="api-methods names">
<a href="#characterattacksally">Character<wbr>Attacks<wbr>Ally</a>
<a href="#characterbecomesfactionleader">Character<wbr>Becomes<wbr>Faction<wbr>Leader</a>
<a href="#characterbesiegessettlement">Character<wbr>Besieges<wbr>Settlement</a>
<a href="#characterblockadedport">Character<wbr>Blockaded<wbr>Port</a>
<a href="#characterbrokeportblockade">Character<wbr>Broke<wbr>Port<wbr>Blockade</a>
<a href="#characterbuildingcompleted">Character<wbr>Building<wbr>Completed</a>
<a href="#charactercandidatebecomesminister" class="dead">Character<wbr>Candidate<wbr>Becomes<wbr>Minister</a>
<a href="#charactercanliberate">Character<wbr>Can<wbr>Liberate</a>
<a href="#charactercharactertargetaction">Character<wbr>Character<wbr>Target<wbr>Action</a>
<a href="#charactercomesofage">Character<wbr>Comes<wbr>Of<wbr>Age</a>
<a href="#charactercompletedbattle">Character<wbr>Completed<wbr>Battle</a>
<a href="#charactercreated">Character<wbr>Created</a>
<a href="#characterdeselected">Character<wbr>Deselected</a>
<a href="#characterdiscovered">Character<wbr>Discovered</a>
<a href="#characterdisembarksnavy">Character<wbr>Disembarks<wbr>Navy</a>
<a href="#characterembarksnavy">Character<wbr>Embarks<wbr>Navy</a>
<a href="#characterentersattritionalarea">Character<wbr>Enters<wbr>Attritional<wbr>Area</a>
<a href="#characterentersgarrison">Character<wbr>Enters<wbr>Garrison</a>
<a href="#characterfactioncompletesresearch">Character<wbr>Faction<wbr>Completes<wbr>Research</a>
<a href="#characterfamilyrelationdied">Character<wbr>Family<wbr>Relation<wbr>Died</a>
<a href="#charactergarrisontargetaction">Character<wbr>Garrison<wbr>Target<wbr>Action</a>
<a href="#charactergeneraldiedinbattle">Character<wbr>General<wbr>Died<wbr>In<wbr>Battle</a>
<a href="#characterinfopanelopened" class="dead">Character<wbr>Info<wbr>Panel<wbr>Opened</a>
<a href="#characterleavesgarrison">Character<wbr>Leaves<wbr>Garrison</a>
<a href="#characterlootedsettlement">Character<wbr>Looted<wbr>Settlement</a>
<a href="#charactermarriage" class="dead">Character<wbr>Marriage</a>
<a href="#charactermilitaryforcetraditionpointallocated">Character<wbr>Military<wbr>Force<wbr>Tradition<wbr>Point<wbr>Allocated</a>
<a href="#characterparticipatedassecondarygeneralinbattle">Character<wbr>Participated<wbr>As<wbr>Secondary<wbr>General<wbr>In<wbr>Battle</a>
<a href="#characterperformsactionagainstfriendlytarget">Character<wbr>Performs<wbr>Action<wbr>Against<wbr>Friendly<wbr>Target</a>
<a href="#characterpoliticalaction">Character<wbr>Political<wbr>Action</a>
<a href="#characterpoliticalactionpoliticalmariage">Character<wbr>Political<wbr>Action<wbr>Political<wbr>Mariage</a>
<a href="#characterpoliticaladoption">Character<wbr>Political<wbr>Adoption</a>
<a href="#characterpoliticalassassination">Character<wbr>Political<wbr>Assassination</a>
<a href="#characterpoliticalbribe">Character<wbr>Political<wbr>Bribe</a>
<a href="#characterpoliticaldivorce">Character<wbr>Political<wbr>Divorce</a>
<a href="#characterpoliticalembezzlefunds">Character<wbr>Political<wbr>Embezzle<wbr>Funds</a>
<a href="#characterpoliticalentice">Character<wbr>Political<wbr>Entice</a>
<a href="#characterpoliticalflirt">Character<wbr>Political<wbr>Flirt</a>
<a href="#characterpoliticalgathersupport">Character<wbr>Political<wbr>Gather<wbr>Support</a>
<a href="#characterpoliticalinsult">Character<wbr>Political<wbr>Insult</a>
<a href="#characterpoliticalorganizegames">Character<wbr>Political<wbr>Organize<wbr>Games</a>
<a href="#characterpoliticalpartyprovoke">Character<wbr>Political<wbr>Party<wbr>Provoke</a>
<a href="#characterpoliticalpartypurge">Character<wbr>Political<wbr>Party<wbr>Purge</a>
<a href="#characterpoliticalpartysecureloyalty">Character<wbr>Political<wbr>Party<wbr>Secure<wbr>Loyalty</a>
<a href="#characterpoliticalpraise">Character<wbr>Political<wbr>Praise</a>
<a href="#characterpoliticalpromotion">Character<wbr>Political<wbr>Promotion</a>
<a href="#characterpoliticalprovoke">Character<wbr>Political<wbr>Provoke</a>
<a href="#characterpoliticalrumours">Character<wbr>Political<wbr>Rumours</a>
<a href="#characterpoliticalsecureloyalty">Character<wbr>Political<wbr>Secure<wbr>Loyalty</a>
<a href="#characterpoliticalsenddiplomat">Character<wbr>Political<wbr>Send<wbr>Diplomat</a>
<a href="#characterpoliticalsendemissary">Character<wbr>Political<wbr>Send<wbr>Emissary</a>
<a href="#characterpoliticalsendgift">Character<wbr>Political<wbr>Send<wbr>Gift</a>
<a href="#characterpoliticalsuicide">Character<wbr>Political<wbr>Suicide</a>
<a href="#characterpostbattleenslave">Character<wbr>Post<wbr>Battle<wbr>Enslave</a>
<a href="#characterpostbattlerelease">Character<wbr>Post<wbr>Battle<wbr>Release</a>
<a href="#characterpostbattleslaughter">Character<wbr>Post<wbr>Battle<wbr>Slaughter</a>
<a href="#characterpromoted" class="dead">Character<wbr>Promoted</a>
<a href="#characterrankup">Character<wbr>Rank<wbr>Up</a>
<a href="#characterrankupneedsancillary" class="dead">Character<wbr>Rank<wbr>Up<wbr>Needs<wbr>Ancillary</a>
<a href="#characterrelativekilled" class="dead">Character<wbr>Relative<wbr>Killed</a>
<a href="#characterselected">Character<wbr>Selected</a>
<a href="#charactersettlementbesieged">Character<wbr>Settlement<wbr>Besieged</a>
<a href="#charactersettlementblockaded">Character<wbr>Settlement<wbr>Blockaded</a>
<a href="#characterskillpointallocated">Character<wbr>Skill<wbr>Point<wbr>Allocated</a>
<a href="#characterturnend">Character<wbr>Turn<wbr>End</a>
<a href="#characterturnstart">Character<wbr>Turn<wbr>Start</a>
<a href="#characterturnstartcarthage" class="dead">Character<wbr>Turn<wbr>Start<wbr>Carthage</a>
<a href="#characterturnstartrome" class="dead">Character<wbr>Turn<wbr>Start<wbr>Rome</a>
<a href="#governorshiptaxratechanged">Governorship<wbr>Tax<wbr>Rate<wbr>Changed</a>
<a href="#historicalcharacters">Historical<wbr>Characters</a>
<a href="#scriptedagentcreated">Scripted<wbr>Agent<wbr>Created</a>
<a href="#scriptedagentcreationfailed">Scripted<wbr>Agent<wbr>Creation<wbr>Failed</a>
<a href="#scriptedcharacterunhidden">Scripted<wbr>Character<wbr>Unhidden</a>
<a href="#scriptedcharacterunhiddenfailed">Scripted<wbr>Character<wbr>Unhidden<wbr>Failed</a>
</div>

<p class="api-group">Factions and diplomacy</p>
<div class="api-methods names">
<a href="#clanbecomesvassal">Clan<wbr>Becomes<wbr>Vassal</a>
<a href="#factionabouttoendturn">Faction<wbr>About<wbr>To<wbr>End<wbr>Turn</a>
<a href="#factionbattledefeat">Faction<wbr>Battle<wbr>Defeat</a>
<a href="#factionbattlevictory">Faction<wbr>Battle<wbr>Victory</a>
<a href="#factionbecomesliberationvassal">Faction<wbr>Becomes<wbr>Liberation<wbr>Vassal</a>
<a href="#factionbecomesworldleader">Faction<wbr>Becomes<wbr>World<wbr>Leader</a>
<a href="#factionbeginturnphasenormal">Faction<wbr>Begin<wbr>Turn<wbr>Phase<wbr>Normal</a>
<a href="#factioncapturesworldcapital">Faction<wbr>Captures<wbr>World<wbr>Capital</a>
<a href="#factioncivilwarend">Faction<wbr>Civil<wbr>War<wbr>End</a>
<a href="#factionencountersotherfaction">Faction<wbr>Encounters<wbr>Other<wbr>Faction</a>
<a href="#factionfamelevelup">Faction<wbr>Fame<wbr>Level<wbr>Up</a>
<a href="#factiongovernmenttypechanged">Faction<wbr>Government<wbr>Type<wbr>Changed</a>
<a href="#factionleaderdeclareswar">Faction<wbr>Leader<wbr>Declares<wbr>War</a>
<a href="#factionleaderissuesedict" class="dead">Faction<wbr>Leader<wbr>Issues<wbr>Edict</a>
<a href="#factionleadersignspeacetreaty">Faction<wbr>Leader<wbr>Signs<wbr>Peace<wbr>Treaty</a>
<a href="#factionpoliticsgovernmentactiontriggered">Faction<wbr>Politics<wbr>Government<wbr>Action<wbr>Triggered</a>
<a href="#factionpoliticsgovernmenttypechanged">Faction<wbr>Politics<wbr>Government<wbr>Type<wbr>Changed</a>
<a href="#factionroundstart">Faction<wbr>Round<wbr>Start</a>
<a href="#factionsecessionend">Faction<wbr>Secession<wbr>End</a>
<a href="#factionsubjugatesotherfaction">Faction<wbr>Subjugates<wbr>Other<wbr>Faction</a>
<a href="#factionturnend">Faction<wbr>Turn<wbr>End</a>
<a href="#factionturnstart">Faction<wbr>Turn<wbr>Start</a>
<a href="#landtraderouteraided" class="dead">Land<wbr>Trade<wbr>Route<wbr>Raided</a>
<a href="#pendingbankruptcy">Pending<wbr>Bankruptcy</a>
<a href="#positivediplomaticevent">Positive<wbr>Diplomatic<wbr>Event</a>
<a href="#researchcompleted">Research<wbr>Completed</a>
<a href="#researchstarted">Research<wbr>Started</a>
<a href="#seatraderouteraided">Sea<wbr>Trade<wbr>Route<wbr>Raided</a>
<a href="#tradenodeconnected">Trade<wbr>Node<wbr>Connected</a>
<a href="#traderouteestablished">Trade<wbr>Route<wbr>Established</a>
</div>

<p class="api-group">Regions and buildings</p>
<div class="api-methods names">
<a href="#buildingcompleted">Building<wbr>Completed</a>
<a href="#buildingconstructionissuedbyplayer">Building<wbr>Construction<wbr>Issued<wbr>By<wbr>Player</a>
<a href="#campaignbuildingdamaged">Campaign<wbr>Building<wbr>Damaged</a>
<a href="#garrisonattackedevent">Garrison<wbr>Attacked<wbr>Event</a>
<a href="#garrisonoccupiedevent">Garrison<wbr>Occupied<wbr>Event</a>
<a href="#garrisonresidencecaptured" class="dead">Garrison<wbr>Residence<wbr>Captured</a>
<a href="#recruitmentitemissuedbyplayer">Recruitment<wbr>Item<wbr>Issued<wbr>By<wbr>Player</a>
<a href="#regionchangedfaction">Region<wbr>Changed<wbr>Faction</a>
<a href="#regiongaineddevlopmentpoint">Region<wbr>Gained<wbr>Devlopment<wbr>Point</a>
<a href="#regionissuesdemands" class="dead">Region<wbr>Issues<wbr>Demands</a>
<a href="#regionrebels" class="dead">Region<wbr>Rebels</a>
<a href="#regionriots" class="dead">Region<wbr>Riots</a>
<a href="#regionselected" class="dead">Region<wbr>Selected</a>
<a href="#regionstrikes" class="dead">Region<wbr>Strikes</a>
<a href="#regionturnend">Region<wbr>Turn<wbr>End</a>
<a href="#regionturnstart">Region<wbr>Turn<wbr>Start</a>
<a href="#settlementdeselected">Settlement<wbr>Deselected</a>
<a href="#settlementselected">Settlement<wbr>Selected</a>
<a href="#slotopens" class="dead">Slot<wbr>Opens</a>
<a href="#slotroundstart">Slot<wbr>Round<wbr>Start</a>
<a href="#slotselected">Slot<wbr>Selected</a>
<a href="#slotturnstart">Slot<wbr>Turn<wbr>Start</a>
</div>

<p class="api-group">Armies and units</p>
<div class="api-methods names">
<a href="#areacameraentered">Area<wbr>Camera<wbr>Entered</a>
<a href="#areacameraexited" class="dead">Area<wbr>Camera<wbr>Exited</a>
<a href="#areaentered">Area<wbr>Entered</a>
<a href="#areaexited">Area<wbr>Exited</a>
<a href="#campaignarmiesmerge">Campaign<wbr>Armies<wbr>Merge</a>
<a href="#campaigncoastalassaultoncharacter" class="dead">Campaign<wbr>Coastal<wbr>Assault<wbr>On<wbr>Character</a>
<a href="#campaigncoastalassaultongarrison" class="dead">Campaign<wbr>Coastal<wbr>Assault<wbr>On<wbr>Garrison</a>
<a href="#forceadoptsstance">Force<wbr>Adopts<wbr>Stance</a>
<a href="#movementpointsexhausted">Movement<wbr>Points<wbr>Exhausted</a>
<a href="#multiturnmove">Multi<wbr>Turn<wbr>Move</a>
<a href="#scriptedforcecreated">Scripted<wbr>Force<wbr>Created</a>
<a href="#unitcompletedbattle">Unit<wbr>Completed<wbr>Battle</a>
<a href="#unitcreated">Unit<wbr>Created</a>
<a href="#unitselectedcampaign" class="dead">Unit<wbr>Selected<wbr>Campaign</a>
<a href="#unittrained">Unit<wbr>Trained</a>
<a href="#unitturnend">Unit<wbr>Turn<wbr>End</a>
</div>

<p class="api-group">Missions and dilemmas</p>
<div class="api-methods names">
<a href="#custommission" class="dead">Custom<wbr>Mission</a>
<a href="#historicalevents">Historical<wbr>Events</a>
<a href="#missioncancelled">Mission<wbr>Cancelled</a>
<a href="#missionfailed">Mission<wbr>Failed</a>
<a href="#missionissued">Mission<wbr>Issued</a>
<a href="#missionnearingexpiry">Mission<wbr>Nearing<wbr>Expiry</a>
<a href="#missionsucceeded">Mission<wbr>Succeeded</a>
</div>

<p class="api-group">Battle</p>
<div class="api-methods names">
<a href="#battle-commanding-ship-routs" class="dead">battle_commanding_ship_routs</a>
<a href="#battle-ship-sunk" class="dead">battle_ship_sunk</a>
<a href="#battleboardingactioncommenced">Battle<wbr>Boarding<wbr>Action<wbr>Commenced</a>
<a href="#battleboardingship">Battle<wbr>Boarding<wbr>Ship</a>
<a href="#battlecommandingunitrouts">Battle<wbr>Commanding<wbr>Unit<wbr>Routs</a>
<a href="#battlecompleted">Battle<wbr>Completed</a>
<a href="#battleconflictphasecommenced">Battle<wbr>Conflict<wbr>Phase<wbr>Commenced</a>
<a href="#battledeploymentphasecommenced">Battle<wbr>Deployment<wbr>Phase<wbr>Commenced</a>
<a href="#battlefortplazacapturecommenced" class="dead">Battle<wbr>Fort<wbr>Plaza<wbr>Capture<wbr>Commenced</a>
<a href="#battleshipattacksenemyship">Battle<wbr>Ship<wbr>Attacks<wbr>Enemy<wbr>Ship</a>
<a href="#battleshipcaughtfire" class="dead">Battle<wbr>Ship<wbr>Caught<wbr>Fire</a>
<a href="#battleshipmagazineexplosion">Battle<wbr>Ship<wbr>Magazine<wbr>Explosion</a>
<a href="#battleshiprouts" class="dead">Battle<wbr>Ship<wbr>Routs</a>
<a href="#battleshiprunaground">Battle<wbr>Ship<wbr>Run<wbr>Aground</a>
<a href="#battleshipsailingintowind" class="dead">Battle<wbr>Ship<wbr>Sailing<wbr>Into<wbr>Wind</a>
<a href="#battleshipsurrendered" class="dead">Battle<wbr>Ship<wbr>Surrendered</a>
<a href="#battleunitattacksbuilding">Battle<wbr>Unit<wbr>Attacks<wbr>Building</a>
<a href="#battleunitattacksenemyunit">Battle<wbr>Unit<wbr>Attacks<wbr>Enemy<wbr>Unit</a>
<a href="#battleunitattackswalls">Battle<wbr>Unit<wbr>Attacks<wbr>Walls</a>
<a href="#battleunitcapturesbuilding" class="dead">Battle<wbr>Unit<wbr>Captures<wbr>Building</a>
<a href="#battleunitdestroysbuilding">Battle<wbr>Unit<wbr>Destroys<wbr>Building</a>
<a href="#battleunitrouts">Battle<wbr>Unit<wbr>Routs</a>
<a href="#battleunitusingwall">Battle<wbr>Unit<wbr>Using<wbr>Wall</a>
<a href="#historicbattleevent">Historic<wbr>Battle<wbr>Event</a>
<a href="#pendingbattle">Pending<wbr>Battle</a>
</div>

<p class="api-group">Interface</p>
<div class="api-methods names">
<a href="#advicedismissed">Advice<wbr>Dismissed</a>
<a href="#advicefinishedtrigger">Advice<wbr>Finished<wbr>Trigger</a>
<a href="#adviceissued">Advice<wbr>Issued</a>
<a href="#advicesuperseded">Advice<wbr>Superseded</a>
<a href="#buildingcardselected">Building<wbr>Card<wbr>Selected</a>
<a href="#buildinginfopanelopenedcampaign" class="dead">Building<wbr>Info<wbr>Panel<wbr>Opened<wbr>Campaign</a>
<a href="#cameramovercancelled">Camera<wbr>Mover<wbr>Cancelled</a>
<a href="#cameramoverfinished">Camera<wbr>Mover<wbr>Finished</a>
<a href="#componentcreated" class="dead">Component<wbr>Created</a>
<a href="#componentlclickup">Component<wbr>LClick<wbr>Up</a>
<a href="#componentmouseon">Component<wbr>Mouse<wbr>On</a>
<a href="#componentmoved">Component<wbr>Moved</a>
<a href="#encylopediaentryrequested">Encylopedia<wbr>Entry<wbr>Requested</a>
<a href="#eventmessageopenedbattle" class="dead">Event<wbr>Message<wbr>Opened<wbr>Battle</a>
<a href="#eventmessageopenedcampaign">Event<wbr>Message<wbr>Opened<wbr>Campaign</a>
<a href="#frontendscreentransition">Frontend<wbr>Screen<wbr>Transition</a>
<a href="#hudrefresh">Hud<wbr>Refresh</a>
<a href="#incomingmessage">Incoming<wbr>Message</a>
<a href="#loadingscreendismissed">Loading<wbr>Screen<wbr>Dismissed</a>
<a href="#paneladvicerequestedbattle">Panel<wbr>Advice<wbr>Requested<wbr>Battle</a>
<a href="#paneladvicerequestedcampaign">Panel<wbr>Advice<wbr>Requested<wbr>Campaign</a>
<a href="#panelclosedbattle">Panel<wbr>Closed<wbr>Battle</a>
<a href="#panelclosedcampaign">Panel<wbr>Closed<wbr>Campaign</a>
<a href="#panelopenedbattle">Panel<wbr>Opened<wbr>Battle</a>
<a href="#panelopenedcampaign">Panel<wbr>Opened<wbr>Campaign</a>
<a href="#shortcuttriggered">Shortcut<wbr>Triggered</a>
<a href="#technologyinfopanelopenedcampaign" class="dead">Technology<wbr>Info<wbr>Panel<wbr>Opened<wbr>Campaign</a>
<a href="#tooltipadvice" class="dead">Tooltip<wbr>Advice</a>
<a href="#touchused">Touch<wbr>Used</a>
<a href="#uicreated">UICreated</a>
<a href="#uidestroyed">UIDestroyed</a>
</div>

## Campaign and turns {#campaign-and-turns}

<p class="api-meta">13 events · <a href="#top">back to index</a></p>

<div class="api-method">

### CampaignEffectsBundleAwarded {#campaigneffectsbundleawarded}

<div class="api-body">
<p>A faction has gained an effect bundle.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a><br><strong>context.string</strong> (<em>string</em>) – The faction key (<code>rebels</code> for rebels).</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### FirstTickAfterNewCampaignStarted {#firsttickafternewcampaignstarted}

<div class="api-body">
<p>A new campaign game is being started and the first tick is just being done - not triggered when processing startpos. Guarantees UI is open.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#model-script-interface"><strong>context:model()</strong> (<em>MODEL</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### FirstTickAfterWorldCreated {#firsttickafterworldcreated}

<div class="api-body">
<p>First tick after a game was started or loaded.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#world-script-interface"><strong>context:world()</strong> (<em>WORLD</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### LoadingGame {#loadinggame}

<div class="api-body">
<p>A game is being loaded.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### LocationEntered {#locationentered}

<div class="api-body">
<p>When a piece enters a location trigger, fires only once per trigger.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### LocationUnveiled {#locationunveiled}

<div class="api-body">
<p>When the location becomes visible for the first time.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### ModelCreated {#modelcreated}

<div class="api-body">
<p>A game is being started or loaded, at this point the most vital parts of the game are initialized.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### NewCampaignStarted {#newcampaignstarted}

<div class="api-body">
<p>A new campaign game is being started - called exactly once during a campaign, when it is created for the first time - NOT called when loading, NOT called when processing startpos.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#model-script-interface"><strong>context:model()</strong> (<em>MODEL</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### NewSession {#newsession}

<div class="api-body">
<p>A game is being started, could be a new game or loading a save game.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### SavingGame {#savinggame}

<div class="api-body">
<p>A game is being saved.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### TestEvent {#testevent}

<div class="api-body">
<p>Test event.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### TimeTrigger {#timetrigger}

<div class="api-body">
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – The id of the time trigger.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### WorldCreated {#worldcreated}

<div class="api-body">
<p>A game is being started or loaded, at this point the most vital parts of the game are initialized.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#world-script-interface"><strong>context:world()</strong> (<em>WORLD</em>)</a></td></tr></tbody></table>
</div>

</div>

## Characters {#characters}

<p class="api-meta">74 events · <a href="#top">back to index</a></p>

<div class="api-method">

### CharacterAttacksAlly {#characterattacksally}

<div class="api-body">
<p>A character has attacked an ally.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><a href="./rome2-campaign-api#faction-script-interface"><strong>context:target_faction()</strong> (<em>FACTION</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterBecomesFactionLeader {#characterbecomesfactionleader}

<div class="api-body">
<p>A character has become faction leader.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterBesiegesSettlement {#characterbesiegessettlement}

<div class="api-body">
<p>Fired when a character besieges a settlement.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><a href="./rome2-campaign-api#region-script-interface"><strong>context:region()</strong> (<em>REGION</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterBlockadedPort {#characterblockadedport}

<div class="api-body">
<p>A character successfully blockades a port.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><a href="./rome2-campaign-api#garrison-residence-script-interface"><strong>context:garrison_residence()</strong> (<em>GARRISON_RESIDENCE</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterBrokePortBlockade {#characterbrokeportblockade}

<div class="api-body">
<p>A character successfully broke a port blockade.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterBuildingCompleted {#characterbuildingcompleted}

<div class="api-body">
<p>A building has been completed.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#garrison-residence-script-interface"><strong>context:garrison_residence()</strong> (<em>GARRISON_RESIDENCE</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterCandidateBecomesMinister {#charactercandidatebecomesminister}

<div class="api-body">
<p>Fired when a candidate becomes a minister.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### CharacterCanLiberate {#charactercanliberate}

<div class="api-body">
<p>A character was given the opportunity to liberate a region.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterCharacterTargetAction {#charactercharactertargetaction}

<div class="api-body">
<p>A character has performed an agent action against a character.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><a href="./rome2-campaign-api#character-script-interface"><strong>context:target_character()</strong> (<em>CHARACTER</em>)</a><br><strong>context:ability()</strong> (<em>string</em>) – The ability key.<br><strong>context:attribute()</strong> (<em>string</em>) – The attribute key.<br><strong>context:mission_result_critial_failure()</strong> (<em>boolean</em>) – The game spells it <code>critial</code>.<br><strong>context:mission_result_critial_success()</strong> (<em>boolean</em>) – The game spells it <code>critial</code>.<br><strong>context:mission_result_failure()</strong> (<em>boolean</em>)<br><strong>context:mission_result_opportune_failure()</strong> (<em>boolean</em>)<br><strong>context:mission_result_success()</strong> (<em>boolean</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterComesOfAge {#charactercomesofage}

<div class="api-body">
<p>A character has come of age.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterCompletedBattle {#charactercompletedbattle}

<div class="api-body">
<p>A character took part in a battle and didn't die.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><a href="./rome2-campaign-api#pending-battle-script-interface"><strong>context:pending_battle()</strong> (<em>PENDING_BATTLE</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterCreated {#charactercreated}

<div class="api-body">
<p>Fired when a character is created.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterDeselected {#characterdeselected}

<div class="api-body">
<p>Triggers when a character has been deselected on the campaign map.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterDiscovered {#characterdiscovered}

<div class="api-body">
<p>Fired when a character is discovered.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterDisembarksNavy {#characterdisembarksnavy}

<div class="api-body">
<p>A character disembarks a navy.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterEmbarksNavy {#characterembarksnavy}

<div class="api-body">
<p>A character embarks on a navy.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterEntersAttritionalArea {#characterentersattritionalarea}

<div class="api-body">
<p>Fired when a character ends its movement in a position where it will suffer attrition.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterEntersGarrison {#characterentersgarrison}

<div class="api-body">
<p>A character enters a garrison (settlement, slot or fort).</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><a href="./rome2-campaign-api#garrison-residence-script-interface"><strong>context:garrison_residence()</strong> (<em>GARRISON_RESIDENCE</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterFactionCompletesResearch {#characterfactioncompletesresearch}

<div class="api-body">
<p>Research completed.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterFamilyRelationDied {#characterfamilyrelationdied}

<div class="api-body">
<p>A character's immediate family member has died.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><strong>context:relationship()</strong> (<em>string</em>) – How the dead character was related.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterGarrisonTargetAction {#charactergarrisontargetaction}

<div class="api-body">
<p>A character has performed an agent action against a garrison.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><a href="./rome2-campaign-api#garrison-residence-script-interface"><strong>context:garrison_residence()</strong> (<em>GARRISON_RESIDENCE</em>)</a><br><strong>context:ability()</strong> (<em>string</em>) – The ability key.<br><strong>context:attribute()</strong> (<em>string</em>) – The attribute key.<br><strong>context:mission_result_critial_failure()</strong> (<em>boolean</em>) – The game spells it <code>critial</code>.<br><strong>context:mission_result_critial_success()</strong> (<em>boolean</em>) – The game spells it <code>critial</code>.<br><strong>context:mission_result_failure()</strong> (<em>boolean</em>)<br><strong>context:mission_result_opportune_failure()</strong> (<em>boolean</em>)<br><strong>context:mission_result_success()</strong> (<em>boolean</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterGeneralDiedInBattle {#charactergeneraldiedinbattle}

<div class="api-body">
<p>A character took part in a battle as a general and died.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterInfoPanelOpened {#characterinfopanelopened}

<div class="api-body">
<p>Triggers when the character information panel has been opened.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### CharacterLeavesGarrison {#characterleavesgarrison}

<div class="api-body">
<p>A character leaves a garrison (settlement, slot or fort).</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><a href="./rome2-campaign-api#garrison-residence-script-interface"><strong>context:garrison_residence()</strong> (<em>GARRISON_RESIDENCE</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterLootedSettlement {#characterlootedsettlement}

<div class="api-body">
<p>A character loots a settlement.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><a href="./rome2-campaign-api#garrison-residence-script-interface"><strong>context:garrison_residence()</strong> (<em>GARRISON_RESIDENCE</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterMarriage {#charactermarriage}

<div class="api-body">
<p>A character has married.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### CharacterMilitaryForceTraditionPointAllocated {#charactermilitaryforcetraditionpointallocated}

<div class="api-body">
<p>Fired when a military force is assigned a tradition point.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><a href="./rome2-campaign-api#military-force-script-interface"><strong>context:region()</strong> (<em>MILITARY_FORCE</em>)</a> – The game calls it <code>region</code>, but you get the army.<br><strong>context:tradition_point_spent_on()</strong> (<em>string</em>) – The tradition.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterParticipatedAsSecondaryGeneralInBattle {#characterparticipatedassecondarygeneralinbattle}

<div class="api-body">
<p>A character took part in a battle as a secondary general and didn't die.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPerformsActionAgainstFriendlyTarget {#characterperformsactionagainstfriendlytarget}

<div class="api-body">
<p>Fired when an agent ends turn in a settlement or army.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPoliticalAction {#characterpoliticalaction}

<div class="api-body">
<p>Fired when a character performs a political action.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><strong>context:political_action()</strong> (<em>string</em>) – The political action.<br><strong>context:repetition()</strong> (<em>number</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPoliticalActionPoliticalMariage {#characterpoliticalactionpoliticalmariage}

<div class="api-body">
<p>Fired when a character is married politically.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><a href="./rome2-campaign-api#character-script-interface"><strong>context:spouse()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPoliticalAdoption {#characterpoliticaladoption}

<div class="api-body">
<p>Fired when a character is adopted.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPoliticalAssassination {#characterpoliticalassassination}

<div class="api-body">
<p>Fired when a character is assassinated.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPoliticalBribe {#characterpoliticalbribe}

<div class="api-body">
<p>Fired when a character is bribed.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPoliticalDivorce {#characterpoliticaldivorce}

<div class="api-body">
<p>Fired when a character is divorced politically.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><a href="./rome2-campaign-api#character-script-interface"><strong>context:spouse()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPoliticalEmbezzleFunds {#characterpoliticalembezzlefunds}

<div class="api-body">
<p>Fired when Embezzle Funds political action executed.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPoliticalEntice {#characterpoliticalentice}

<div class="api-body">
<p>Fired when Entice political action executed.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><a href="./rome2-campaign-api#character-script-interface"><strong>context:target_character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPoliticalFlirt {#characterpoliticalflirt}

<div class="api-body">
<p>Fired when Flirt political action executed.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><a href="./rome2-campaign-api#character-script-interface"><strong>context:target_character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPoliticalGatherSupport {#characterpoliticalgathersupport}

<div class="api-body">
<p>Fired when Gather Support political action executed.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPoliticalInsult {#characterpoliticalinsult}

<div class="api-body">
<p>Fired when Insult political action executed.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><a href="./rome2-campaign-api#character-script-interface"><strong>context:target_character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPoliticalOrganizeGames {#characterpoliticalorganizegames}

<div class="api-body">
<p>Fired when Organize Games political action executed.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><strong>context:province()</strong> (<em>string</em>) – The province key.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPoliticalPartyProvoke {#characterpoliticalpartyprovoke}

<div class="api-body">
<p>Fired when Party Provoke political action executed.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPoliticalPartyPurge {#characterpoliticalpartypurge}

<div class="api-body">
<p>Fired when Party Purge political action executed.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPoliticalPartySecureLoyalty {#characterpoliticalpartysecureloyalty}

<div class="api-body">
<p>Fired when Party Secure Loyalty political action executed.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPoliticalPraise {#characterpoliticalpraise}

<div class="api-body">
<p>Fired when Praise political action executed.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><a href="./rome2-campaign-api#character-script-interface"><strong>context:target_character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPoliticalPromotion {#characterpoliticalpromotion}

<div class="api-body">
<p>Fired when a character is promoted.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><strong>context:get_trait_level()</strong> (<em>number</em>) – The trait level.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPoliticalProvoke {#characterpoliticalprovoke}

<div class="api-body">
<p>Fired when Provoke political action executed.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><a href="./rome2-campaign-api#character-script-interface"><strong>context:target_character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPoliticalRumours {#characterpoliticalrumours}

<div class="api-body">
<p>Fired when rumours are spread about a character.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><a href="./rome2-campaign-api#character-script-interface"><strong>context:target_character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPoliticalSecureLoyalty {#characterpoliticalsecureloyalty}

<div class="api-body">
<p>Fired when Secure Loyalty political action executed.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><a href="./rome2-campaign-api#character-script-interface"><strong>context:target_character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPoliticalSendDiplomat {#characterpoliticalsenddiplomat}

<div class="api-body">
<p>Fired when Send Diplomat political action executed.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><a href="./rome2-campaign-api#faction-script-interface"><strong>context:destination_faction()</strong> (<em>FACTION</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPoliticalSendEmissary {#characterpoliticalsendemissary}

<div class="api-body">
<p>Fired when Send Emissary political action executed.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><strong>context:province()</strong> (<em>string</em>) – The province key.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPoliticalSendGift {#characterpoliticalsendgift}

<div class="api-body">
<p>Fired when Send Gift political action executed.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><a href="./rome2-campaign-api#character-script-interface"><strong>context:target_character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPoliticalSuicide {#characterpoliticalsuicide}

<div class="api-body">
<p>Fired when a character commits suicide.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPostBattleEnslave {#characterpostbattleenslave}

<div class="api-body">
<p>Occurs when a user selects to enslave prisoners after a battle.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPostBattleRelease {#characterpostbattlerelease}

<div class="api-body">
<p>Occurs when a user selects to release prisoners after a battle.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPostBattleSlaughter {#characterpostbattleslaughter}

<div class="api-body">
<p>Occurs when a user selects to slaughter prisoners after a battle.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterPromoted {#characterpromoted}

<div class="api-body">
<p>A character has been promoted.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### CharacterRankUp {#characterrankup}

<div class="api-body">
<p>Fired when a character ranks up.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterRankUpNeedsAncillary {#characterrankupneedsancillary}

<div class="api-body">
<p>Fired when a character ranks up and needs an ancillary generated.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### CharacterRelativeKilled {#characterrelativekilled}

<div class="api-body">
<p>A character's relative has been killed.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### CharacterSelected {#characterselected}

<div class="api-body">
<p>Fired when a character is selected.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterSettlementBesieged {#charactersettlementbesieged}

<div class="api-body">
<p>Fired when a settlement garrisoned by a character is besieged.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterSettlementBlockaded {#charactersettlementblockaded}

<div class="api-body">
<p>Fired when a settlement garrisoned by a character is blockaded.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterSkillPointAllocated {#characterskillpointallocated}

<div class="api-body">
<p>Fired when a character has a skill point allocated.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><strong>context:skill_point_spent_on()</strong> (<em>string</em>) – The skill.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterTurnEnd {#characterturnend}

<div class="api-body">
<p>Fired for every character at the end of their turn.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterTurnStart {#characterturnstart}

<div class="api-body">
<p>Fired for every character at the start of their turn.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CharacterTurnStartCarthage {#characterturnstartcarthage}

<div class="api-body">
<p>Fired for every character at the start of their turn.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### CharacterTurnStartRome {#characterturnstartrome}

<div class="api-body">
<p>Fired for every character at the start of their turn.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### GovernorshipTaxRateChanged {#governorshiptaxratechanged}

<div class="api-body">
<p>A tax rate in a governorship has changed.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a><br><strong>context.string</strong> (<em>string</em>) – The faction key (<code>rebels</code> for rebels).</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### HistoricalCharacters {#historicalcharacters}

<div class="api-body">
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### ScriptedAgentCreated {#scriptedagentcreated}

<div class="api-body">
<p>Fired when an agent is created through script.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – The id from your script.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### ScriptedAgentCreationFailed {#scriptedagentcreationfailed}

<div class="api-body">
<p>Fired when an agent is unable to be created through script.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – The id from your script.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### ScriptedCharacterUnhidden {#scriptedcharacterunhidden}

<div class="api-body">
<p>Fired when a character is successfully unhidden by script.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### ScriptedCharacterUnhiddenFailed {#scriptedcharacterunhiddenfailed}

<div class="api-body">
<p>Fired when a character could not be unhidden by script.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

## Factions and diplomacy {#factions-and-diplomacy}

<p class="api-meta">30 events · <a href="#top">back to index</a></p>

<div class="api-method">

### ClanBecomesVassal {#clanbecomesvassal}

<div class="api-body">
<p>A clan has become a vassal.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a><br><strong>context.string</strong> (<em>string</em>) – The faction key (<code>rebels</code> for rebels).</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### FactionAboutToEndTurn {#factionabouttoendturn}

<div class="api-body">
<p>Faction about to end its turn.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a><br><strong>context.string</strong> (<em>string</em>) – The faction key (<code>rebels</code> for rebels).</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### FactionBattleDefeat {#factionbattledefeat}

<div class="api-body">
<p>Fired when a faction loses a battle.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a><br><strong>context.string</strong> (<em>string</em>) – The faction key (<code>rebels</code> for rebels).</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### FactionBattleVictory {#factionbattlevictory}

<div class="api-body">
<p>Fired when a faction wins a battle.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a><br><strong>context.string</strong> (<em>string</em>) – The faction key (<code>rebels</code> for rebels).</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### FactionBecomesLiberationVassal {#factionbecomesliberationvassal}

<div class="api-body">
<p>A faction has liberated another faction.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a><br><a href="./rome2-campaign-api#character-script-interface"><strong>context:liberating_character()</strong> (<em>CHARACTER</em>)</a><br><strong>context.string</strong> (<em>string</em>) – The faction key (<code>rebels</code> for rebels).</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### FactionBecomesWorldLeader {#factionbecomesworldleader}

<div class="api-body">
<p>A faction has become world leader.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a><br><strong>context.string</strong> (<em>string</em>) – The faction key (<code>rebels</code> for rebels).</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### FactionBeginTurnPhaseNormal {#factionbeginturnphasenormal}

<div class="api-body">
<p>Faction begins its Normal turn phase.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a><br><strong>context.string</strong> (<em>string</em>) – The faction key (<code>rebels</code> for rebels).</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### FactionCapturesWorldCapital {#factioncapturesworldcapital}

<div class="api-body">
<p>A faction has captured the world capital.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a><br><strong>context.string</strong> (<em>string</em>) – The faction key (<code>rebels</code> for rebels).</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### FactionCivilWarEnd {#factioncivilwarend}

<div class="api-body">
<p>Fired when civil war in faction ends.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a><br><strong>context.string</strong> (<em>string</em>) – The faction key (<code>rebels</code> for rebels).</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### FactionEncountersOtherFaction {#factionencountersotherfaction}

<div class="api-body">
<p>A faction encounters another faction.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a><br><a href="./rome2-campaign-api#faction-script-interface"><strong>context:other_faction()</strong> (<em>FACTION</em>)</a><br><strong>context.string</strong> (<em>string</em>) – The faction key (<code>rebels</code> for rebels).</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### FactionFameLevelUp {#factionfamelevelup}

<div class="api-body">
<p>Faction fame has gone up a level.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a><br><strong>context.string</strong> (<em>string</em>) – The faction key (<code>rebels</code> for rebels).</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### FactionGovernmentTypeChanged {#factiongovernmenttypechanged}

<div class="api-body">
<p>The faction's government type has changed.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a><br><strong>context.string</strong> (<em>string</em>) – The faction key (<code>rebels</code> for rebels).</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### FactionLeaderDeclaresWar {#factionleaderdeclareswar}

<div class="api-body">
<p>War has been declared.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### FactionLeaderIssuesEdict {#factionleaderissuesedict}

<div class="api-body">
<p>Fired when a faction issues an edict.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### FactionLeaderSignsPeaceTreaty {#factionleadersignspeacetreaty}

<div class="api-body">
<p>A peace treaty has been signed.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### FactionPoliticsGovernmentActionTriggered {#factionpoliticsgovernmentactiontriggered}

<div class="api-body">
<p>Fired when a custom scripted action must be executed for a particular politics government type.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a><br><strong>context:action_key()</strong> (<em>string</em>) – The action key.<br><strong>context.string</strong> (<em>string</em>) – The faction key (<code>rebels</code> for rebels).</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### FactionPoliticsGovernmentTypeChanged {#factionpoliticsgovernmenttypechanged}

<div class="api-body">
<p>Fired when politics government type has changed.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a><br><strong>context.string</strong> (<em>string</em>) – The faction key (<code>rebels</code> for rebels).</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### FactionRoundStart {#factionroundstart}

<div class="api-body">
<p>Faction starts the round.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a><br><strong>context.string</strong> (<em>string</em>) – The faction key (<code>rebels</code> for rebels).</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### FactionSecessionEnd {#factionsecessionend}

<div class="api-body">
<p>Fired when secession in faction ends.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a><br><strong>context.string</strong> (<em>string</em>) – The faction key (<code>rebels</code> for rebels).</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### FactionSubjugatesOtherFaction {#factionsubjugatesotherfaction}

<div class="api-body">
<p>A faction subjugates another faction.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a><br><a href="./rome2-campaign-api#faction-script-interface"><strong>context:other_faction()</strong> (<em>FACTION</em>)</a><br><strong>context.string</strong> (<em>string</em>) – The faction key (<code>rebels</code> for rebels).</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### FactionTurnEnd {#factionturnend}

<div class="api-body">
<p>Faction ends its turn.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a><br><strong>context.string</strong> (<em>string</em>) – The faction key (<code>rebels</code> for rebels).</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### FactionTurnStart {#factionturnstart}

<div class="api-body">
<p>Faction starts its turn.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a><br><strong>context.string</strong> (<em>string</em>) – The faction key (<code>rebels</code> for rebels).</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### LandTradeRouteRaided {#landtraderouteraided}

<div class="api-body">
<p>A character has raided a land trade route.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### PendingBankruptcy {#pendingbankruptcy}

<div class="api-body">
<p>The faction is about to go bankrupt.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a><br><strong>context.string</strong> (<em>string</em>) – The faction key (<code>rebels</code> for rebels).</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### PositiveDiplomaticEvent {#positivediplomaticevent}

<div class="api-body">
<p>Fires when a user performs a positive diplomatic action.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><a href="./rome2-campaign-api#faction-script-interface"><strong>context:proposer()</strong> (<em>FACTION</em>)</a><br><a href="./rome2-campaign-api#faction-script-interface"><strong>context:recipient()</strong> (<em>FACTION</em>)</a><br><strong>context:is_alliance()</strong> (<em>boolean</em>)<br><strong>context:is_military_access()</strong> (<em>boolean</em>)<br><strong>context:is_peace_treaty()</strong> (<em>boolean</em>)<br><strong>context:is_trade_agreement()</strong> (<em>boolean</em>)</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### ResearchCompleted {#researchcompleted}

<div class="api-body">
<p>Research has been completed in this slot.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a><br><strong>context.string</strong> (<em>string</em>) – The faction key (<code>rebels</code> for rebels).</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### ResearchStarted {#researchstarted}

<div class="api-body">
<p>Research has been started.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a><br><strong>context.string</strong> (<em>string</em>) – The faction key (<code>rebels</code> for rebels).</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### SeaTradeRouteRaided {#seatraderouteraided}

<div class="api-body">
<p>A character has raided a sea trade route.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### TradeNodeConnected {#tradenodeconnected}

<div class="api-body">
<p>Fired when a character enters a trade node and establishes a trade route.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### TradeRouteEstablished {#traderouteestablished}

<div class="api-body">
<p>A trade route has been established with this faction.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a><br><strong>context.string</strong> (<em>string</em>) – The faction key (<code>rebels</code> for rebels).</td></tr></tbody></table>
</div>

</div>

## Regions and buildings {#regions-and-buildings}

<p class="api-meta">22 events · <a href="#top">back to index</a></p>

<div class="api-method">

### BuildingCompleted {#buildingcompleted}

<div class="api-body">
<p>A building has been completed.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#building-script-interface"><strong>context:building()</strong> (<em>BUILDING</em>)</a><br><a href="./rome2-campaign-api#garrison-residence-script-interface"><strong>context:garrison_residence()</strong> (<em>GARRISON_RESIDENCE</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### BuildingConstructionIssuedByPlayer {#buildingconstructionissuedbyplayer}

<div class="api-body">
<p>Fired when the player adds a building to the queue.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#garrison-residence-script-interface"><strong>context:garrison_residence()</strong> (<em>GARRISON_RESIDENCE</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CampaignBuildingDamaged {#campaignbuildingdamaged}

<div class="api-body">
<p>A building is damaged.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#garrison-residence-script-interface"><strong>context:garrison_residence()</strong> (<em>GARRISON_RESIDENCE</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### GarrisonAttackedEvent {#garrisonattackedevent}

<div class="api-body">
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><a href="./rome2-campaign-api#garrison-residence-script-interface"><strong>context:garrison_residence()</strong> (<em>GARRISON_RESIDENCE</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### GarrisonOccupiedEvent {#garrisonoccupiedevent}

<div class="api-body">
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><a href="./rome2-campaign-api#garrison-residence-script-interface"><strong>context:garrison_residence()</strong> (<em>GARRISON_RESIDENCE</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### GarrisonResidenceCaptured {#garrisonresidencecaptured}

<div class="api-body">
<p>A garrison residence (settlement, fort, port etc.) has been captured.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### RecruitmentItemIssuedByPlayer {#recruitmentitemissuedbyplayer}

<div class="api-body">
<p>Fired when the player adds a unit to the queue.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### RegionChangedFaction {#regionchangedfaction}

<div class="api-body">
<p>Fired when a region changes faction.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#region-script-interface"><strong>context:region()</strong> (<em>REGION</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### RegionGainedDevlopmentPoint {#regiongaineddevlopmentpoint}

<div class="api-body">
<p>Region gained a development point.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#region-script-interface"><strong>context:region()</strong> (<em>REGION</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### RegionIssuesDemands {#regionissuesdemands}

<div class="api-body">
<p>This region has issued demands.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### RegionRebels {#regionrebels}

<div class="api-body">
<p>This region has started rebelling.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### RegionRiots {#regionriots}

<div class="api-body">
<p>This region has started riots.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### RegionSelected {#regionselected}

<div class="api-body">
<p>Fired when a region is selected.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### RegionStrikes {#regionstrikes}

<div class="api-body">
<p>This region has started striking.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### RegionTurnEnd {#regionturnend}

<div class="api-body">
<p>Region ends its turn.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#region-script-interface"><strong>context:region()</strong> (<em>REGION</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### RegionTurnStart {#regionturnstart}

<div class="api-body">
<p>Region starts its turn.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#region-script-interface"><strong>context:region()</strong> (<em>REGION</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### SettlementDeselected {#settlementdeselected}

<div class="api-body">
<p>Triggers when a settlement has been deselected on the campaign map.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### SettlementSelected {#settlementselected}

<div class="api-body">
<p>Fired when the player selects a settlement on the map.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#garrison-residence-script-interface"><strong>context:garrison_residence()</strong> (<em>GARRISON_RESIDENCE</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### SlotOpens {#slotopens}

<div class="api-body">
<p>A slot has just opened.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### SlotRoundStart {#slotroundstart}

<div class="api-body">
<p>The start of round for this slot.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#slot-script-interface"><strong>context:region_slot()</strong> (<em>SLOT</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### SlotSelected {#slotselected}

<div class="api-body">
<p>Fired when the player selects a settlement slot on the map.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#garrison-residence-script-interface"><strong>context:garrison_residence()</strong> (<em>GARRISON_RESIDENCE</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### SlotTurnStart {#slotturnstart}

<div class="api-body">
<p>The start of turn for this slot.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#slot-script-interface"><strong>context:region_slot()</strong> (<em>SLOT</em>)</a></td></tr></tbody></table>
</div>

</div>

## Armies and units {#armies-and-units}

<p class="api-meta">16 events · <a href="#top">back to index</a></p>

<div class="api-method">

### AreaCameraEntered {#areacameraentered}

<div class="api-body">
<p>Fired when the camera enters an area trigger.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – The name of the area.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### AreaCameraExited {#areacameraexited}

<div class="api-body">
<p>Fired when the camera exits an area trigger.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### AreaEntered {#areaentered}

<div class="api-body">
<p>Fired when a piece enters an area trigger.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – The name of the area.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### AreaExited {#areaexited}

<div class="api-body">
<p>Fired when a piece exits an area trigger.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – The name of the area.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CampaignArmiesMerge {#campaignarmiesmerge}

<div class="api-body">
<p>Two campaign armies merge.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a><br><a href="./rome2-campaign-api#character-script-interface"><strong>context:target_character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CampaignCoastalAssaultOnCharacter {#campaigncoastalassaultoncharacter}

<div class="api-body">
<p>Fired when a character initiates a coastal assault on a character.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### CampaignCoastalAssaultOnGarrison {#campaigncoastalassaultongarrison}

<div class="api-body">
<p>Fired when a character initiates a coastal assault on a garrison.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### ForceAdoptsStance {#forceadoptsstance}

<div class="api-body">
<p>Fired when a character's military force changes stance.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#military-force-script-interface"><strong>context:military_force()</strong> (<em>MILITARY_FORCE</em>)</a><br><strong>context:stance_adopted()</strong> (<em>number</em>) – The stance.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### MovementPointsExhausted {#movementpointsexhausted}

<div class="api-body">
<p>A general can move no more.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### MultiTurnMove {#multiturnmove}

<div class="api-body">
<p>A character has been issued a movement that will take more than one turn.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#character-script-interface"><strong>context:character()</strong> (<em>CHARACTER</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### ScriptedForceCreated {#scriptedforcecreated}

<div class="api-body">
<p>Fired when a force is created through script.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – The id from your script.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### UnitCompletedBattle {#unitcompletedbattle}

<div class="api-body">
<p>A unit has completed the battle.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#unit-script-interface"><strong>context:unit()</strong> (<em>UNIT</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### UnitCreated {#unitcreated}

<div class="api-body">
<p>A unit has been created.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#unit-script-interface"><strong>context:unit()</strong> (<em>UNIT</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### UnitSelectedCampaign {#unitselectedcampaign}

<div class="api-body">
<p>Fires when a unit card is selected on the campaign map.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### UnitTrained {#unittrained}

<div class="api-body">
<p>A unit is trained.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#unit-script-interface"><strong>context:unit()</strong> (<em>UNIT</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### UnitTurnEnd {#unitturnend}

<div class="api-body">
<p>A unit has ended its turn.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#unit-script-interface"><strong>context:unit()</strong> (<em>UNIT</em>)</a></td></tr></tbody></table>
</div>

</div>

## Missions and dilemmas {#missions-and-dilemmas}

<p class="api-meta">7 events · <a href="#top">back to index</a></p>

<div class="api-method">

### CustomMission {#custommission}

<div class="api-body">
<p>Internal event: does not fire and cannot be used in the script.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### HistoricalEvents {#historicalevents}

<div class="api-body">
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### MissionCancelled {#missioncancelled}

<div class="api-body">
<p>A mission has been cancelled - ie is no longer viable.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#model-script-interface"><strong>context:campaign_model()</strong> (<em>MODEL</em>)</a><br><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### MissionFailed {#missionfailed}

<div class="api-body">
<p>The player has failed a mission.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#model-script-interface"><strong>context:campaign_model()</strong> (<em>MODEL</em>)</a><br><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### MissionIssued {#missionissued}

<div class="api-body">
<p>A mission has been issued to the player.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#model-script-interface"><strong>context:campaign_model()</strong> (<em>MODEL</em>)</a><br><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### MissionNearingExpiry {#missionnearingexpiry}

<div class="api-body">
<p>A mission only has a quarter of its time left before it's too late to complete it.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#model-script-interface"><strong>context:campaign_model()</strong> (<em>MODEL</em>)</a><br><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### MissionSucceeded {#missionsucceeded}

<div class="api-body">
<p>A mission has been successfully completed.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#model-script-interface"><strong>context:campaign_model()</strong> (<em>MODEL</em>)</a><br><a href="./rome2-campaign-api#faction-script-interface"><strong>context:faction()</strong> (<em>FACTION</em>)</a></td></tr></tbody></table>
</div>

</div>

## Battle {#battle}

<p class="api-meta">25 events · <a href="#top">back to index</a></p>

<div class="api-method">

### battle_commanding_ship_routs {#battle-commanding-ship-routs}

<div class="api-body">
<p>The ship containing the fleet admiral has just routed.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### battle_ship_sunk {#battle-ship-sunk}

<div class="api-body">
<p>Fired off when a ship has sunk.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### BattleBoardingActionCommenced {#battleboardingactioncommenced}

<div class="api-body">
<p>Fired each time a ship commences the boarding of an enemy vessel.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### BattleBoardingShip {#battleboardingship}

<div class="api-body">
<p>Gets triggered when the order to board a ship is issued.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### BattleCommandingUnitRouts {#battlecommandingunitrouts}

<div class="api-body">
<p>Fires off an event for when a unit that has a commanding general attached to it routs.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### BattleCompleted {#battlecompleted}

<div class="api-body">
<p>A battle has been completed on the campaign map.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### BattleConflictPhaseCommenced {#battleconflictphasecommenced}

<div class="api-body">
<p>Fired once at the start of conflict.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### BattleDeploymentPhaseCommenced {#battledeploymentphasecommenced}

<div class="api-body">
<p>Fired once at the start of deployment.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### BattleFortPlazaCaptureCommenced {#battlefortplazacapturecommenced}

<div class="api-body">
<p>Fired each time an attacking unit starts capturing the capture location inside a fort.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### BattleShipAttacksEnemyShip {#battleshipattacksenemyship}

<div class="api-body">
<p>Gets fired off for every attack order executed by a ship.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### BattleShipCaughtFire {#battleshipcaughtfire}

<div class="api-body">
<p>A ship just caught fire.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### BattleShipMagazineExplosion {#battleshipmagazineexplosion}

<div class="api-body">
<p>Fired off when a ship explodes.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### BattleShipRouts {#battleshiprouts}

<div class="api-body">
<p>Fires off whenever a ship enters the rout state of morale.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### BattleShipRunAground {#battleshiprunaground}

<div class="api-body">
<p>Fired off when a ship collides with the terrain.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### BattleShipSailingIntoWind {#battleshipsailingintowind}

<div class="api-body">
<p>Fired off when a ship is sailing approximately into the wind.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### BattleShipSurrendered {#battleshipsurrendered}

<div class="api-body">
<p>Fired off when a ship surrenders.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### BattleUnitAttacksBuilding {#battleunitattacksbuilding}

<div class="api-body">
<p>Gets fired off for every attack order executed by a unit.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### BattleUnitAttacksEnemyUnit {#battleunitattacksenemyunit}

<div class="api-body">
<p>Gets fired off for every attack order executed by a unit.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### BattleUnitAttacksWalls {#battleunitattackswalls}

<div class="api-body">
<p>Gets fired off for every attack order executed by a unit when attacking a fort building.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### BattleUnitCapturesBuilding {#battleunitcapturesbuilding}

<div class="api-body">
<p>Gets fired each time a building has a new alliance as an owner, initiated by a unit.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### BattleUnitDestroysBuilding {#battleunitdestroysbuilding}

<div class="api-body">
<p>Gets fired each time a building gets destroyed by a unit.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### BattleUnitRouts {#battleunitrouts}

<div class="api-body">
<p>Fires off an event for when a unit enters rout.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### BattleUnitUsingWall {#battleunitusingwall}

<div class="api-body">
<p>Fires off when a unit attaches itself to a wall.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### HistoricBattleEvent {#historicbattleevent}

<div class="api-body">
<p>Events fired from Historic battle, will send the name of next battle to be played.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – The name of the battle.<br><a href="./rome2-campaign-api#uicomponent"><strong>context.component</strong> (<em>UIComponent</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### PendingBattle {#pendingbattle}

<div class="api-body">
<p>A battle is about to occur.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><a href="./rome2-campaign-api#model-script-interface"><strong>context:model()</strong> (<em>MODEL</em>)</a><br><a href="./rome2-campaign-api#pending-battle-script-interface"><strong>context:pending_battle()</strong> (<em>PENDING_BATTLE</em>)</a></td></tr></tbody></table>
</div>

</div>

## Interface {#interface}

<p class="api-meta">31 events · <a href="#top">back to index</a></p>

<div class="api-method">

### AdviceDismissed {#advicedismissed}

<div class="api-body">
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – The advice key.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### AdviceFinishedTrigger {#advicefinishedtrigger}

<div class="api-body">
<p>Notify scripters when current advice has finished playing.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### AdviceIssued {#adviceissued}

<div class="api-body">
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – The advice key.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### AdviceSuperseded {#advicesuperseded}

<div class="api-body">
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – The advice key.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### BuildingCardSelected {#buildingcardselected}

<div class="api-body">
<p>Fires when a building card is clicked on the HUD.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – The building key.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### BuildingInfoPanelOpenedCampaign {#buildinginfopanelopenedcampaign}

<div class="api-body">
<p>Triggers when the building info panel is opened by the user in the campaign game.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### CameraMoverCancelled {#cameramovercancelled}

<div class="api-body">
<p>When the camera controller is cancelled before completion.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### CameraMoverFinished {#cameramoverfinished}

<div class="api-body">
<p>When the camera reaches the end of its path, or when another camera transition cuts in.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### ComponentCreated {#componentcreated}

<div class="api-body">
<p>Fires when a Component is first created (at end of RunScript).</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### ComponentLClickUp {#componentlclickup}

<div class="api-body">
<p>Triggered when a user clicks on any component.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – The name of the UI component.<br><a href="./rome2-campaign-api#uicomponent"><strong>context.component</strong> (<em>UIComponent</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### ComponentMouseOn {#componentmouseon}

<div class="api-body">
<p>Triggered when a user mouses over any component.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – The name of the UI component.<br><a href="./rome2-campaign-api#uicomponent"><strong>context.component</strong> (<em>UIComponent</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### ComponentMoved {#componentmoved}

<div class="api-body">
<p>Triggered when a user releases the left button after dragging an item.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – The name of the UI component.<br><a href="./rome2-campaign-api#uicomponent"><strong>context.component</strong> (<em>UIComponent</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### EncylopediaEntryRequested {#encylopediaentryrequested}

<div class="api-body">
<p>Fired when an encyclopedia entry is requested.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – The key of the entry.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### EventMessageOpenedBattle {#eventmessageopenedbattle}

<div class="api-body">
<p>Triggers when a dropdown message is opened by the user.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### EventMessageOpenedCampaign {#eventmessageopenedcampaign}

<div class="api-body">
<p>Triggers when a dropdown message is opened by the user.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – The name of the message.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### FrontendScreenTransition {#frontendscreentransition}

<div class="api-body">
<p>Triggers when we change screens in the frontend.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – The name of the screen.<br><a href="./rome2-campaign-api#uicomponent"><strong>context.component</strong> (<em>UIComponent</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### HudRefresh {#hudrefresh}

<div class="api-body">
<p>Triggers when the HUD is reconstructed.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### IncomingMessage {#incomingmessage}

<div class="api-body">
<p>Triggers when a dropdown message first starts falling down the screen.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – The name of the message.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### LoadingScreenDismissed {#loadingscreendismissed}

<div class="api-body">
<p>Triggers when the loading screen is dismissed by the player.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### PanelAdviceRequestedBattle {#paneladvicerequestedbattle}

<div class="api-body">
<p>Triggers when the user clicks on the request advice button on a panel in battle.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – A text from the game.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### PanelAdviceRequestedCampaign {#paneladvicerequestedcampaign}

<div class="api-body">
<p>Triggers when the user clicks on the request advice button on a panel in the campaign game.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – A text from the game.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### PanelClosedBattle {#panelclosedbattle}

<div class="api-body">
<p>Triggers when a UI panel is closed by the user in battle.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – The name of the panel.<br><a href="./rome2-campaign-api#uicomponent"><strong>context.component</strong> (<em>UIComponent</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### PanelClosedCampaign {#panelclosedcampaign}

<div class="api-body">
<p>Triggers when a UI panel is closed by the user in the campaign game.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – The name of the panel.<br><a href="./rome2-campaign-api#uicomponent"><strong>context.component</strong> (<em>UIComponent</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### PanelOpenedBattle {#panelopenedbattle}

<div class="api-body">
<p>Triggers when a UI panel is opened by the user in battle.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – The name of the panel.<br><a href="./rome2-campaign-api#uicomponent"><strong>context.component</strong> (<em>UIComponent</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### PanelOpenedCampaign {#panelopenedcampaign}

<div class="api-body">
<p>Triggers when a UI panel is opened by the user in the campaign game.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – The name of the panel.<br><a href="./rome2-campaign-api#uicomponent"><strong>context.component</strong> (<em>UIComponent</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### ShortcutTriggered {#shortcuttriggered}

<div class="api-body">
<p>Fired when a keyboard shortcut is triggered.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – The name of the shortcut.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### TechnologyInfoPanelOpenedCampaign {#technologyinfopanelopenedcampaign}

<div class="api-body">
<p>Triggers when the technology info panel is opened by the user in the campaign game.</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### TooltipAdvice {#tooltipadvice}

<div class="api-body">
<p>Triggers when a tooltip cycles through all of its available lines (only happens at end of first sequence).</p>
<div class="api-note"><p>Probably never fires: we found no code in the game that triggers it.</p></div>
</div>

</div>

<div class="api-method">

### TouchUsed {#touchused}

<div class="api-body">
<p>Trigger when touch controls have been used.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td>Empty.</td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### UICreated {#uicreated}

<div class="api-body">
<p>Fires when the UI is first created.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – The name of the UI.<br><a href="./rome2-campaign-api#uicomponent"><strong>context.component</strong> (<em>UIComponent</em>)</a></td></tr></tbody></table>
</div>

</div>

<div class="api-method">

### UIDestroyed {#uidestroyed}

<div class="api-body">
<p>Fires when the UI is destroyed.</p>
<table class="api-fields"><tbody><tr><th>Context</th><td><strong>context.string</strong> (<em>string</em>) – The name of the UI.</td></tr></tbody></table>
</div>

</div>

