"""Extract work packets for the engine Lua API reference from a twdll Knowledge Base.

Reads the engine's Lua registration tables in the Attila Linux binary (which carries DWARF names) and writes one
JSON packet per script interface: every registered Lua method with its C++ name, address and decompiled
pseudocode, plus the pseudocode of the scripting helpers those methods call. A model annotates a packet into
api/<game>/<mode>/<INTERFACE>.json (see docs/plans/engine-api.md).

Usage: python scripts/extract_engine_api.py <attila_linux_64.sqlite> <out_dir> [campaign|battle]
"""
import json
import os
import re
import sqlite3
import sys
from collections import Counter, defaultdict

MODES = {
    "campaign": ("EMPIRECAMPAIGN::CAMPAIGN_SCRIPTING::", "EMPIRECAMPAIGN::SCRIPTING_INTERFACE::"),
    "battle": ("EMPIREBATTLE::BATTLE_SCRIPT::",),
}

# Methods that only forward to the engine side of the interface: its functions are packed as helpers too.
HELPER_PREFIXES = {"campaign": (), "battle": ("EMPIREBATTLE::BATTLE_EDITOR_SCRIPT_INTERFACE::",)}

# A registration entry is {const char* name, member function pointer}; the name pointer sits in the slot
# right before the function pointer.
NAME_SLOT_OFFSET = 8
# {name pointer, member function pointer (function, this adjustment)} on x86-64.
ENTRY_SIZE = 24


def split_template_args(text):
    """Split 'A<B, C>, D' at top-level commas."""
    args, depth, start = [], 0, 0
    for i, ch in enumerate(text):
        if ch == "<":
            depth += 1
        elif ch == ">":
            depth -= 1
        elif ch == "," and depth == 0:
            args.append(text[start:i].strip())
            start = i + 1
    args.append(text[start:].strip())
    return args


def interface_of(qualified_name, prefixes):
    """Lua-facing interface name of a registered C++ method."""
    if qualified_name.startswith("EMPIRECAMPAIGN::SCRIPTING_INTERFACE::"):
        return "GAME"
    rest = next(qualified_name[len(p):] for p in prefixes if qualified_name.startswith(p))
    owner = rest.rsplit("::", 1)[0]
    match = re.match(r"(?:BASE|LIST)_SCRIPT_INTERFACE<(.*)>$", owner)
    if match:
        owner = split_template_args(match.group(1))[0]
    return owner.rsplit("::", 1)[-1]


def string_at(db, address):
    """The C string at address; the linker merges string tails, so it may start inside a longer string."""
    row = db.execute(
        "SELECT address, value FROM strings WHERE address <= ? AND address + byte_length > ? "
        "ORDER BY address DESC LIMIT 1",
        (address, address),
    ).fetchone()
    return row[1][address - row[0]:] if row else None


def virtual_entry(db, slot, interface):
    """(address, qualified name) of a virtual method registered at slot, or None."""
    row = db.execute("SELECT to_address FROM xrefs WHERE from_address = ?", (slot,)).fetchone()
    if not row or row[0] % 2 != 1 or row[0] > 0x1000:
        return None
    vtable_slot = (row[0] - 1) // 8
    row = db.execute(
        """
        SELECT f.address, f.qualified_name
        FROM dwarf_types t
        JOIN dwarf_vtable_entries e ON e.class_type_id = t.type_id AND e.slot_index = ?
        JOIN dwarf_functions f ON f.address = e.target_address AND f.is_declaration = 0
        WHERE t.qualified_name LIKE ? AND t.is_declaration = 0
        LIMIT 1
        """,
        (vtable_slot, f"%::{interface}"),
    ).fetchone()
    return tuple(row) if row else None


def lua_class_name(db, interface):
    """The name the class is registered under in Lua (its className member), or None."""
    row = db.execute(
        "SELECT s.value FROM symbols y JOIN strings s ON s.address = y.address "
        "WHERE y.name = 'className' AND y.namespace LIKE ?",
        (f"%::{interface}",),
    ).fetchone()
    return row[0] if row else None


def virtual_only_tables(db, prefixes, found):
    """Entries of registration tables that hold only virtual methods, which the function join cannot see."""
    for address, namespace in db.execute(
        "SELECT address, namespace FROM symbols WHERE name = 'methods'"
    ).fetchall():
        if not any((namespace or "").startswith(p) for p in prefixes):
            continue
        interface = interface_of(f"{namespace}::methods", prefixes)
        if interface in found:
            continue
        slot = address + NAME_SLOT_OFFSET
        while (virtual := virtual_entry(db, slot, interface)) is not None:
            yield interface, slot, virtual
            slot += ENTRY_SIZE


