#!/usr/bin/env python3
"""Patch a copy of qemu-system-i386 so the PS/2 mouse never enters wheel mode.

Windows NT reads 3-byte packets. Stock QEMU treats sample rates 200, 100, 80
as an IntelliMouse and then sends a 4th byte, so the pointer jumps. This
changes those two stores of mouse_type (3 and 4) to 0.

The base binary is the system qemu-system-i386. QEMU is GPL-2.0-or-later.
"""
import sys
from pathlib import Path

# cmp $0x50, %r13d ; ... ; movb $imm, 0x454(%rbx)  (mouse_type)
STORES = [
    bytes.fromhex("4183fd50750ac6835404000004"),  # IMEX, imm 4
    bytes.fromhex("4183fd500f857effffffc6835404000003"),  # IMPS/2, imm 3
]


def main():
    path = Path(sys.argv[1])
    data = bytearray(path.read_bytes())
    for needle in STORES:
        idx = data.find(needle)
        if idx < 0 or data.find(needle, idx + 1) >= 0:
            raise SystemExit(f"expected exactly one match for {needle.hex()}")
        data[idx + len(needle) - 1] = 0
    path.write_bytes(data)
    print(f"patched {path}")


if __name__ == "__main__":
    main()
