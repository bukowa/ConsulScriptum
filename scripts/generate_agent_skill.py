"""Generate the reference files of the total-war-lua-api agent skill from api/.

Writes <output_dir>/<game>/index.md, events.md, UIComponent.md, campaign/<INTERFACE>.md and battle/<interface>.md.
Every method and event is one "## name" entry that ends with a blank line, so an agent can grep a single entry.

Usage: python generate_agent_skill.py <api_dir> <output_dir>
"""
import json
import os
import shutil
import sys

from generate_api_reference import crashes, full_name, group_interfaces, load_annotated
from generate_events_reference import FIELDS, NEVER_FIRES
from generate_events_reference import GROUPS as EVENT_GROUPS

GAMES = {"attila": "Attila", "rome2": "Rome II", "tob": "Thrones of Britannia"}
WARNING = ("> Reverse-engineered from the game's code. Not official, not tested in game, and it can be wrong: "
           "test what you depend on.\n\n")

EVENTS_INTRO = """Add a function to the event's table. The first line creates the table if the game's scripts did not:

```lua
events.FactionTurnStart = events.FactionTurnStart or {}

table.insert(events.FactionTurnStart, function(context)
    local faction = context:faction()
end)
```

`context.string` and `context.component` are plain values: read them with a dot and no brackets.

"""


def text(value):
    return " ".join(value.replace("top of the page", "top of this file").split())


def described(head, doc):
    return f"- {head}: {text(doc)}\n" if doc else ""


def pitfall(value):
    return f"- {'CAN CRASH' if crashes(value) else 'Note'}: {text(value)}\n"


def signature(name, params, returns):
    args = ", ".join(f"{p['name']}: {p['type']}" for p in params)
    result = ", ".join(r["type"] for r in returns)
    return f"{name}({args})" + (f" -> {result}" if result else "")


def render_method(method):
    entry = f"## {signature(method['name'], method['params'], method['returns'])}\n{text(method['summary'])}\n"
    if method.get("params_note"):
        entry += described("arguments", method["params_note"])
    entry += "".join(described(f"`{p['name'].rstrip('?')}`", p["doc"]) for p in method["params"])
    entry += "".join(described(f"returns `{r['type']}`", r["doc"]) for r in method["returns"])
    entry += "".join(pitfall(p) for p in method["pitfalls"])
    return entry + "\n"


def render_interface(data):
    page = f"# {data['interface']} ({full_name(GAMES[data['game']])})\n\n{WARNING}{text(data['summary'])}\n\n"
    if data.get("constructor"):
        page += f"Constructor: `{signature(data['interface'], data['constructor']['params'], [])}`\n\n"
    if data.get("example"):
        page += f"```lua\n{data['example']}\n```\n\n"
    if data.get("notes"):
        page += "".join(pitfall(n) for n in data["notes"]) + "\n"
    return page + "".join(render_method(m) for m in data["methods"])


def render_event(event):
    entry = f"## {event['name']}\n" + (f"{text(event['summary'])}\n" if event["summary"] else "")
    for value in event["context"]:
        name = value["name"]
        call = f"context.{name}" if name in FIELDS else f"context:{name}()"
        entry += f"- `{call}` -> {value['type']}" + (f": {text(value['doc'])}" if value["doc"] else "") + "\n"
    if not event.get("fires", True):
        entry += f"- Note: {NEVER_FIRES}\n"
    elif not event["context"]:
        entry += "- `context` has no values to read.\n"
    return entry + "\n"


def render_events(game, events):
    page = f"# Events ({full_name(GAMES[game])})\n\n{WARNING}{EVENTS_INTRO}"
    for group in EVENT_GROUPS:
        page += f"# {group}\n\n" + "".join(render_event(e) for e in events if e["group"] == group)
    return page


def reference_path(data):
    name = f"{data['interface']}.md"
    return name if data["mode"] == "ui" else f"{data['mode']}/{name}"


def index_line(data):
    summary = text(data["summary"]).split(". ")[0].rstrip(".")
    count = len(data["methods"])
    return f"- `{reference_path(data)}` ({count} method{'' if count == 1 else 's'}): {summary}.\n"


def render_index(game, interfaces, events):
    page = f"# Lua API index ({full_name(GAMES[game])})\n\n{WARNING}"
    page += f"- `events.md` ({len(events)} events): what the game reports to a script, and what `context` holds.\n"
    page += index_line(interfaces["UIComponent"])
    for mode in ("campaign", "battle"):
        names = sorted(n for n, d in interfaces.items() if d["mode"] == mode)
        for title, members in group_interfaces(names, mode):
            page += f"\n## {mode.capitalize()}: {title.lower()}\n\n" + "".join(index_line(interfaces[n]) for n in members)
    return page


def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content.rstrip("\n") + "\n")


def generate(api_dir, output_dir):
    for game in GAMES:
        interfaces = load_annotated(os.path.join(api_dir, game))
        with open(os.path.join(api_dir, game, "events.json"), encoding="utf-8") as f:
            events = json.load(f)["events"]
        target = os.path.join(output_dir, game)
        shutil.rmtree(target, ignore_errors=True)
        write(os.path.join(target, "index.md"), render_index(game, interfaces, events))
        write(os.path.join(target, "events.md"), render_events(game, events))
        for data in interfaces.values():
            write(os.path.join(target, reference_path(data)), render_interface(data))
        print(f"[OK] {game}: {sum(len(d['methods']) for d in interfaces.values())} methods, {len(events)} events")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)
    generate(*sys.argv[1:])