def pseudocode(db, address):
    row = db.execute(
        "SELECT c_code FROM pseudocode WHERE function_address = ? AND status = 'ok'", (address,)
    ).fetchone()
    return row[0] if row else None


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    kb, out_dir = sys.argv[1], sys.argv[2]
    mode = sys.argv[3] if len(sys.argv) > 3 else "campaign"
    prefixes = MODES[mode]
    db = sqlite3.connect(f"file:{kb}?mode=ro", uri=True)

    like = " OR ".join("f.qualified_name LIKE ?" for _ in prefixes)
    rows = db.execute(
        f"""
        SELECT f.address, f.qualified_name, x.from_address
        FROM dwarf_functions f JOIN xrefs x ON x.to_address = f.address AND x.ref_type = 'data_offset'
        WHERE f.is_declaration = 0 AND ({like})
        """,
        [p + "%" for p in prefixes],
    ).fetchall()

    # The linker folds identical functions, so one address can carry the DWARF names of several interfaces
    # (every is_null_interface, is_army/is_navy). The interface comes from the table the entry sits in: a run
    # of entries ENTRY_SIZE apart, named after the interface most of its functions belong to.
    rodata = db.execute("SELECT start_address, end_address FROM sections WHERE name = '.rodata'").fetchone()
    entries = defaultdict(list)
    for address, qualified_name, slot in rows:
        # A registration entry's name points into .rodata. Vtable slots also hold function pointers; their
        # neighbour is another function or, before slot 0, the class typeinfo (_ZTI, also in .rodata).
        name_ref = db.execute(
            "SELECT to_address FROM xrefs WHERE from_address = ?", (slot - NAME_SLOT_OFFSET,)
        ).fetchone()
        if not name_ref or not rodata[0] <= name_ref[0] <= rodata[1]:
            continue
        if db.execute(
            "SELECT 1 FROM symbols WHERE address = ? AND name LIKE '\\_ZTI%' ESCAPE '\\'", (name_ref[0],)
        ).fetchone():
            continue
        entries[slot].append((address, qualified_name))
    tables, previous = [], None
    for slot in sorted(entries):
        if previous is None or slot - previous != ENTRY_SIZE:
            tables.append([])
        tables[-1].append(slot)
        previous = slot

    interfaces = defaultdict(dict)
    for table in tables:
        votes = Counter(
            interface_of(name, prefixes)
            for slot in table
            if len(entries[slot]) == 1
            for _, name in entries[slot]
        )
        if not votes:
            continue
        interface = votes.most_common(1)[0][0]
        # Virtual methods (is_null_interface) are registered as Itanium member pointers: vtable offset + 1.
        # They sit at the edges of the run, outside what the function join found.
        for step, edge in ((-ENTRY_SIZE, table[0]), (ENTRY_SIZE, table[-1])):
            slot = edge + step
            while (virtual := virtual_entry(db, slot, interface)) is not None:
                entries[slot] = [virtual]
                table.insert(0 if step < 0 else len(table), slot)
                slot += step
        for slot in table:
            address = entries[slot][0][0]
            names = sorted(name for _, name in entries[slot])
            own = [n for n in names if interface_of(n, prefixes) == interface]
            cxx_name = own[0] if own else names[0]
            name_ref = db.execute(
                "SELECT to_address FROM xrefs WHERE from_address = ?", (slot - NAME_SLOT_OFFSET,)
            ).fetchone()
            lua_name = string_at(db, name_ref[0]) if name_ref else None
            # Ghidra leaves some merged string tails undefined; the KB then has no text for the name.
            lua_name_source = "registration_table"
            if not lua_name:
                lua_name, lua_name_source = cxx_name.rsplit("::", 1)[-1], "dwarf_method_name"
            interfaces[interface][lua_name] = {
                "lua_name": lua_name,
                "lua_name_source": lua_name_source,
                "cxx_name": cxx_name,
                "folded_with": [n for n in names if n != cxx_name],
                "address": f"0x{address:x}",
                "pseudocode": pseudocode(db, address),
            }

    for interface, slot, (address, cxx_name) in list(virtual_only_tables(db, prefixes, set(interfaces))):
        name_ref = db.execute(
            "SELECT to_address FROM xrefs WHERE from_address = ?", (slot - NAME_SLOT_OFFSET,)
        ).fetchone()
        lua_name = string_at(db, name_ref[0])
        interfaces[interface][lua_name] = {
            "lua_name": lua_name,
            "lua_name_source": "registration_table",
            "cxx_name": cxx_name,
            "folded_with": [],
            "address": f"0x{address:x}",
            "pseudocode": pseudocode(db, address),
        }
    if mode == "battle":
        interfaces = {lua_class_name(db, name): methods for name, methods in interfaces.items()}

    helper_prefixes = [p + "%" for p in prefixes + HELPER_PREFIXES[mode]]
    helper_like = " OR ".join("f.qualified_name LIKE ?" for _ in helper_prefixes)
    os.makedirs(out_dir, exist_ok=True)
    for interface, methods in sorted(interfaces.items()):
        helpers = {}
        for method in methods.values():
            callees = db.execute(
                f"""
                SELECT DISTINCT f.address, f.qualified_name
                FROM xrefs x JOIN dwarf_functions f ON f.address = x.to_address AND f.is_declaration = 0
                WHERE x.from_function_address = ? AND ({helper_like})
                """,
                [int(method["address"], 16)] + helper_prefixes,
            ).fetchall()
            for callee_address, callee_name in callees:
                if callee_address != int(method["address"], 16):
                    helpers[callee_name] = pseudocode(db, callee_address)
        packet = {
            "interface": interface,
            "mode": mode,
            "binary": "attila_linux_64",
            "methods": [methods[k] for k in sorted(methods)],
            "helpers": dict(sorted(helpers.items())),
        }
        with open(os.path.join(out_dir, f"{interface}.json"), "w", encoding="utf-8", newline="\n") as f:
            json.dump(packet, f, indent=2)
        print(f"{interface}: {len(methods)} methods, {len(helpers)} helpers")


if __name__ == "__main__":
    main()
