#!/usr/bin/env python3
"""Evaluate cube turns with Proteus and compare all placements with geometry.

Build Proteus4 first. The driver uses its generated C++ test translation unit,
then applies only ordinary normalize/addRHS calls. No move is executed in C++.
Use --sequence to check composition as well as the twelve separate turns.
"""
import argparse
from pathlib import Path
import shlex
import subprocess
import tempfile
from check_rubix_turn_geometry import FACE_COLORS, expected, read_model


def check_run(binary, root, moves, timeout, workdir):
    result = subprocess.run([str(binary), str(root), *moves], text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            timeout=timeout, cwd=workdir)
    states = {}
    for line in result.stdout.splitlines():
        if line.startswith('STATE '):
            _, step, slot, frame, body = line.split(' ', 4)
            assert slot not in states.setdefault(int(step), {}), ('duplicate slot', slot)
            states[int(step)][slot] = (int(frame), body)
    assert result.returncode == 0, result.stderr[-4000:]
    assert len(states) == len(moves) + 1, ('missing state', result.stderr[-4000:])
    assert f'IMMUTABLE {len(states)}' in result.stdout
    positions, frames, _ = read_model(root)
    wanted = states[0]
    assert set(wanted) == set(positions)
    for step, move in enumerate(moves, 1):
        wanted = expected(wanted, positions, frames, move)
        actual = states[step]
        assert actual == wanted, (move, {k: (actual.get(k), v) for k, v in wanted.items()
                                        if actual.get(k) != v})
    print('PASS ' + ' '.join(moves), flush=True)


def main():
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--engine', type=Path, default=root.parent / 'Proteus4')
    parser.add_argument('--binary', type=Path, help='Reuse a previously built integration driver')
    parser.add_argument('--sequence', nargs='+', action='append', default=[],
                        help='Additional verb sequence; validates every intermediate state')
    parser.add_argument('--only-sequences', action='store_true')
    parser.add_argument('--timeout', type=float, default=180,
                        help='Maximum seconds for each process, including source-state checks')
    args = parser.parse_args()
    moves = [f'rubix-{face}-{direction}' for face in FACE_COLORS
             for direction in ('clockwise', 'counterclockwise')]
    cases = [] if args.only_sequences else [[move] for move in moves]
    cases.extend(args.sequence)
    if not cases or any(move not in moves for case in cases for move in case):
        parser.error('supply a sequence of known rubix face-turn verbs')
    with tempfile.TemporaryDirectory(prefix='rubix-turn-check-') as temporary:
        binary = args.binary.resolve() if args.binary else Path(temporary) / 'check-rubix-turns'
        if not args.binary:
            generated = args.engine.resolve() / 'LocalBuild/TestProteus.cpp'
            if not generated.is_file():
                parser.error('Build Proteus4 before running the engine check')
            flags = shlex.split(subprocess.check_output(
                ['pkg-config', '--cflags', '--libs', 'icu-uc', 'icu-io'], text=True))
            subprocess.run(['g++', '-O1', '-g0', '-std=gnu++17', '-fpermissive', '-pthread',
                            f'-DPROTEUS_TEST_CPP="{generated}"', '-I' + str(generated.parent),
                            str(root / 'tests/check_rubix_turns.cpp'), '-o', str(binary),
                            '-lgmp', '-lgmpxx', *flags], check=True)
        for case in cases:
            try:
                check_run(binary, root, case, args.timeout, temporary)
            except subprocess.TimeoutExpired as error:
                detail = error.stderr or b''
                if isinstance(detail, bytes):
                    detail = detail.decode(errors='replace')
                raise AssertionError(f'Timed out: {case}\n{detail[-4000:]}') from None


if __name__ == '__main__':
    main()
