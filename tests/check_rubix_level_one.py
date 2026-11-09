#!/usr/bin/env python3
"""Check the discrete cube's actual Proteus histories against integer geometry."""
import argparse
from itertools import product
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

from check_rubix_cube import NORMALS
from check_rubix_faces import dot, rotate


AXES = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
POSITIONS = tuple(product((-1, 0, 1), repeat=3))
ORIGIN = (0, 0, 0)


def solved():
    colors = (('blue', 'green'), ('yellow', 'white'), ('orange', 'red'))
    return {p: (tuple(positive if n > 0 else negative for (negative, positive), n in zip(colors, p) if n), AXES)
            for p in POSITIONS if p != ORIGIN}


def advance(state, color, clockwise):
    normal = NORMALS[color]
    result = {}
    for position, (stickers, axes) in state.items():
        if dot(position, normal) == 1:
            position = rotate(position, normal, clockwise)
            axes = tuple(rotate(axis, normal, clockwise) for axis in axes)
        result[position] = stickers, axes
    return result


def infon(items):
    return '{' + ' '.join(map(str, items)) + '}'


def expected(cubie):
    stickers, axes = cubie
    paints = [f"rubix-{color}-surface:{{paint:'{color}' normal:{infon(NORMALS[color])}}}"
              for color in stickers]
    # Observe which signed body axis now points along each world axis.
    frame = [next(i * dot(axis, world) for i, axis in enumerate(axes, 1) if dot(axis, world))
             for world in AXES]
    return infon(['surfaces:' + infon(paints), 'body-frame:' + infon(frame + [-n for n in frame])])


def at(coords):
    return ''.join(f'@[{n + 2}]' for n in coords)


def observe(path, cubie):
    return infon([path + '.surfaces', path + '.body-frame']) + '//:' + expected(cubie)


def case(label, moves, check_faces=False):
    verbs = [f"rubix-{color}-{'clockwise' if cw else 'counterclockwise'}()" for color, cw in moves]
    lines = ['rubix-level-one({T solved-rubix-level-one ' + ' '.join(verbs) + '})',
             '#played=%ctx.rubix-level-one']
    states = [solved()]
    for color, clockwise in moves:
        states.append(advance(states[-1], color, clockwise))
    for step, state in enumerate(states, 1):
        root = f'%played@[{step}]'
        for pos in POSITIONS:
            path = root + at(reversed(pos))
            lines.append(path + '//:{}' if pos == ORIGIN else observe(path, state[pos]))
        if check_faces:
            for color, normal in NORMALS.items():
                for pos, cubie in state.items():
                    if dot(pos, normal) == 1:
                        # In the face's view, drop its fixed coordinate.
                        coords = [n for n, fixed in zip(pos, normal) if not fixed]
                        path = f'rubix-{color}-face({root})' + at(reversed(coords))
                        lines.append(observe(path, cubie))
    return f'rubix/levelOne/{label}, {label}, ' + r'\n'.join(lines) + ', -, world, public/KernelKB.pr'


def main():
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--proteus', type=Path, default=root.parent / 'Proteus/LocalBuild/TestProteus')
    args = parser.parse_args()
    cases = [case(color, [(color, True)] + [(color, False)] * 5) for color in NORMALS]
    mixed = [('red', True), ('white', True), ('green', False), ('orange', False),
             ('yellow', True), ('blue', False)]
    cases.append(case('overlap', mixed + [(color, not cw) for color, cw in reversed(mixed)], True))
    with TemporaryDirectory(prefix='proteus-cube-') as temp:
        work = Path(temp)
        assets = work / 'assets'
        assets.mkdir()
        (assets / 'public').symlink_to(root / 'public', target_is_directory=True)
        (work / 'sessionDB.pr').touch()
        (work / 'defaultTests.tst').write_text('# Dedicated cube suite\n')
        fixture = work / 'cube.tst'
        fixture.write_text('\n'.join(cases) + '\n')
        run = subprocess.run([args.proteus.resolve(), '-t', str(fixture) + ':'], cwd=work,
                             text=True, capture_output=True, timeout=180)
        output = run.stdout + run.stderr
        print(output, end='')
        if run.returncode or re.findall(r'Total Failures/Tests:\s*(\d+)/(\d+)', output) != [('0', str(len(cases)))]:
            raise SystemExit(1)


if __name__ == '__main__':
    main()
