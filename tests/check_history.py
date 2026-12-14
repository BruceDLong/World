#!/usr/bin/env python3
"""Parse the actual history sources and run the Proteus acceptance fixtures.

The default performs both parsing and runtime evaluation. --parse-only omits
runtime evaluation; --normalize is a compatibility spelling for the default.
No Python source-shape check substitutes for Proteus execution.

Runtime fixtures use <READINGS> for complete numeric results and explicit
<PARTIAL>/<REJECTED> expectations where intended. The current Proteus harness
compares ordinary text expectations by rendered output; it does not separately
certify complete status for those text assertions.
"""

import argparse
from pathlib import Path
import re
import subprocess
import sys
import tempfile


SOURCE_PATHS = (
    'KernelKB.pr',
    'History/Time.pr',
    'History/Foundation.pr',
    'History/Places.pr',
    'Nature/Space/Space.pr',
    'Nature/Space/Sol.pr',
    'Nature/Earth/Earth.pr',
    'Nature/Earth/History.pr',
    'PublicKB.pr',
)
RUNTIME_FIXTURES = ('history-time.tst', 'history-model.tst')
CASE_TIMEOUT_SECONDS = 3


def encode(value):
    """Escape one field using the Proteus .tst file convention."""
    return str(value).replace('\\', '\\\\').replace('\n', r'\n').replace(',', r'\,')


def case_count(path):
    """Count authored cases, not assertions or inferred source properties."""
    lines = [line.strip() for line in path.read_text(encoding='utf-8').splitlines()]
    cases = [line for line in lines if line and not line.startswith('#')]
    if any(line.startswith('@') for line in cases):
        raise ValueError(f'{path}: included fixtures need explicit runner accounting')
    if not cases:
        raise ValueError(f'{path}: acceptance fixture contains no cases')
    return len(cases)


def require_files(paths):
    missing = [str(path) for path in paths if not path.is_file()]
    if missing:
        raise FileNotFoundError('Required history inputs are missing:\n  ' + '\n  '.join(missing))


def run_fixture(executable, fixture, cwd, expected_count, label):
    """Trust real engine results only when exit status and printed totals agree."""
    print(f'{label}: running {expected_count} cases', flush=True)
    command = [str(executable), '-t', str(fixture) + ':', '-T', str(CASE_TIMEOUT_SECONDS)]
    try:
        result = subprocess.run(
            command, cwd=cwd, capture_output=True, text=True,
            timeout=max(90, expected_count * (CASE_TIMEOUT_SECONDS + 2)),
        )
    except subprocess.TimeoutExpired as error:
        for part in (error.stdout, error.stderr):
            if part:
                print(part.decode(errors='replace') if isinstance(part, bytes) else part, end='')
        print(f'{label}: FAILED because the Proteus process exceeded its timeout', file=sys.stderr)
        return False

    output = result.stdout + result.stderr
    print(output, end='' if output.endswith('\n') else '\n')
    totals = re.findall(r'Total Failures/Tests:\s*(\d+)/(\d+)', output)
    observed = tuple(map(int, totals[-1])) if totals else None
    passed = result.returncode == 0 and observed == (0, expected_count)
    if not passed:
        print(
            f'{label}: FAILED (exit={result.returncode}; '
            f'failure/test totals={observed}; expected=(0, {expected_count}))',
            file=sys.stderr,
        )
    return passed


def check_history(root, executable, parse_only=False):
    sources = [root / 'public' / path for path in SOURCE_PATHS]
    fixtures = [root / 'tests' / name for name in RUNTIME_FIXTURES]
    require_files(sources + ([] if parse_only else fixtures))
    require_files([executable])
    counts = {} if parse_only else {path: case_count(path) for path in fixtures}

    with tempfile.TemporaryDirectory(prefix='proteus-history-') as folder:
        work = Path(folder)
        (work / 'TestProteus').symlink_to(executable)
        (work / 'defaultTests.tst').write_text('# Isolated history validation\n', encoding='utf-8')
        (work / 'sessionDB.pr').write_text('', encoding='utf-8')
        assets = work / 'assets'
        assets.mkdir()
        (assets / 'public').symlink_to(root / 'public', target_is_directory=True)
        for context in (root / 'tests').rglob('*.pr'):
            destination = assets / context.relative_to(root / 'tests')
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.symlink_to(context)

        parse_fixture = work / 'history-sources.tst'
        parse_fixture.write_text('\n'.join(
            ', '.join(encode(field) for field in (
                f'history/parse/{index}', f'Parse actual {path}',
                source.read_text(encoding='utf-8'), '', 'parse',
            ))
            for index, (path, source) in enumerate(zip(SOURCE_PATHS, sources), 1)
        ) + '\n', encoding='utf-8')

        if not run_fixture(executable, parse_fixture, work, len(sources), 'Source parser'):
            return False
        print(f'Parser checks PASS: {len(sources)} actual source files.')
        if parse_only:
            print('Runtime checks were not requested (--parse-only).')
            return True

        passed = True
        for fixture, count in counts.items():
            # Run both independent suites even if one reports a failure.
            if not run_fixture(executable, fixture, work, count, fixture.name):
                passed = False
        if passed:
            print(
                f'History checks PASS: {len(sources)} parsed source files and '
                f'{sum(counts.values())} runtime cases across {len(fixtures)} fixtures.'
            )
        return passed


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1],
                        help='World checkout root (default: parent of tests/)')
    parser.add_argument('--proteus', type=Path,
                        help='TestProteus executable (default: sibling Proteus/LocalBuild/TestProteus)')
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--parse-only', action='store_true', help='Parse real sources without running runtime cases')
    modes.add_argument('--normalize', action='store_true', help='Compatibility option; runtime evaluation is already the default')
    args = parser.parse_args(argv)
    root = args.root.resolve()
    executable = (args.proteus or root.parent / 'Proteus' / 'LocalBuild' / 'TestProteus').resolve()
    try:
        return 0 if check_history(root, executable, args.parse_only) else 1
    except (OSError, ValueError) as error:
        print(f'History validation failed: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
