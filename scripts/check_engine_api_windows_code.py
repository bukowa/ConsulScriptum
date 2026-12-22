"""Check argument and return types in the engine API JSON against the code of the Windows Attila DLL.

Follows every method, and the functions it calls, to the engine's Lua stack helpers: which type is read at which
position and which type is pushed. A documented type that the code contradicts is an error. What the code does not
show (objects, arguments read through a member pointer) is only counted. Exits non-zero on any error.

Usage: python scripts/check_engine_api_windows_code.py <windows_kb.sqlite> <empire.retail.dll> <api_dir>
"""
import glob
import json
import os
import re
import sqlite3
import sys
from collections import Counter, defaultdict

from check_engine_api_windows import Image, method_tables

# Lua helpers of the Attila DLL. A popped argument is the last one left on the stack, so pops run backwards.
POPS = {0x116240B0: "string", 0x11624190: "boolean", 0x11624050: "number", 0x11623FF0: "number", 0x11624200: "table"}
READS = {0x112C7380: "string", 0x112C72E0: "boolean", 0x112C7400: "number", 0x112C7340: "number",
         0x112C79A0: "number", 0x112C7A00: "number"}
PUSHES = {0x112C6D20: "string", 0x112C6B80: "boolean", 0x112C6D00: "number", 0x116243A0: "number",
          0x11624370: "number", 0x116243E0: "number", 0x11624340: "string", 0x11624430: "string",
          0x11624450: "boolean"}
# Helpers that report errors or create objects: their pushes are not the method's result.
IGNORED = {0x116263A0, 0x11626350, 0x112C7800, 0x11651800, 0x112C74E0, 0x101BB580, 0x112C8380, 0x112C84A0, 0x112C7BF0}
SCALARS = {"string", "boolean", "number", "table"}
DEPTH = 3
# Longer functions are engine code, not Lua glue.
MAX_CODE = 5000

# Checked by hand: the helpers above do not show these.
REVIEWED = {
    "GAME.load_named_value": "one function per type of the default value",
    "GAME.save_named_value": "one function per type of the value",
    "UIComponent.Find": "name or position",
    "UIComponent.Parent": "name or number of levels",
    "UIComponent.RestoreUIHeirarchy": "the pushes fill the returned table",
    "UIComponent.SaveUIHeirarchy": "the pushes fill the returned table",
    "UIComponent.ShaderTechniqueSet": "name or number, after optional flags",
    "UIComponent.ShaderVarsSet": "the values are read in a loop, after optional flags",
    "UIComponent.TextShaderTechniqueSet": "name or number, after an optional flag",
    "UIComponent.TextShaderVarsSet": "the values are read in a loop, after an optional flag",
}


class Code:
    def __init__(self, path):
        self.db = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
        self.cache = {}

    def text(self, address):
        if address not in self.cache:
            row = self.db.execute("select c_code from pseudocode where function_address=?", (address,)).fetchone()
            self.cache[address] = (row and row[0]) or ""
        return self.cache[address]

    def written_to(self, slot):
        """The function that startup code stores in a registration table entry."""
        query = "select from_function_address from xrefs where to_address=? and ref_type='data_write'"
        for (writer,) in self.db.execute(query, (slot,)).fetchall():
            match = re.search(r"%08x\s*=\s*(?:\([^)]*\))?&?(?:FUN|LAB|thunk_FUN)_([0-9a-f]{8})" % slot, self.text(writer))
            if match:
                return int(match.group(1), 16)
        return 0

    def calls(self, address):
        body = self.text(address).split("{", 1)[-1]
        for match in re.finditer(r"FUN_([0-9a-f]{8})\s*\(", body):
            end, depth = match.end(), 1
            while end < len(body) and depth:
                depth += (body[end] == "(") - (body[end] == ")")
                end += 1
            yield int(match.group(1), 16), body[match.end():end - 1]

    def stack_use(self, address, depth=DEPTH, seen=()):
        for function, arguments in self.calls(address):
            if function in POPS:
                yield "pop", POPS[function], None
            elif function in READS:
                index = re.search(r"(?:^|,)\s*(\d+|0x[0-9a-f]+)\s*(?=,|$)", arguments)
                yield "read", READS[function], int(index.group(1), 0) if index else None
            elif function in PUSHES:
                yield "push", PUSHES[function], None
            elif depth and function not in IGNORED and function not in seen and len(self.text(function)) < MAX_CODE:
                yield from self.stack_use(function, depth - 1, seen + (address,))


def documented(types):
    return {"number" if t == "integer" else t for t in re.split(r"\s*\|\s*", types)}


def check_method(entry, use):
    """(errors, whether the code shows every argument)"""
    errors = []
    popped = [kind for how, kind, _ in use if how == "pop"][::-1]
    found = {position: {kind} for position, kind in enumerate(popped, 1)}
    if not popped:
        for how, kind, index in use:
            if how == "read" and index:
                found.setdefault(index, set()).add(kind)
    seen = 0
    for position, param in enumerate(entry["params"], 1):
        types = documented(param["type"])
        if param["name"] == "..." or not types <= SCALARS:
            continue
        if position in found:
            seen += 1
            if not found[position] & types:
                errors.append(f"{param['name']} is {param['type']}, the code reads {', '.join(sorted(found[position]))}")
    pushed = {kind for how, kind, _ in use if how == "push"}
    if entry["returns"]:
        types = documented(entry["returns"][0]["type"])
        if types <= SCALARS and pushed and not types & pushed:
            errors.append(f"returns {entry['returns'][0]['type']}, the code pushes {', '.join(sorted(pushed))}")
    return errors, seen == len(entry["params"])


def main():
    if len(sys.argv) != 4:
        print(__doc__)
        sys.exit(1)
    code = Code(sys.argv[1])
    tables = defaultdict(list)
    for table in method_tables(Image(sys.argv[2])):
        tables[frozenset(table)].append(table)
    counts = Counter()
    for path in sorted(glob.glob(os.path.join(sys.argv[3], "*", "*.json"))):
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        # Interfaces with the same method names (the plain lists) share their candidates; one has to fit.
        candidates = tables[frozenset(m["name"] for m in data["methods"])]
        for entry in data["methods"]:
            name = f"{data['interface']}.{entry['name']}"
            if name in REVIEWED:
                counts["reviewed by hand"] += 1
                continue
            results = []
            for table in candidates:
                function, slot = table[entry["name"]]
                function = function or code.written_to(slot)
                if code.text(function):
                    results.append(check_method(entry, list(code.stack_use(function))))
            if not results:
                counts["errors"] += 1
                print(f"[ERROR] {name}: no code found")
                continue
            errors, complete = min(results, key=lambda r: (len(r[0]), not r[1]))
            counts["errors" if errors else "agree" if complete else "agree, not every argument visible"] += 1
            for error in errors:
                print(f"[ERROR] {name}: {error}")
    print(", ".join(f"{kind}: {n}" for kind, n in sorted(counts.items())))
    sys.exit(1 if counts["errors"] else 0)


if __name__ == "__main__":
    main()
