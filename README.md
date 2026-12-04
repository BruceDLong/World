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

The unified namespace uses `#` for both reusable models and bindings to existing
individuals. `#planet={T {thing, ...}|...}` defines a temporal model with an
inline state listSpec; `#planet.listSpec` exposes that state template without
maintaining a second `planet-state` definition. `planet` applies the model,
while `#planet` reads the template itself.

After introducing a body, `#Earth=%ctx.planet` binds its occurrence once.
`%Earth` selects that same individual and does not instantiate another planet.
A binding is immutable, although checked constraints may establish previously
unknown facts about its referent. `^name` remains ordinary external relationship
data and does not register a namespace name.

`public/PublicKB.pr` binds Milky-Way and Andromeda in the same way, then
references `%Milky-Way` and `%Andromeda` in a simultaneous galaxy population.
Its supplied Milky Way state references `%Sol-System`, whose state references
`%Sun` and the eight named planets. The existing Milky Way beginning constraint
in a World span is preserved. Single-token spellings `Milky-Way` and `Sol-System`
remain explicit; there is no assumed mapping from spaces to hyphens.

Earth has two explicit local states with orientations `(0,0,0)` and `(0,0,1)`
in a chosen frame, followed by an open future. The angles use radians; no
elapsed time, rotation rate, formation date, orbit or location is supplied.
These are states of one Earth occurrence within the planet population.

Run the authored-structure and real-parser checks with:

```sh
python3 tests/check_astronomy.py --proteus ../Proteus/LocalBuild/TestProteus
```

The structure checks cover history/population levels, the named inventory,
Earth's two orientations, and twelve individual cursor bindings.
They do not implement or certify Proteus normalization. Run the separate,
intended runtime acceptance cases with:

```sh
python3 tests/check_astronomy.py --proteus ../Proteus/LocalBuild/TestProteus --normalize
```

With the unified naming implementation, all four source-parser checks pass.
The runtime file retains 14 cases: all five naming controls and the two finite
history controls pass. The seven actual Earth/Sol reads still stop during
context loading at `Open source correspondence needs span alignment`, before
their queries run. The runner returns nonzero and preserves the intended
results. General open-lifetime population correspondence and the symbolic World
bootstrap remain engine prerequisites; successful naming checks do not certify
astronomy execution.

An isolated Slipstream run with these fresh World sources still renders the
existing two Rubix states and navigates forward/back to the same occurrence,
with no cursor/display errors and normal shutdown. The existing open-source
span-alignment diagnostic remains. This is consumer regression coverage, not
astronomy execution certification.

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
