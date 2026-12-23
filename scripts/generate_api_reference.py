"""Generate a game's engine API reference (markdown) and LuaLS stubs.

With an api dir, <output_md> is a short overview and the reference goes next to it, one page per mode
(<game>-campaign-api.md, <game>-battle-api.md): an index of interfaces, then each interface with its methods.
UIComponent, which works in every mode, has a page of its own (<game>-uicomponent.md), grouped by topic.
Interfaces annotated in api/<game>/<mode>/<INTERFACE>.json get arguments,
return values, pitfalls and their evidence; the others list the method names from the engine dump. Without an api dir, writes the single names-only page.

Usage: python generate_api_reference.py <input_log> <game_name> <output_md> [<api_dir> <output_stubs>]
"""
import glob
import json
import os
import re
import sys


def parse_dump(file_path):
    """Method names per interface from a logregistry dump: ["NAME"] = { ["method"] = "function: ...", }."""
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    tables = {}
    for match in re.finditer(
        r'^  \["(?P<name>.*_SCRIPT_INTERFACE|UIComponent|GAME)"\] = \{', content, re.MULTILINE
    ):
        start = match.end()
        end = re.search(r"^  \}", content[start:], re.MULTILINE)
        if not end:
            continue
        functions = re.findall(r'\["(?P<func>.*)"\] = "function: .*?"', content[start:start + end.start()])
        if functions:
            tables[match.group("name")] = sorted(functions)
    return tables


def load_annotated(api_dir):
    interfaces = {}
    for path in sorted(glob.glob(os.path.join(api_dir, "*", "*.json"))):
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        interfaces[data["interface"]] = data
    return interfaces


def anchor(name):
    return name.lower().replace("_", "-").replace(".", "-")


def prose(text):
    """Markdown text for VitePress, which compiles pages as Vue templates: tags and {{ }} must not reach it."""
    parts = text.split("`")
    for i in range(0, len(parts), 2):
        parts[i] = parts[i].replace("<", "&lt;").replace(">", "&gt;").replace("{{", "&#123;&#123;")
    return "`".join(parts)


def crashes(pitfall):
    return "crash" in pitfall.lower()


def method_id(interface, method):
    return f"{anchor(interface)}-{method['name'].replace('_', '-')}"


def inline_html(text):
    parts = html(text).split("`")
    return "".join(f"<code>{x}</code>" if i % 2 else x for i, x in enumerate(parts))


def receiver(interface):
    return short_name(interface).lower().removeprefix("battle.")


def param_name(param):
    """An optional argument is stored as "name?", the LuaLS notation."""
    return param["name"].rstrip("?")


def optional(param):
    return param["name"].endswith("?")


def optional_first(params):
    """UIComponent methods such as SetOpacity([all_states, ]opacity) take the optional flag before the rest."""
    return len(params) > 1 and optional(params[0]) and not optional(params[-1])


def signature(params):
    """Sphinx notation: optional arguments, last except for optional_first(), in brackets."""
    required = ", ".join(param_name(p) for p in params if not optional(p))
    rest = ", ".join(param_name(p) for p in params if optional(p))
    if not rest:
        return required
    if optional_first(params):
        return f"[{rest}, ]{required}"
    return f"{required}[, {rest}]" if required else f"[{rest}]"


def type_html(type_text, known):
    return " | ".join(f'<a href="#{anchor(t)}"><em>{t}</em></a>' if t in known else f"<em>{html(t)}</em>"
                      for t in type_text.split("|"))


