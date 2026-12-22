"""Check annotated engine API JSON against the extracted work packets.

Every method of every packet must be annotated, with the packet's C++ name and address; every evidence quote
must occur verbatim (whitespace ignored) in the method's pseudocode or in a helper of its packet; a fact from
elsewhere in the binary is evidence as {"sql": ..., "expect": ...}, a query the checker runs on the KB; the
number of parameters must match the Lua stack reads in the code. Exits non-zero on any failure.

Usage: python scripts/check_engine_api.py <kb.sqlite> <packet_dir> <api_dir> [INTERFACE ...]
"""
import json
import os
import re
import sqlite3
import sys


def squash(text):
    return re.sub(r"\s+", "", text or "")


def stack_reads(code):
    """Number of Lua arguments the code reads: highest index read by lua_*/luaL_* or the count of >> pops."""
    # luaL_argerror and luaL_typerror name an argument in an error message, they do not read it.
    indexes = [int(n) for n in re.findall(r"\blua(?!L_argerror|L_typerror)L?_\w+\(\s*\w+\s*,\s*(\d+)", code)]
    pops = len(re.findall(r"operator>>", code))
    # lunar_extract_multiple_params<A, B, ...> reads one Lua argument per template argument.
    extracted = [len(args.split(",")) for args in re.findall(r"lunar_extract_multiple_params\s*<([^<>]*)>", code)]
    # GET_PARAM_DETAIL<tuple<...>, N> reads N; the cqi helpers read one command queue index.
    extracted += [int(n) for n in re.findall(r"GET_PARAM_DETAIL\s*<.*?,\s*(\d+)\s*>", code)]
    extracted += [1 for _ in re.findall(r"(?:get|return)_object(?:_interface)?_from_cqi_param", code)]
    return max(max(indexes, default=0), pops, max(extracted, default=0))


def argument_count(packet, code):
    """stack_reads of a method, following the Lua state into the packed helpers it hands its arguments to."""
    # An argument passed on by index: verify_object_arg(l,1,true), lookup_unit(army,l,1).
    passed = [int(n) for name, n in re.findall(r"(\w+)\s*\([^;()]*\bls?\s*,\s*(\d+)\b", code)
              if name not in ("luaL_argerror", "luaL_typerror")]
    count = max(passed, default=0)
    for name, helper in packet["helpers"].items():
        short = name.split("::")[-1]
        # GET_PARAM_DETAIL::get is counted by stack_reads. BATTLE_SCRIPT_VECTOR::set is part of creating a vector,
        # it reads arguments only when there are three.
        if short not in ("get", "set") and re.search(rf"\b{re.escape(short)}\s*\((?:[^;()]|\([^()]*\))*\bls?\s*[,)](?!\s*-?\d)", code):
            count = max(count, argument_count({"helpers": {k: v for k, v in packet["helpers"].items() if k != name}}, helper))
    return max(count, stack_reads(code))


def sql_result(db, query):
    return "\n".join("|".join(str(v) for v in row) for row in db.execute(query).fetchall())


def check_interface(db, packet, annotated):
    errors = []
    methods = {m["lua_name"]: m for m in packet["methods"]}
    entries = {m["name"]: m for m in annotated["methods"]}
    for name in sorted(set(methods) - set(entries)):
        errors.append(f"{name}: not annotated")
    for name in sorted(set(entries) - set(methods)):
        errors.append(f"{name}: not in the engine's registration table")
    helpers = "".join(squash(code) for code in packet["helpers"].values())
    for name in sorted(set(methods) & set(entries)):
        method, entry = methods[name], entries[name]
        code = squash(method["pseudocode"])
        if entry["source"]["cxx_name"] != method["cxx_name"] or entry["source"]["address"] != method["address"]:
            errors.append(f"{name}: source differs from the packet ({method['cxx_name']} {method['address']})")
        if not entry["evidence"]:
            errors.append(f"{name}: no evidence")
        for quote in entry["evidence"]:
            if isinstance(quote, dict):
                got = sql_result(db, quote["sql"])
                if got != quote["expect"]:
                    errors.append(f"{name}: sql evidence gives {got!r}, expected {quote['expect']!r}")
                continue
            if squash(quote) not in code and squash(quote) not in helpers:
                errors.append(f"{name}: evidence not in the code: {quote!r}")
        reads = argument_count(packet, method["pseudocode"] or "")
        variadic = any(p["name"] == "..." for p in entry["params"])
        if len(entry["params"]) != reads and not variadic and not entry.get("params_note"):
            errors.append(f"{name}: {len(entry['params'])} params, the code reads {reads} (add params_note if right)")
        for key in ("summary", "params", "returns", "pitfalls"):
            if key not in entry:
                errors.append(f"{name}: missing {key}")
    return errors


def main():
    if len(sys.argv) < 4:
        print(__doc__)
        sys.exit(1)
    kb, packet_dir, api_dir, only = sys.argv[1], sys.argv[2], sys.argv[3], set(sys.argv[4:])
    db = sqlite3.connect(f"file:{kb}?mode=ro", uri=True)
    failed = 0
    for file in sorted(f for f in os.listdir(packet_dir) if f.endswith(".json")):
        interface = file[:-len(".json")]
        if only and interface not in only:
            continue
        with open(os.path.join(packet_dir, file), encoding="utf-8") as f:
            packet = json.load(f)
        path = os.path.join(api_dir, file)
        if not os.path.exists(path):
            print(f"[MISSING] {interface}")
            failed += 1
            continue
        with open(path, encoding="utf-8") as f:
            errors = check_interface(db, packet, json.load(f))
        print(f"[{'ERROR' if errors else 'OK'}] {interface}")
        for error in errors:
            print(f"  {error}")
        failed += bool(errors)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
