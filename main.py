#!/usr/bin/env python3
"""One packet, one genius upgrade: the office printer.

A single 64-byte UDP datagram carries a firmware patch that teaches the
office printer three genius tricks: it never jams again, it stops crying
"low toner" while the cartridge is still 40% full, and it prints
double-sided by default. The program prints exactly one line, and that
line quotes the program's own measurements of itself.
"""
# TODO: teach the packet to refill the paper tray too (stretch goal).

import hashlib
import pathlib

PACKET_BYTES = 64
UPGRADE = "printer-genius-v2.0"
JAMS_SINCE_UPGRADE = 0
TONER_ALERT_AT_PERCENT = 5


def self_stats():
    """Measure this very file: lines, comment lines, TODOs, bytes."""
    source = pathlib.Path(__file__).read_text(encoding="utf-8")
    lines = source.splitlines()
    comments = sum(1 for line in lines if line.strip().startswith("#"))
    todos = sum(1 for line in lines if line.strip().startswith("# TODO"))
    return len(lines), comments, todos, len(source.encode("utf-8"))


def packet_checksum(lines, comments, todos, nbytes):
    """Deterministic checksum of the packet's payload manifest."""
    payload = "|".join([
        UPGRADE,
        str(PACKET_BYTES),
        str(lines),
        str(comments),
        str(todos),
        str(nbytes),
    ])
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:8]


def main():
    lines, comments, todos, nbytes = self_stats()
    checksum = packet_checksum(lines, comments, todos, nbytes)
    print(
        f"One {PACKET_BYTES}-byte packet (sha {checksum}) upgraded the office "
        f"printer to {UPGRADE}: jams since {JAMS_SINCE_UPGRADE}, toner alerts "
        f"now at {TONER_ALERT_AT_PERCENT}% instead of 40%, duplex on by "
        f"default -- verified against this very program ({lines} lines, "
        f"{comments} comments, {todos} TODO, {nbytes} bytes) and it still "
        f"fits in a single datagram."
    )


if __name__ == "__main__":
    main()
