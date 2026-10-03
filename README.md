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
