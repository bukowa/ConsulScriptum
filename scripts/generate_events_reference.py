"""Generate the events page of one game from api/<game>/events.json.

Usage: python generate_events_reference.py <events_json> <game_name> <output_md>
"""
import json
import os
import re
import sys

from generate_api_reference import SEARCH_NAMES, anchor, front_matter, full_name, inline_html, short_name

GROUPS = ["Campaign and turns", "Characters", "Factions and diplomacy", "Regions and buildings", "Armies and units",
          "Missions and dilemmas", "Battle", "Interface"]
API_PAGES = {"attila": "attila-campaign-api", "rome2": "rome2-campaign-api", "tob": "tob-campaign-api"}
NEVER_FIRES = "Probably never fires: we found no code in the game that triggers it."
FIELDS = ("string", "component")

INTRO = """The events the game can report to your script, and what it hands to your function in `context`.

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

"""

NO_TABLE = {
    "attila": "The first line creates the table if the game's scripts did not. `BattleBoardingShip` and `TouchUsed` have none, "
              "and without that line `table.insert` fails.",
}
NO_TABLE_DEFAULT = "The first line creates the table if the game's scripts did not."

FIELD_NOTE = "`context.string` and `context.component` are plain values: read them with a dot and no brackets."

OWN_EVENTS = """## Your own events {#your-own-events}

In a campaign script, `cm` can also call listeners by hand. Register the event first, then trigger it:

```lua
cm:register_event("MyEvent")

table.insert(events.MyEvent, function(context)
    -- context.string is "hello"
end)

cm:trigger_event("MyEvent", nil, "hello")
```

- Keep the `nil`. `trigger_event` skips the first value after the name, so `cm:trigger_event("MyEvent", "hello")` leaves `context.string` empty.
- This only runs the listeners. Triggering `CharacterCreated` does not create a character.

"""


def context_line(value, page):
    name = value["name"]
    call = f"context.{name}" if name in FIELDS else f"context:{name}()"
    doc = f" – {inline_html(value['doc'])}" if value["doc"] else ""
    kind = value["type"]
    if kind == "UIComponent":
        page = page.replace("-campaign-api", "-uicomponent")
    if kind == "UIComponent" or kind.endswith("_SCRIPT_INTERFACE"):
        return f'<a href="./{page}#{anchor(kind)}"><strong>{call}</strong> (<em>{short_name(kind)}</em>)</a>{doc}'
    return f"<strong>{call}</strong> (<em>{kind}</em>){doc}"


def render_event(f, event, page):
    f.write('<div class="api-method">\n\n')
    f.write(f'### {event["name"]} {{#{anchor(event["name"])}}}\n\n')
    f.write('<div class="api-body">\n')
    if event["summary"]:
        f.write(f"<p>{inline_html(event['summary'])}</p>\n")
    fires = event.get("fires", True)
    if event["context"] or fires:
        cell = "<br>".join(context_line(v, page) for v in event["context"]) or "Empty."
        f.write(f'<table class="api-fields"><tbody><tr><th>Context</th><td>{cell}</td></tr></tbody></table>\n')
    if not fires:
        f.write(f'<div class="api-note"><p>{NEVER_FIRES}</p></div>\n')
    f.write("</div>\n\n</div>\n\n")


def index_link(event):
    dead = "" if event.get("fires", True) else ' class="dead"'
    name = re.sub(r"(?<=[a-z])(?=[A-Z])", "<wbr>", event["name"])
    return f'<a href="#{anchor(event["name"])}"{dead}>{name}</a>\n'


def generate_page(data, game_name, output_file):
    game, events = data["game"], data["events"]
    unknown = {e["group"] for e in events} - set(GROUPS)
    if unknown:
        sys.exit(f"[ERROR] unknown groups: {sorted(unknown)}")
    groups = [(g, [e for e in events if e["group"] == g]) for g in GROUPS]
    with open(output_file, "w", encoding="utf-8", newline="\n") as f:
        f.write(front_matter(f"{SEARCH_NAMES[game_name]} Script Events - Lua Event List",
                             f"All script events of {full_name(game_name)} and the values each one passes to your Lua function.",
                             "pageClass: engine-api\noutline: [2, 3]\n"))
        f.write(f"# {game_name} Event Reference {{#top}}\n\n{INTRO}")
        f.write(f"{NO_TABLE.get(game, NO_TABLE_DEFAULT)}\n\n{FIELD_NOTE}\n\n")
        f.write("Dimmed names below probably never fire.\n\n")
        for title, members in groups:
            f.write(f'<p class="api-group">{title}</p>\n<div class="api-methods names">\n')
            f.writelines(index_link(e) for e in members)
            f.write("</div>\n\n")
        if game == "attila":
            f.write(OWN_EVENTS)
        for title, members in groups:
            f.write(f"## {title} {{#{title.lower().replace(' ', '-')}}}\n\n")
            f.write(f'<p class="api-meta">{len(members)} events · <a href="#top">back to index</a></p>\n\n')
            for event in members:
                render_event(f, event, API_PAGES[game])


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print(__doc__)
        sys.exit(1)
    source, name, output = sys.argv[1:]
    with open(source, encoding="utf-8") as source_file:
        generate_page(json.load(source_file), name, output)
    print(f"Successfully generated {os.path.basename(output)}")
