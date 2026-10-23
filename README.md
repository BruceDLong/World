# World

This repository is the shared public Proteus world-model knowledge base used
by both Proteus and Slipstream. The model sources and related assets live in
`public/`; `public/KernelKB.pr` supplies the protected bootstrap knowledge, and
`public/PublicKB.pr` contains the top-level `%W` world model.
Collection-local prerequisite definitions may still use the `Foundation.pr`
name, as in `public/Informatics/Foundation.pr`.

## Checkout layout

Keep the repositories as siblings:

```text
devl/
├── Proteus/
├── Slipstream/
└── World/
    └── public/
```

Then create the local resource links from each consumer repository:

```sh
cd /path/to/devl/Proteus
ln -s ../../World/public Resources/public

cd /path/to/devl/Slipstream
ln -s ../../World/public Resources/public
```

The links are intentionally ignored by the consumer repositories. Verify a
checkout before building with:

```sh
test -f Resources/public/KernelKB.pr
```

## Astronomy histories and Sol System

`public/Nature/Space/Space.pr` defines each star, planet, solar system and
galaxy as a T-history of S-states. A galaxy state contains a simultaneous
population of solar systems; a solar-system state contains populations of
stars and planets. Population members are not successive states. The general
models leave population sizes open and permit multiple stars in a system.

`public/Nature/Space/Sol.pr` supplies the named Sun and the eight planets:
Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus and Neptune. Its supplied
Sol-System state has one star and eight planets. These counts constrain that
state; formation chronology and later population changes are not modeled.

General word definitions use `#`, such as `#planet`. Individual bodies are
introduced by external name associations such as `planet:{T ...}^name=Earth`.
A description can also contain a `^name=Bob` field. Use `~Earth` to resolve the
named individual; a bare name value and its bearer are distinct. These names do
not define reusable `#Earth` or `#Sun` templates, and referring to them must not
instantiate additional bodies. The simple examples need no explicit spelling
or pronunciation records.

`public/PublicKB.pr` introduces Milky-Way and Andromeda through `^name`, then
references them in a simultaneous galaxy population. Its supplied Milky Way
state references the named Sol-System, whose supplied state references the
named Sun and eight planets. The existing Milky Way beginning constraint in a
World span is preserved. The source keeps the existing single-token spellings
`Milky-Way` and `Sol-System`; it does not assume a mapping from spaces to hyphens.

Earth has two explicit local states with orientations `(0,0,0)` and `(0,0,1)`
in a chosen frame, followed by an open future. The angles use radians; no
elapsed time, rotation rate, formation date, orbit or location is supplied.
These are states of one Earth occurrence within the planet population.

Run the authored-structure and real-parser checks with:

```sh
python3 tests/check_astronomy.py --proteus ../Proteus/LocalBuild/TestProteus
```

The structure checks cover history/population levels, the named inventory,
Earth's two orientations, and twelve individual name associations.
They do not implement or certify Proteus normalization. Run the separate,
intended runtime acceptance cases with:

```sh
python3 tests/check_astronomy.py --proteus ../Proteus/LocalBuild/TestProteus --normalize
```

At Proteus `41c6efc`, all four source-parser checks pass. The runtime file has
14 acceptance cases: the external-name lookup control and external-field parser
case pass; 12 remain active failures. The three individual-name cases report
`Named value has no available definition`. All seven actual Earth/Sol reads
stop during context loading at the same diagnostic, before their queries run.
The two finite history controls use `astronomy-types-context.pr` without the
named data, and independently report `Named list template needs an
occurrence-width proof`. The runner returns nonzero and preserves the intended
results. The symbolic World bootstrap remains a separate known prerequisite.

The engine currently records external associations and supports the basic
`~name` property lookup. Word-valued individual naming and resolution through
those names need further implementation; the model does not replace them with
word definitions. Naming scope, collisions and richer name metadata remain
outside this example.

An isolated Slipstream run with these fresh World sources still renders the
existing two Rubix states and navigates forward/back to the same occurrence,
with no cursor/display errors and normal shutdown. The existing open-source
span-alignment diagnostic remains. This is consumer regression coverage, not
astronomy execution certification.

## Face-based Rubix model under construction

`public/Things/rubixFaces.pr` is the new model. `Things.pr` still loads the
working `rubixCube.pr`; switching Slipstream is a later integration step.

A `rubix-cube` contains an immutable `cubies` inventory and a `history` T-list.
Each `rubix-state` has 26 spatial slots and six face views of those same slots.
A slot holds a location, an occupant reference, and an exact orientation.
Sticker facts belong to the inventory cubie. All record fields are unordered;
only enumerations, direction maps, face rings, and history are ordered.
The six face colors/axes follow the supplied newer model, including white.

Orientations map the six cube directions to local cubie directions. The finite
oneOf enumerates the 24 proper rotations, excluding reflections. A face turn
can permute the four edge occupants and four corner occupants, and permute the
orientation entries of all nine face cubies, including the center. The solved
initial condition is separate; ordinary states do not require every sticker
on a face to have the center's color.

Run the independent model checks with:

```sh
python3 tests/check_rubix_faces.py
python3 tests/check_rubix_faces.py --proteus ../Proteus4/LocalBuild/TestProteus
```

These check the authored topology, stickers, exact rotations, inverse/four-turn
properties, a mixed 240-turn sequence and its undo, and optionally parsing.
The Python turn operation is a mathematical test oracle, not an implementation
used by Proteus or Slipstream. The twelve Proteus verbs remain to be written.

Runtime normalization is not certified by those checks. Initial probes leave
nested reads unresolved, including `rubix-state.slots@[1].location.xLoc`
(expected value -1) and
`solved-rubix-cube.history@[1].slots@[1].occupant.cubie-id` (expected value 1).
Those are the next graph acceptance cases. Definition-only normalization
settles, but does not prove that these instance relationships can execute.
Arbitrary supplied states also need an occupancy/bijection constraint; the
planned turn permutations preserve one-to-one occupancy from solved input.
The renderer needs the new history path, direction convention, and full
saturation/brightness handling for white and plastic before replacing the live
cube model. It must render canonical slots once, not each face's references.
