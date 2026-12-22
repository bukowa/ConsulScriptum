"""Check that the engine API JSON lists the same interfaces and methods as the Windows game DLL.

Reads the Lua registration tables straight from the DLL's data sections. Every annotated interface must have a
table with exactly its method names, and every script interface name in the DLL must be annotated, so a method
or an interface that exists only in the Windows build is reported. Exits non-zero on any difference.

Usage: python scripts/check_engine_api_windows.py <empire.retail.dll> <api_dir>
"""
import glob
import json
import os
import re
import struct
import sys
from collections import Counter

# {name, function}, or {name, padding, function, this adjustment, ...} where the member pointer is 16 bytes.
ENTRY_SIZES = (8, 24)
# Registered without methods: only the constructor.
WITHOUT_METHODS = {"battle_colour"}


class Image:
    def __init__(self, path):
        with open(path, "rb") as f:
            self.data = f.read()
        pe = struct.unpack_from("<I", self.data, 0x3C)[0]
        count = struct.unpack_from("<H", self.data, pe + 6)[0]
        optional_size = struct.unpack_from("<H", self.data, pe + 20)[0]
        base = struct.unpack_from("<I", self.data, pe + 52)[0]
        self.sections = []
        for i in range(count):
            header = pe + 24 + optional_size + i * 40
            name = self.data[header:header + 8].rstrip(b"\0").decode()
            _, rva, size, offset = struct.unpack_from("<IIII", self.data, header + 8)
            self.sections.append((name, base + rva, size, offset))

    def identifier(self, address):
        for _, start, size, offset in self.sections:
            if start <= address < start + size:
                match = re.compile(rb"([A-Za-z_][A-Za-z0-9_]*)\0").match(self.data, offset + address - start)
                return match.group(1).decode() if match else None
        return None


def method_tables(image):
    """Every registration table as {method name: (function address or 0, address of the entry's function)}: runs of
    valid entries, for both entry layouts."""
    code = next((start, start + size) for name, start, size, _ in image.sections if name == ".text")
    for name, start, size, offset in image.sections:
        if name not in (".data", ".rdata"):
            continue
        words = [w for (w,) in struct.iter_unpack("<I", image.data[offset:offset + size // 4 * 4])]

        def method(i, step):
            if i < 0 or i + step > len(words):
                return None
            # Startup code fills in some functions of the 24-byte layout: zero in the file.
            function = words[i + 1] if step == 2 else words[i + 2]
            if not code[0] <= function < code[1] and not (step == 6 and function == 0):
                return None
            if step == 6 and (words[i + 1] or words[i + 3] > 0xFF or any(words[i + 4:i + 6])):
                return None
            found = image.identifier(words[i])
            return found and (found, function, start + 4 * (i + (1 if step == 2 else 2)))

        for step in (size // 4 for size in ENTRY_SIZES):
            for i in range(len(words)):
                if method(i, step) is None or method(i - step, step) is not None:
                    continue
                run = {}
                while (found := method(i, step)) is not None:
                    run[found[0]] = found[1:]
                    i += step
                yield run


def class_names(image):
    """Script class names in the DLL."""
    found = re.findall(rb"(?<=\0)([A-Z_]+_SCRIPT_INTERFACE|battle\.[a-z_]+|battle_vector|battle_location|battle_sound_effect|battle_colour)(?=\0)", image.data)
    return {name.decode() for name in found}


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)
    api = {}
    for path in glob.glob(os.path.join(sys.argv[2], "*", "*.json")):
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        api[data["interface"]] = frozenset(m["name"] for m in data["methods"])
    image = Image(sys.argv[1])
    tables = Counter(frozenset(run) for run in method_tables(image))
    failed = 0
    # Interfaces with the same methods (the plain lists) need one table each.
    for methods, needed in Counter(api.values()).items():
        # An empty registration table cannot be told from other data.
        if not methods or tables[methods] >= needed:
            continue
        failed += 1
        closest = max(tables, key=lambda t: len(t & methods) - len(t - methods))
        print(f"[ERROR] {', '.join(sorted(n for n in api if api[n] == methods))}: {tables[methods]} of {needed} tables")
        print(f"  only in the DLL: {sorted(closest - methods)}")
        print(f"  only in the API: {sorted(methods - closest)}")
    for name in sorted(class_names(image) - set(api) - WITHOUT_METHODS):
        failed += 1
        print(f"[ERROR] {name}: in the DLL, not annotated")
    if not failed:
        print(f"[OK] {len(api)} interfaces, {sum(map(len, api.values()))} methods")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
