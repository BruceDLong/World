# World

This repository is the shared public Proteus world-model knowledge base used
by both Proteus and Slipstream. The model sources and related assets live in
`public/`; `public/KernelKB.pr` supplies the protected bootstrap knowledge, and
`public/PublicKB.pr` contains the top-level `%W` world model.
Collection-local prerequisite definitions may still use the `Foundation.pr`
name, as in `public/Informatics/Foundation.pr`.

For bounded rational types, shared tick grids, T-list sampling, storage padding,
and measurement precision, see [Modeling rational coordinates and T-lists](analog-modeling.md).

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

## Relational physical modeling

See the [Physical Modeling Cookbook](Cookbook/physical-foundations.md) (C01–C11)
for exact rational geometry, attachment frames, rotating joints, and examples
of operational and physical relationships. The kernel additions are ordinary
Proteus models; the existing renderer-facing definitions are preserved.

The examples under [examples/physical/](examples/physical/) are experimental
models, not replacements for the installed cube and bicycle definitions:

| Example | Purpose |
| --- | --- |
| frame-tubes.pr | Shared endpoints and frame closure |
| rubix-core-tubes.pr | Six-spindle core geometry |
| hinge-render.pr | Phase-driven rendering (requires the installed spindle model) |
| bicycle-skeleton.pr | Frame, steering, wheels, saddle and handlebars |
| bicycle-drivetrain.pr | Engaged motion, coasting and full drivetrain presentation |
| bicycle-braking.pr | Momentum change, heat transfer and stationary hold |
| collective-internal-motion.pr | Translation, rotation, internal vibration and energy |

For bicycle experiments, load KernelKB.pr and then the skeleton, drivetrain,
and braking documents in order as a private CLIP model. Render the bound
individuals with their percent-prefixed names. For example, %drive-quarter
shows the complete drivetrain after a quarter crank turn; %drive-steered is
the stationary steered operational pose, including pedals and chain. The
latter was added during the consolidation pass and still requires a live render
check. It is not a curved-motion solver.

The December 2 CLIP tests verified many individual queries and actual renders
against a private replacement kernel with installed imports. Full checkout
bootstrap, engine suite, and Slipstream regression verification are still
required before merging. See the Cookbook verification notes and
[engine follow-up](docs/physical-modeling-engine-followup.md) for the historical
failure reproductions, repairs verified on December 2, and remaining limits.

## History foundation and Earth

The current work is the first stage of [the history plan](docs/history-stages.md):
a common temporal coordinate, persistent identities, independent events,
relationships, and places. Life, including humans and persons, comes next;
civilizations and academic/research attribution follow. The [research
ledger](docs/history-research-ledger.md) retains scientific references as
development notes, outside the runtime model.

| Source | Responsibility |
| --- | --- |
| `public/History/Time.pr` | Astronomical year zero, era conversion, uncertain dates, occupied spans, named periods |
| `public/History/Foundation.pr` | Entity identities, participants, events, changes, dated relationships |
| `public/History/Places.pr` | Surface places, coordinate frames, geographic configurations |
| `public/Nature/Space/Space.pr` | Star, planet, satellite, system, galaxy, universe vocabulary |
| `public/Nature/Space/Sol.pr` | Sun, eight named planets, Moon, modern orbital relationships |
| `public/Nature/Earth/History.pr` | Initial physical-history records, modern continent/ocean organization |
| `public/PublicKB.pr` | Universe root and catalogs referring to those same individuals |

The year-zero coordinate is not the beginning of the Universe. A bounded
`history-date` describes uncertainty about one instant; `history-span` describes
an occupied interval. Named civil intervals are half-open: the 1800s are
`[1800,1900)`, the twentieth century `[1901,2001)`, and the 1980s `[1980,1990)`.
See [the temporal interface](docs/history-time.md).

Named entities persist across descriptions. Catalog membership does not claim
that every member existed simultaneously or throughout the subject's lifetime.
Catalog indices are presentation order, without temporal meaning; these
collections are not a master T-list. Explicit `history-before`
relationships record known order even when uncertain dates overlap. Numerical
dates do not themselves supply engine T-support alignment.

The old two Earth orientations were an arbitrary traversal probe. The user
reports that it passed and was forgotten. Its values and dependent acceptance
cases have been removed; they were not intended Earth facts.

Run the actual parser and runtime checks with:

```sh
python3 tests/check_history.py --proteus ../Proteus/LocalBuild/TestProteus
```

Use `--parse-only` for syntax checking alone. The former
`tests/check_astronomy.py` entry point delegates to this runner. The runner
requires both a successful process status and matching printed failure/test
totals. Numeric checks demand complete readings; intentionally unknown and
rejected cases have explicit expectations. Ordinary text assertions compare
the engine's rendered text without a separate completeness check.

Current verification passes **9 source-parser cases and 74 history runtime
cases** on Proteus `81910ac9`. Existing numeric regression checks retain two
measurement failures also reproduced on the pre-change World tree; their
expectations remain unchanged. [Implementation notes](docs/history-model.md)
record the complete results, examples, and remaining boundaries.

## Discrete Rubix cube (level 1)

`public/Things/rubixCube.pr` defines the 26 cubies in a solved state and both
quarter-turns of each face. A state places each cubie at the intersection of
three layers. The central intersection is empty. A cubie's painted surfaces
stay in its own frame, and its signed body axes give its orientation in the cube.

For example, turn red clockwise and then white counterclockwise:

```proteus
rubix-level-one({T solved-rubix-level-one rubix-red-clockwise() rubix-white-counterclockwise()})
#turns=%ctx.rubix-level-one
rubix-green-face(%turns@[2])@[3]@[3].surfaces
```

The final line reads the red–white–green corner through the green face just
after the red turn. Its cubie carries blue, white, and red. The same corner is
visible through `rubix-white-face(%turns@[2])@[3]@[3]` and
`rubix-red-face(%turns@[2])@[3]@[3]`. Each face reads the same spatial state.
Clockwise is viewed from outside the named face.

Run `python3 tests/check_rubix_level_one.py` from World with a built sibling
Proteus checkout. The check runs the model in TestProteus and compares all
cubies with integer rotation geometry, including the views from adjacent faces.
Slipstream's scene uses the existing `rubix-cube` entry point.

## Earlier face-model prototype

`public/Things/rubixFaces.pr` contains a separate prototype.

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
