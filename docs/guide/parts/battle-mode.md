Consul works in campaign battles in all three games. In ToB it is always available. In Rome II and Attila you turn it on with `/use_in_battle`.

**Technical Note**: Rome II and Attila load Consul's file in every battle, but they provide `UIComponent` and the battle API only to a battle script, and a normal battle has none. Without `UIComponent` Consul cannot show its window or console, so it does not work at all. `/use_in_battle` tells the campaign to use Consul's battle script. Custom and historical battles do not start from a campaign, so this does not work there.

See the full [Battle Mode](/guide/battle-mode-scripting) guide for instructions and example scripts.