def render_method(f, interface, method, known):
    """Sphinx-style entry: the signature as the heading, then a field list and notes.
    Only the method name in the heading reaches the outline (ignore-header), and the heading has
    no links: the local search index takes any #href in it as the section id."""
    args = signature(method["params"])
    f.write('<div class="api-method">\n\n')
    f.write(f'### <span class="ignore-header api-recv">{receiver(interface)}:</span>{method["name"]}'
            f'<span class="ignore-header api-args">({html(args)})</span> {{#{method_id(interface, method)}}}\n\n')
    f.write('<div class="api-body">\n')
    f.write(f"<p>{inline_html(method['summary'])}</p>\n")
    rows = []
    if method["params"] or method.get("params_note"):
        cell = "<br>".join(f"<strong>{param_name(p)}</strong> ({type_html(p['type'], known)}"
                           + (", optional)" if p["name"].endswith("?") else ")")
                           + (f" – {inline_html(p['doc'])}" if p["doc"] else "") for p in method["params"])
        if method.get("params_note"):
            cell += (("<br>" if cell else "") + inline_html(method["params_note"]))
        rows.append(("Parameters", cell))
    docs = [inline_html(r["doc"]) for r in method["returns"] if r["doc"]]
    if docs:
        rows.append(("Returns", "<br>".join(docs)))
    if method["returns"]:
        rows.append(("Return type", " | ".join(type_html(r["type"], known) for r in method["returns"])))
    if rows:
        f.write('<table class="api-fields"><tbody>' + "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in rows) + "</tbody></table>\n")
    render_pitfalls(f, method["pitfalls"])
    f.write("</div>\n\n</div>\n\n")


def render_pitfalls(f, pitfalls):
    dangers = [p for p in pitfalls if crashes(p)]
    notes = [p for p in pitfalls if not crashes(p)]
    if notes:
        f.write('<div class="api-note"><p class="title">Note</p><ul>'
                + "".join(f"<li>{inline_html(p)}</li>" for p in notes) + "</ul></div>\n")
    for p in dangers:
        head, _, rest = p.partition(". ")
        rest = f" {inline_html(rest)}" if rest else ""
        f.write(f'<div class="api-crash"><p><strong>{inline_html(head.rstrip("."))}.</strong>{rest}</p></div>\n')


def render_example(f, data):
    if data.get("example"):
        f.write(f"```lua\n{data['example']}\n```\n\n")
    if data.get("notes"):
        f.write('<div class="api-body">\n')
        render_pitfalls(f, data["notes"])
        f.write("</div>\n\n")


def render_interface(f, data, known):
    name = data["interface"]
    f.write(f"## {short_name(name)} {{#{anchor(name)}}}\n\n")
    f.write(f'<p class="api-meta"><code>{name}</code> · {len(data["methods"])} methods · '
            f'<a href="#top">back to index</a></p>\n\n')
    f.write(f"{prose(data['summary'])}\n\n")
    render_example(f, data)
    for method in data["methods"]:
        render_method(f, name, method, known)


def render_names(f, name, functions):
    f.write(f"## {short_name(name)} {{#{anchor(name)}}}\n\n")
    f.write(f'<p class="api-meta"><code>{name}</code> · Method names only, from the engine dump; not yet read from the game\'s code. '
            '<a href="#top">back to index</a></p>\n\n')
    f.write('<div class="api-methods names">\n')
    for func in functions:
        f.write(f"<span>{html(func)}</span>\n")
    f.write("</div>\n\n")


WARNING = (
    "::: warning Reverse-engineered, not official\n"
    "These descriptions come from reading the game's compiled code, "
    "not from Creative Assembly documentation. They can be wrong. "
    "Test anything you depend on in game, especially the notes on crashes and edge cases.\n"
    ":::\n\n"
)


# What people type into a search engine; the pages themselves say "Rome II".
SEARCH_NAMES = {
    "Rome II": "Total War: Rome 2",
    "Attila": "Total War: Attila",
    "Thrones of Britannia": "Total War: Thrones of Britannia",
}
SLUGS = {"Rome II": "rome2", "Attila": "attila", "Thrones of Britannia": "tob"}


def full_name(game_name):
    return f"{'Total War Saga' if game_name == 'Thrones of Britannia' else 'Total War'}: {game_name}"


def front_matter(title, description, extra=""):
    return f'---\ntitle: "{title}"\ntitleTemplate: false\ndescription: "{description}"\n{extra}---\n\n'


def generate_page(tables, annotated, game_name, mode, output_file):
    """One page per game and mode: an index of interfaces, then each interface with its methods."""
    names = sorted(set(tables) | set(annotated))
    known = set(names)
    examples = ", ".join(short_name(n) for n in PAGE_EXAMPLES[mode])
    with open(output_file, "w", encoding="utf-8", newline="\n") as f:
        f.write(front_matter(
            f"{SEARCH_NAMES[game_name]} {mode.capitalize()} Scripting - Lua API Reference",
            f"{full_name(game_name)} {mode} scripting for modders: every Lua method of {examples} and more, "
            "with arguments, return values and pitfalls.",
            "pageClass: engine-api\noutline: [2, 3]\n"))
        f.write(f"# {game_name} {mode.capitalize()} API Reference {{#top}}\n\n")
        f.write(
            f"Every Lua method of the {game_name} {mode}, with arguments, return values and pitfalls.\n\n" + INTRO[mode] + WARNING
        )
        for title, members in group_interfaces(names, mode):
            f.write(f'<p class="api-group">{title}</p>\n<div class="api-index">\n')
            for name in members:
                f.write(index_card(name, annotated.get(name), tables.get(name)))
            f.write("</div>\n\n")
        for name in names:
            if name in annotated:
                render_interface(f, annotated[name], known)
            else:
                render_names(f, name, tables[name])


def generate_component_page(data, game_name, output_file):
    """UIComponent: the methods by topic, with an index of names."""
    name = data["interface"]
    methods = {m["name"]: m for m in data["methods"]}
    grouped = [m for group in data["groups"] for m in group["methods"]]
    if sorted(grouped) != sorted(methods):
        sys.exit(f"[ERROR] {name}: groups and methods differ: {sorted(set(grouped) ^ set(methods))}")
    with open(output_file, "w", encoding="utf-8", newline="\n") as f:
        f.write(front_matter(
            f"{SEARCH_NAMES[game_name]} UI Modding - {name} Lua API",
            f"{full_name(game_name)} UI scripting for modders: every {name} method, such as Find, SetState and "
            "SetStateText, with arguments, return values and pitfalls.",
            "pageClass: engine-api\noutline: [2, 3]\n"))
        f.write(f"# {game_name} {name} Reference {{#{anchor(name)}}}\n\n{prose(data['summary'])}\n\n")
        f.write(WARNING)
        f.write("To find the name of a component, see [Debugging The UI](../guide/debugging-the-ui).\n\n")
        render_example(f, data)
        for group in data["groups"]:
            f.write(f'<p class="api-group">{group["title"]}</p>\n<div class="api-methods names">\n')
            for member in group["methods"]:
                label = re.sub(r"(?<=[a-z])(?=[A-Z])", "<wbr>", member)
                f.write(f'<a href="#{method_id(name, methods[member])}">{label}</a>\n')
            f.write("</div>\n\n")
        for group in data["groups"]:
            title = group["title"]
            f.write(f"## {title} {{#{re.sub('[^a-z]+', '-', title.lower())}}}\n\n")
            f.write(f'<p class="api-meta">{len(group["methods"])} methods · <a href="#{anchor(name)}">back to index</a></p>\n\n')
            for member in group["methods"]:
                render_method(f, name, methods[member], {name})


def generate_hub(game_name, output_file):
    """The overview of a game's references. It was once the whole reference, so links to its sections are sent on."""
    slug = SLUGS[game_name]
    with open(output_file, "w", encoding="utf-8", newline="\n") as f:
        f.write(front_matter(
            f"{SEARCH_NAMES[game_name]} Lua API - Modding & Scripting Reference",
            f"Lua API reference for {full_name(game_name)} mods: every campaign and battle method and every event, "
            "with arguments, return values and pitfalls."))
        f.write(f"""<script setup>
import {{ onMounted }} from 'vue'
import {{ useRouter }} from 'vitepress'

const router = useRouter()
onMounted(() => {{
  const id = window.location.hash.slice(1)
  if (id && !document.getElementById(id)) {{
    const page = id === 'uicomponent' ? id : /^(empire-)?battle-/.test(id) ? 'battle-api' : 'campaign-api'
    router.go(`/reference/{slug}-${{page}}#${{id}}`)
  }}
}})
</script>

# {game_name} API Reference

Everything a Lua script can use in {full_name(game_name)}, with arguments, return values and pitfalls.

<div class="api-parts">
<a href="./{slug}-campaign-api"><strong>Campaign API</strong><span>Factions, characters, armies, regions and diplomacy: read their state and change the campaign.</span></a>
<a href="./{slug}-battle-api"><strong>Battle API</strong><span>Units and their orders, armies, buildings, camera, weather and timers on the battlefield.</span></a>
<a href="./{slug}-uicomponent"><strong>UIComponent</strong><span>Buttons, panels and texts: find them, change them, move them and click them.</span></a>
<a href="./{slug}-events"><strong>Events</strong><span>What the game reports to your script, such as the start of a turn, and the values it passes.</span></a>
</div>

## How to use it

Write your code in a `.lua` file and run it with a click in [Scriptum](../guide/scriptum-manual), without restarting the game.
New to scripting? Read the [Scripting Manual](../guide/scripting-manual) first.
""")


PAGE_EXAMPLES = {
    "campaign": ["GAME", "FACTION_SCRIPT_INTERFACE", "CHARACTER_SCRIPT_INTERFACE", "REGION_SCRIPT_INTERFACE"],
    "battle": ["empire_battle", "battle.unit", "battle.camera"],
}

INTRO = {
    "campaign": "",
    "battle": (
        "To run code in a battle, see [Custom battle scripts](../guide/custom-battle-scripts).\n\n"
        "Lists count from 1 (campaign lists count from 0), a wrong or extra argument usually raises a Lua error, "
        "and orders take effect a moment later. If no return value is listed, ignore what the method returns.\n\n"
    ),
}

GROUPS = [
    ("Start here", ["GAME", "MODEL_SCRIPT_INTERFACE", "WORLD_SCRIPT_INTERFACE"]),
    ("Factions and characters", ["FACTION_SCRIPT_INTERFACE", "CHARACTER_SCRIPT_INTERFACE",
                                 "FAMILY_MEMBER_SCRIPT_INTERFACE", "CAMPAIGN_AI_SCRIPT_INTERFACE",
                                 "CAMPAIGN_MISSION_SCRIPT_INTERFACE"]),
    ("Armies", ["MILITARY_FORCE_SCRIPT_INTERFACE", "UNIT_SCRIPT_INTERFACE",
                "MILITARY_FORCE_BUILDING_SCRIPT_INTERFACE", "PENDING_BATTLE_SCRIPT_INTERFACE"]),
    ("Regions and settlements", ["REGION_MANAGER_SCRIPT_INTERFACE", "REGION_SCRIPT_INTERFACE",
                                 "SETTLEMENT_SCRIPT_INTERFACE", "GARRISON_RESIDENCE_SCRIPT_INTERFACE",
                                 "SLOT_SCRIPT_INTERFACE", "BUILDING_SCRIPT_INTERFACE"]),
]

BATTLE_GROUPS = [
    ("Start here", ["empire_battle", "battle.alliances", "battle.alliance", "battle.armies", "battle.army"]),
    ("Units and orders", ["battle.units", "battle.unit", "battle.unit_controller", "battle.ai_unit_controller",
                                  "battle.ships", "battle.ship"]),
    ("Battlefield", ["battle.buildings", "battle.building", "battle.assault_equipment", "battle.vehicle",
                             "battle.weather"]),
    ("Presentation and events", ["battle.camera", "battle.subtitles", "battle_sound_effect",
                                         "battle.debug_drawing", "battle.commandevent"]),
    ("Positions", ["battle_vector", "battle_location"]),
]


def group_interfaces(names, mode):
    groups = BATTLE_GROUPS if mode == "battle" else GROUPS
    placed = {n for _, members in groups for n in members}
    groups = [(title, [n for n in members if n in names]) for title, members in groups]
    groups.append(("Lists", [n for n in names if n not in placed and n.endswith("_LIST_SCRIPT_INTERFACE")]))
    groups.append(("Other", [n for n in names if n not in placed and not n.endswith("_LIST_SCRIPT_INTERFACE")]))
    return [(title, members) for title, members in groups if members]


def short_name(name):
    return name[:-len("_SCRIPT_INTERFACE")] if name.endswith("_SCRIPT_INTERFACE") else name


def html(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("{{", "&#123;&#123;")


def index_card(name, data, functions):
    if data:
        count = len(data["methods"])
        summary = data["summary"].split(". ")[0].rstrip(".") + "."
    else:
        count, summary = len(functions), "Method names only, from the engine dump."
    return (
        f'<a href="#{anchor(name)}"><span class="name">{short_name(name)}</span>'
        f'<span class="count">{count}</span><span class="text">{html(summary)}</span></a>\n'
    )


def generate_markdown(tables, game_name, output_file):
    with open(output_file, "w", encoding="utf-8", newline="\n") as f:
        f.write(front_matter(f"{game_name} Campaign Lua API",
                             f"List of the Lua methods available to campaign scripts in Total War: {game_name}, by interface."))
        f.write(f"# {game_name} API Reference\n\n")
        f.write(f"This is an automated API reference generated from the engine dump logs for {game_name}.\n\n")
        f.write("## Table of Contents\n")
        for name in sorted(tables):
            f.write(f"- [{name}](#{anchor(name)})\n")
        f.write("\n---\n\n")
        for name in sorted(tables):
            f.write(f"## {name}\n\n| Function Name |\n| :--- |\n")
            for func in tables[name]:
                f.write(f"| `{func}` |\n")
            f.write("\n")


def lua_comment(text):
    return "\n".join(f"---{line}" for line in text.splitlines())


def generate_stubs(annotated, output_file):
    with open(output_file, "w", encoding="utf-8", newline="\n") as f:
        f.write("---@meta\n")
        f.write("-- Generated by scripts/generate_api_reference.py from api/*/*.json. Do not edit.\n")
        for name in sorted(annotated):
            data = annotated[name]
            constructor = data.get("constructor")
            local = name.replace(".", "_") + ("_methods" if constructor else "")
            f.write(f"\n{lua_comment(data['summary'])}\n---@class {name}\nlocal {local} = {{}}\n")
            if constructor:
                for p in constructor["params"]:
                    f.write(f"\n---@param {p['name']} {p['type']} {p['doc']}\n")
                f.write(f"---@return {name}\nfunction {name}({signature(constructor['params'])}) end\n")
            for method in data["methods"]:
                f.write(f"\n{lua_comment(method['summary'])}\n")
                for pitfall in method["pitfalls"]:
                    f.write(f"---\n{lua_comment(('Can crash: ' if crashes(pitfall) else 'Note: ') + pitfall)}\n")
                for p in method["params"]:
                    f.write(f"---@param {p['name']} {p['type']} {p['doc']}".rstrip() + "\n")
                for r in method["returns"]:
                    f.write(f"---@return {r['type']} {r['doc']}".rstrip() + "\n")
                if optional_first(method["params"]):
                    required = ", ".join(f"{p['name']}: {p['type']}" for p in method["params"] if not optional(p))
                    returns = ", ".join(r["type"] for r in method["returns"])
                    f.write(f"---@overload fun(self: {name}, {required})" + (f": {returns}" if returns else "") + "\n")
                params = ", ".join(param_name(p) for p in method["params"])
                f.write(f"function {local}:{method['name']}({params}) end\n")


if __name__ == "__main__":
    if len(sys.argv) not in (4, 6):
        print(__doc__)
        sys.exit(1)
    input_log, game_name, output_md = sys.argv[1:4]
    if not os.path.exists(input_log):
        print(f"Error: {input_log} not found.")
        sys.exit(1)
    tables = parse_dump(input_log)
    if len(sys.argv) == 6:
        annotated = load_annotated(sys.argv[4])
        component = annotated["UIComponent"]
        tables.pop("UIComponent", None)
        generate_hub(game_name, output_md)
        for mode in ("campaign", "battle"):
            generate_page(tables if mode == "campaign" else {}, {n: d for n, d in annotated.items() if d["mode"] == mode},
                          game_name, mode, output_md.replace("-api.md", f"-{mode}-api.md"))
        generate_component_page(component, game_name, output_md.replace("-api.md", "-uicomponent.md"))
        generate_stubs(annotated, sys.argv[5])
        print(f"Successfully generated {output_md} and {sys.argv[5]}")
    else:
        generate_markdown(tables, game_name, output_md)
        print(f"Successfully generated {output_md}")
