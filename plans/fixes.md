# Required fixes

Nothing here is fixed yet. "Read in code" means the problem was not reproduced in the game.

## Exterminare can kill the wrong character

- **Where:** `consul_scripts.exterminare.start` in `src/consul/consul.lua`, both the `CharacterSelected` and the `SettlementSelected` handler.
- **Problem:** the target is built from the faction and the forename. `get_forename()` returns the key of the name (`names_name_...`), not of the person, and the game draws names at random without checking whether one is already in use. When two characters of a faction share a forename, `kill_character` takes the first match, which can be the other one, and destroys their army too.
- **Fix:** target the character by number, as Impetus does: `"character_cqi:" .. char:cqi()`. `cqi()` exists in all three games.
- **How we know:** read in code (Attila).
- **Test:** with two characters that share a forename in one faction, click the second one: only that one dies. Repeat for a settlement with a garrison.

## Custodes Vocati ignores the general after a settlement was clicked first

- **Where:** `consul_scripts.force_exchange_garrison.start` in `src/consul/consul.lua`.
- **Problem:** clicking a settlement before any general stores it in `_settlement`, and only switching the entry off clears it. From then on every settlement click tries the settlement-to-settlement swap, which the code itself marks as not working, and the selected general is never used.
- **Fix:** remove the settlement-to-settlement swap and keep general, then settlement.
- **How we know:** reproduced on the real script with a fake game: settlement 1, general, settlement 2 swaps 1 with 2.
- **Test:** switch the entry on, click a settlement, a general and another settlement: the general swaps with the last settlement.

## Rewrite `pprinter`

- **Problem 1:** about 1300 lines, with most types written out three times, once per game.
- **Problem 2:** it calls methods that need an argument without one, so it prints made-up values. A general with traits shows `has_trait = false`, `trait_level = -1` and `trait_points = 0`.
- **Problem 3:** a slot list passed straight to `consul.pretty` is not formatted (inside a region or settlement it is): `format` looks for `slot_list_script_interface`, but the function is called `slot_list_interface`.
- **Fix:** design not agreed yet.
- **How we know:** read in code.
