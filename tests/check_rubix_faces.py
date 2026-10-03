#!/usr/bin/env python3
"""Check the authored model's geometry; optionally run Proteus's parser.

This does not implement Proteus verbs or certify normalization. It reads the
model itself, and checks shared-slot incidence, orientation handedness, solved
stickers, and the twelve quarter-turn permutations that the verbs must express.
"""
import argparse
from collections import Counter
from itertools import product
from pathlib import Path
import re
import subprocess
import tempfile

AXES = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))
COLORS = ('green', 'blue', 'cube-white', 'yellow', 'red', 'orange')
NORMALS = dict(zip(COLORS, AXES))
IDENTITY = (1, 2, 3, 4, 5, 6)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def rotate(v, normal, clockwise=True):
    """Exact quarter turn, clockwise viewed from outside the face."""
    tangent = cross(normal, v)
    sign = -1 if clockwise else 1
    return tuple(normal[i]*dot(normal, v) + sign*tangent[i] for i in range(3))


def numbers(text):
    return tuple(map(int, text.split()))


def check_model(path):
    text = path.read_text()
    code = '\n'.join(line.split('//', 1)[0] for line in text.splitlines())
    stack = []
    for c in code:
        if c in '{[':
            stack.append(c)
        elif c in '}]':
            assert stack and stack.pop() == ('{' if c == '}' else '['), 'Unbalanced model'
    assert not stack, 'Unclosed model'

    rotation_body = code.split('#cube-axis-orientation = *_+[', 1)[1].split(']', 1)[0]
    orientations = {numbers(row) for row in re.findall(r'\{([\d\s]+)\}', rotation_body)}
    assert len(orientations) == 24
    for frame in orientations:
        assert sorted(frame) == list(range(1, 7))
        vectors = [AXES[n - 1] for n in frame]
        assert all(vectors[k + 1] == tuple(-v for v in vectors[k]) for k in (0, 2, 4))
        assert dot(vectors[0], cross(vectors[2], vectors[4])) == 1, 'Reflection in rotation table'

    state = code.split('#rubix-state = {', 1)[1].split('#rubix-cube = {', 1)[0]
    coords = [tuple(map(int, xyz)) for xyz in re.findall(r'location:\{xLoc:(-?\d+), yLoc:(-?\d+), zLoc:(-?\d+)\}', state)]
    assert len(coords) == len(set(coords)) == 26
    assert set(coords) == set(product((-1, 0, 1), repeat=3)) - {(0, 0, 0)}
    kinds = [sum(v != 0 for v in xyz) for xyz in coords]
    assert Counter(kinds) == {1: 6, 2: 12, 3: 8}

    face_pattern = (r'color=([\w-]+),\s*cube-axis-orientation:\{([\d\s]+)\},'
                    r'\s*center-slot=%\.slots@\[(\d+)\],\s*edge-slots:\{([^}]+)\},'
                    r'\s*corner-slots:\{([^}]+)\}')
    faces = re.findall(face_pattern, state)
    assert len(faces) == 6
    used = Counter()
    for color, orientation, center, edges, corners in faces:
        normal = NORMALS[color]
        frame = numbers(orientation)
        assert frame in orientations
        # Decode each local positive direction's location in the cube frame.
        right, up, outward = (AXES[frame.index(n)] for n in (1, 3, 5))
        assert outward == normal
        assert coords[int(center)-1] == normal
        rings = []
        for entries in (edges, corners):
            rings.append([int(n) for n in re.findall(r'%\.slots@\[(\d+)\]', entries)])
        for ring, local in zip(rings, (((0, 1), (1, 0), (0, -1), (-1, 0)),
                                       ((1, 1), (1, -1), (-1, -1), (-1, 1)))):
            assert len(ring) == len(set(ring)) == 4
            for idx, (x, y) in zip(ring, local):
                expected = tuple(normal[j] + x*right[j] + y*up[j] for j in range(3))
                assert coords[idx-1] == expected, (color, idx, expected)
            # Each consecutive ring member is exactly an outside-view CW turn.
            for old, new in zip(ring, ring[1:] + ring[:1]):
                assert rotate(coords[old-1], normal) == coords[new-1]
        used.update([int(center)] + rings[0] + rings[1])
    assert all(used[i+1] == kind for i, kind in enumerate(kinds)), 'Face copies disagree on shared slots'

    inventory = code.split('#rubix-cube = {', 1)[1].split('#solved-rubix-cube', 1)[0]
    pieces = re.findall(r'\{cubie-id:(\d+), \*6\+\{cube-sticker\|((?:\{[\w-]+\}){6})\}\}', inventory)
    assert len(pieces) == 26
    assert [int(n) for n, _ in pieces] == list(range(1, 27))
    sticker_counts = Counter()
    for idx, stickers in pieces:
        actual = re.findall(r'\{([\w-]+)\}', stickers)
        p = coords[int(idx)-1]
        expected = [color if dot(p, axis) == 1 else 'cube-plastic' for color, axis in zip(COLORS, AXES)]
        assert actual == expected, (idx, actual, expected)
        sticker_counts.update(c for c in actual if c != 'cube-plastic')
    assert sticker_counts == {color: 9 for color in COLORS}
    solved = code.split('#solved-rubix-cube =', 1)[1]
    assert [int(n) for n in re.findall(r'occupant=%\.cubies@\[(\d+)\]', solved)] == list(range(1, 27))
    assert 'cube-slot:{cube-identity-orientation,}' in solved

    def turn(state, normal, clockwise=True):
        result = dict(state)
        for p, (identity, frame) in state.items():
            if dot(p, normal) != 1:
                continue
            dest = rotate(p, normal, clockwise)
            # Inverse rotation gives the prior direction now facing this one.
            rotated = tuple(frame[AXES.index(rotate(axis, normal, not clockwise))] for axis in AXES)
            assert rotated in orientations
            result[dest] = (identity, rotated)
        assert sorted(v[0] for v in result.values()) == list(range(1, 27))
        return result

    initial = {p: (i+1, IDENTITY) for i, p in enumerate(coords)}
    for normal in NORMALS.values():
        for clockwise in (True, False):
            changed = turn(initial, normal, clockwise)
            assert sum(changed[p] != initial[p] for p in coords) == 9
            assert turn(changed, normal, not clockwise) == initial
            repeated = initial
            for _ in range(4):
                repeated = turn(repeated, normal, clockwise)
            assert repeated == initial
    assert turn(turn(initial, NORMALS['green']), NORMALS['red']) != turn(turn(initial, NORMALS['red']), NORMALS['green'])
    # A long deterministic mixed sequence and its inverse keep identity/frame.
    sequence = [(NORMALS[COLORS[(i*5+i//7) % 6]], i % 3 != 0) for i in range(240)]
    scrambled = initial
    for normal, clockwise in sequence:
        scrambled = turn(scrambled, normal, clockwise)
    for normal, clockwise in reversed(sequence):
        scrambled = turn(scrambled, normal, not clockwise)
    assert scrambled == initial
    print('Geometry PASS: 26 cubies/slots, 6 shared faces, 24 proper orientations, 54 stickers.')
    print('Turn specification PASS: all 12 inverses/four-turns, mixed composition, 240-turn undo.')
    return code


def check_parser(executable, code):
    executable = Path(executable).resolve()
    with tempfile.TemporaryDirectory(prefix='proteus-rubix-faces-') as name:
        root = Path(name)
        (root / 'assets').symlink_to(executable.parent / 'assets', target_is_directory=True)
        (root / 'sessionDB.pr').write_text('')
        (root / 'defaultTests.tst').write_text('# isolated model parser check\n')
        encoded = code.replace('\\', '\\\\').replace('\n', r'\n').replace(',', r'\,')
        fixture = root / 'model.tst'
        fixture.write_text('model/faces, Parse face model, ' + encoded + ', , parse\n')
        result = subprocess.run([str(executable), '-t', str(fixture)+':'], cwd=root,
                                capture_output=True, text=True, timeout=20)
        assert result.returncode == 0 and 'Total Failures/Tests: 0/1' in result.stdout, result.stdout + result.stderr
        print('Proteus parser PASS. Normalization and GUI integration are separate, pending checks.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--model', type=Path, default=Path(__file__).resolve().parents[1] / 'public/Things/rubixFaces.pr')
    parser.add_argument('--proteus', type=Path, help='Optional path to the built TestProteus executable')
    args = parser.parse_args()
    code = check_model(args.model)
    if args.proteus:
        check_parser(args.proteus, code)
