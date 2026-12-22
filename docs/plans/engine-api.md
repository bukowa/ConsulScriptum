# Engine Lua API reference from the game binaries

Goal: a reference of every engine Lua function (arguments, types, return value, what it does, when it does
nothing, crash risks) for Attila, Rome II and ToB, read from the game code instead of guessed. One source, three
uses: the website, LuaLS stubs for autocomplete in editors, and a local reference for agents writing mods.

## Shape

```
scripts/extract_engine_api.py         # KB -> work packets (not committed, scratch/engine_api/)
api/<game>/<mode>/<INTERFACE>.json    # annotated methods, one file per interface (committed, the source)
scripts/check_engine_api.py           # api/*.json vs packets + KB: coverage, verbatim evidence, argument counts
scripts/check_engine_api_windows.py   # api/*.json vs the Windows game DLL: same interfaces and method names
scripts/check_engine_api_windows_code.py  # api/*.json vs the Windows Attila code: argument and return types
scripts/generate_api_reference.py     # api/*.json -> docs/reference/<game>-api.md + api/<game>.lua
```

- **KB:** the twdll Knowledge Base, `twdll/.twdll/extract/attila_linux_64.sqlite` (Attila Linux has DWARF names).
  Its path is an argument; `make docs-gen` does not need it.
- **Method list:** the engine's registration tables (`{name, function}`), not the old `logregistry` dump. They
  also hold interfaces the dump missed (`MILITARY_FORCE_BUILDING_SCRIPT_INTERFACE`, horde buildings).
- **Annotation:** a model fills the JSON from one packet. Every claim cites a pseudocode line; what the code
  does not show is `unknown`. Trivial getters may be batched through a cheaper model.
- **Verification:** a script checks argument counts and types against the reads in the code; a second model of
  another family re-checks each entry. Disagreements are marked for review. Crash hypotheses are checked in game.

## Queue

1. [x] Pilot: Attila campaign `MILITARY_FORCE_SCRIPT_INTERFACE` + `MILITARY_FORCE_BUILDING(_LIST)_SCRIPT_INTERFACE`:
   extraction script, JSON schema, annotated JSON, generator to markdown + LuaLS stubs.
2. [x] Attila campaign: every other interface, `GAME` (`EMPIRECAMPAIGN::SCRIPTING_INTERFACE`) last.
   544 methods, all pass `check_engine_api.py`; 6 `GAME` methods with a variable argument count carry a
   manual `params_note`.
   - [ ] Confirm in game the claims marked "as decompiled" (integer division in `percentage_of_*_killed`,
     `upkeep_expenditure_percent`, `action_points_remaining_percent`) and the argument order of
     `date_and_week_in_range`.
3. [x] Attila battle: `empire_battle`, `battle.*`, `battle_vector` and the like. 23 interfaces, 312 methods, all pass
   `check_engine_api.py`.
   - Pages: `attila-campaign-api`, `attila-battle-api`; `attila-api` only links to them and forwards old section links.
   - [ ] The Lua layer (`battle_manager`, `script_unit`, ...) comes from the `.lua` files in the packs, separately.
   - Compared with CA's wiki pages for the Attila kit. Their text is not copied: every fact taken from there was first
     found in the game code. Known mistakes on those pages: `withdraw()` without its argument, x and y of the
     location and visibility triggers, the second argument of `attack_unit`.
4. [ ] Events. Known to the game / can fire: Attila 211 / 170, Rome II 218 / 182, ToB 224 / 181. An event with no code
   that fires it stays on the page with a note; only names the game does not contain are removed.
   - [x] Event lists of all three games, with `context` functions, their types, `context.string` and
     `context.component`, read from each game's own DLL.
   - Source: `api/<game>/events.json`; `scripts/generate_events_reference.py` makes the pages (part of `make docs-gen`).
   - [ ] Confirm in game with `/consul_debug_events`, which logs every event the game fires, listed or not.
5. [x] Rome II and ToB: method presence from their registration tables; every method shared with Attila is compared
   with it in the game code, and only the differences are described anew.
   - [x] ToB: 889 methods. 856 are shared with Attila; 7 of them take other arguments or behave differently, 33 are new.
   - [x] Rome II: 784 methods. 749 are shared with Attila; 9 of them take other arguments or behave differently, 35 are new.
     It has no `is_null_interface()`.
6. [x] `UIComponent`: Attila and ToB 95 methods, Rome II 86, on a page of its own (`<game>-uicomponent`). Order and types of the arguments compared with the code of
   Rome II and ToB; the order differs from CA's Troy page in places (`SetOpacity`, `SetImageColour`).
   - [ ] The Attila entries have no `evidence` quotes yet, so `check_engine_api.py` does not cover them.

The `evidence` quotes that `check_engine_api.py` needs are not committed: run it on a local copy of the JSON that has them.
