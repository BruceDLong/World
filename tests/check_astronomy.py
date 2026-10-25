#!/usr/bin/env python3
"""Check the authored astronomy structure and optionally use Proteus itself.

The shape checks verify this model's history/population levels, named inventory
and orientation sample. They are not a Proteus evaluator. --proteus runs the
real parser on all changed sources; --normalize also runs the intended runtime
acceptance cases and returns nonzero for any unresolved/unsupported result.
"""
import argparse
from pathlib import Path
import re
import subprocess
import tempfile

PLANETS = ('Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune')


def code(path):
    text = re.sub(r'/\*.*?\*/', '', path.read_text(), flags=re.S)
    return '\n'.join(line.split('//', 1)[0] for line in text.splitlines())


def braced(text, start):
    first = text.index('{', start)
    depth = 0
    for pos in range(first, len(text)):
        if text[pos] == '{':
            depth += 1
        elif text[pos] == '}':
            depth -= 1
            if depth == 0:
                return text[first:pos+1]
    raise AssertionError('Unclosed model record')


def definition(text, name):
    match = re.search(r'#' + re.escape(name) + r'\s*=\s*', text)
    assert match, 'Missing definition: ' + name
    return text[match.end():text.index('{', match.end())].strip(), braced(text, match.end())


def individuals(text):
    """Read this fixture's constructor and existing-occurrence bindings."""
    result = {}
    for match in re.finditer(r'#([\w-]+)\s*=\s*(star|planet|solar-system|galaxy)\b', text):
        tail = text[match.end():]
        body = braced(text, match.end()) if re.match(r'\s*:\s*\{T', tail) else ''
        assert match[1] not in result, 'Duplicate individual: ' + match[1]
        result[match[1]] = (match[2], body)
    # Existing World galaxy declarations still name their preceding occurrence.
    for match in re.finditer(r'(?<![\w-])(star|planet|solar-system|galaxy):\s*(?=\{T)', text):
        if re.search(r'#[\w-]+\s*=\s*$', text[:match.start()]):
            continue
        body = braced(text, match.end())
        following = text[match.end():]
        first = following.index('{')
        suffix = following[first+len(body):]
        name = re.match(r'\s*#([\w-]+)\s*=\s*%ctx\.([\w-]+)\b', suffix)
        assert name and name[2] == match.group(1), 'Missing individual cursor binding for ' + match.group(1)
        assert name[1] not in result, 'Duplicate individual: ' + name[1]
        result[name[1]] = (match.group(1), body)
    return result


def compact(text):
    return re.sub(r'\s+', '', text)


