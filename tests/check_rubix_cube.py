#!/usr/bin/env python3
"""Check authored cubie identity, sticker incidence and face-local slot frames.

This checks model geometry independently of normalization. The Proteus palette
integration test verifies that the actual side references produce those colors.
"""
import argparse
import collections
import math
import re
from pathlib import Path

NORMALS = {
    "red": (0, 0, 1), "orange": (0, 0, -1),
    "white": (0, 1, 0), "yellow": (0, -1, 0),
    "blue": (-1, 0, 0), "green": (1, 0, 0),
}


def coordinates(line, field):
    return tuple(float(re.search(axis + field + r":([-.0-9]+)", line)[1])
                 for axis in "xyz")


def transform(vector, angles):
    # Same X/Y/Z convention as the renderer; its Y sign is significant.
    x, y, z = vector
    a, b, c = angles
    y, z = y * math.cos(a) - z * math.sin(a), y * math.sin(a) + z * math.cos(a)
    x, z = x * math.cos(b) - z * math.sin(b), x * math.sin(b) + z * math.cos(b)
    x, y = x * math.cos(c) - y * math.sin(c), x * math.sin(c) + y * math.cos(c)
    return x, y, z


def close(left, right):
    return all(abs(a - b) < 1e-10 for a, b in zip(left, right))


def description(line):
    kind = re.search(r"(center-cube|edge-cube|corner-cube):", line)[1]
    colors = tuple(re.findall(r"(?:front|top|side)-color=(\w+)", line))
    return kind, colors


def check(text):
    pieces = {}
    slots = collections.Counter()
    stickers = collections.Counter()
    counts = collections.Counter()
    face = None
    for line in text.splitlines():
        if re.match(r"\s+(?:center|edge|corner)-cube:", line):
            key = description(line)
            assert key not in pieces, (key, "duplicate cubie description")
            position, angles = coordinates(line, "Loc"), coordinates(line, "Rot")
            pieces[key] = position, angles
            counts[key[0]] += 1
            for color, axis in zip(key[1], [(0, 0, 1), (0, 1, 0), (1, 0, 0)]):
                assert close(transform(axis, angles), NORMALS[color]), (key, color, "wrong outward sticker")
                stickers[color] += 1
        elif "face:{face-color=" in line:
            face = re.search(r"face-color=(\w+)", line)[1]
            face_position, face_angles = coordinates(line, "Loc"), coordinates(line, "Rot")
        elif "=face-slot:" in line:
            key = description(line)
            assert key in pieces, (key, "unknown slot occupant")
            assert face in key[1], (face, key, "occupant is not on this face")
            position = coordinates(line, "Loc")
            world = tuple(a + b for a, b in zip(face_position, transform(position, face_angles)))
            assert close(world, pieces[key][0]), (face, key, world, pieces[key][0])
            slots[key] += 1
    assert counts == {"center-cube": 6, "edge-cube": 12, "corner-cube": 8}, counts
    assert len(pieces) == 26 and sum(slots.values()) == 54
    assert all(slots[key] == len(key[1]) for key in pieces)
    assert all(stickers[color] == 9 for color in NORMALS)
    print("26 physical cubies; 54 correctly transformed face slots; "
          "9 outward stickers per color; each cubie referenced by exactly its adjacent faces.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", type=Path,
                        default=Path(__file__).resolve().parents[1] / "public/Things/rubixCube.pr")
    check(parser.parse_args().model.read_text())