def check_model(root):
    public = root / 'public'
    space = code(public / 'Nature/Space/Space.pr')
    sol = code(public / 'Nature/Space/Sol.pr')
    model = code(public / 'PublicKB.pr')
    kernel = code(public / 'KernelKB.pr')
    for noun in ('star', 'planet', 'solar-system', 'galaxy'):
        qualifier, body = definition(space, noun)
        assert qualifier == '#' and compact(body).startswith('{T{') and compact(body).endswith('|...}'), noun
        assert not re.search(r'#' + re.escape(noun) + r'-state\s*=', space), 'Duplicate state definition: ' + noun
        assert not re.search(r'#' + re.escape(noun) + r'\s*=', kernel), 'Duplicate kernel model: ' + noun
        state = braced(body, body.index('T') + 1)
        assert not compact(state).startswith('{T'), 'State must be an S-context: ' + noun
    assert 'solar-systems' in compact(braced(definition(space, 'galaxy')[1], 2))
    system_state = compact(braced(definition(space, 'solar-system')[1], 2))
    assert system_state.startswith('{star,planets,')
    headers = re.findall(r'#([\w-]+)\s*=\s*([^\n]+)', sol + model)
    assert len(headers) == 12, 'Expected twelve named individuals'
    assert not any(rhs.startswith('#') for _, rhs in headers), 'Individual bindings must not construct templates'
    assert '^name' not in sol + model and not re.search(r'~[A-Za-z]', sol + model), 'Legacy namespace naming'
    bodies = individuals(sol)
    assert set(bodies) == {'Sun', 'sol-system', *PLANETS}
    assert bodies['Sun'][0] == 'star'
    for planet in PLANETS:
        assert bodies[planet][0] == 'planet', planet
    earth_ref = re.search(r'%Earth\^T\s*=\s*', sol)
    assert earth_ref, 'Missing Earth temporal-span assertion'
    earth = braced(sol, earth_ref.end())
    poses = re.findall(r'orientation:\s*\{xRot:(\d+),\s*yRot:(\d+),\s*zRot:(\d+)\}', earth)
    assert poses == [('0', '0', '0'), ('0', '0', '1')], poses
    assert earth.count('orientation:') == 2 and compact(earth).endswith('...}')
    system_body = bodies['sol-system'][1]
    system = compact(system_body)
    assert bodies['sol-system'][0] == 'solar-system'
    assert system.startswith('{T{') and system.endswith('...}')
    inventory = braced(system_body, system_body.index('T') + 1)
    assert '#Sun=star,' in compact(inventory)
    planets_start = re.search(r'planets\s*:', inventory)
    assert planets_start, 'Missing planet population'
    population = braced(inventory, planets_start.end())
    assert tuple(re.findall(r'#([\w-]+)\s*=\s*planet\b', population)) == PLANETS
    after_inventory = system_body[system_body.index(inventory)+len(inventory):]
    assert after_inventory.lstrip().startswith('|'), 'Inventory must constrain every Sol state'
    first_state = braced(after_inventory, after_inventory.index('|') + 1)
    assert '%Earth^T=' in compact(first_state), 'Earth history must be inside one Sol state'
    galaxies = individuals(model)
    assert set(galaxies) == {'Milky-Way', 'Andromeda'}
    assert all(kind == 'galaxy' for kind, _ in galaxies.values())
    milky_way = compact(galaxies['Milky-Way'][1])
    assert milky_way.startswith('{T{') and 'solar-systems:{solar-system|%Sol-System...}' in milky_way
    population = re.search(r'^\s*galaxies:', model, re.M)
    assert population and compact(braced(model, population.end())) == '{galaxy|%Milky-Way%Andromeda...}'
    assert '%Milky-Way.asTList.begin' in model and '%W@[6600 : *100+{million-year| ...}].cut' in model
    print('Authored astronomy checks PASS: unified # names, nested constructors and aliases, explicit templates and S/T models, one Sun, eight planets, two Earth states.')


def encode(text):
    return text.replace('\\', '\\\\').replace('\n', r'\n').replace(',', r'\,')


def run_fixture(executable, fixture, cwd, expected):
    result = subprocess.run([str(executable), '-t', str(fixture)+':', '-T', '3'], cwd=cwd,
                            capture_output=True, text=True, timeout=90)
    output = result.stdout + result.stderr
    print(output, end='')
    totals = re.findall(r'Total Failures/Tests:\s*(\d+)/(\d+)', output)
    return result.returncode == 0 and totals and tuple(map(int, totals[-1])) == (0, expected)


def check_engine(root, executable, normalize):
    executable = executable.resolve()
    with tempfile.TemporaryDirectory(prefix='proteus-astronomy-') as name:
        work = Path(name)
        (work / 'TestProteus').symlink_to(executable)
        (work / 'defaultTests.tst').write_text('# Isolated astronomy run\n')
        (work / 'sessionDB.pr').write_text('')
        assets = work / 'assets'
        assets.mkdir()
        (assets / 'public').symlink_to(root / 'public', target_is_directory=True)
        for context in ('astronomy-context.pr', 'astronomy-types-context.pr'):
            (assets / context).symlink_to(root / 'tests' / context)
        paths = ('KernelKB.pr', 'Nature/Space/Space.pr', 'Nature/Space/Sol.pr', 'PublicKB.pr')
        fixture = work / 'parse.tst'
        fixture.write_text('\n'.join(f'astronomy/parse/{i}, Parse actual source, {encode((root / "public" / path).read_text())}, , parse'
                                     for i, path in enumerate(paths)) + '\n')
        if not run_fixture(executable, fixture, work, len(paths)):
            return False
        if normalize:
            fixture = root / 'tests/astronomy-model.tst'
            count = sum(bool(line.strip()) and not line.lstrip().startswith('#') for line in fixture.read_text().splitlines())
            return run_fixture(executable, fixture, work, count)
        print('Parser checks PASS. Runtime normalization is separate; use --normalize to run its acceptance cases.')
        return True


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--proteus', type=Path)
    parser.add_argument('--normalize', action='store_true')
    args = parser.parse_args()
    if args.normalize and not args.proteus:
        parser.error('--normalize requires --proteus')
    model_root = args.root.resolve()
    check_model(model_root)
    if args.proteus and not check_engine(model_root, args.proteus, args.normalize):
        raise SystemExit(1)
