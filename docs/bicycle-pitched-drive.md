# Pitched bicycle with raked steering

The private game scene is [bicycle-pitched-game.pr](../examples/physical/bicycle-pitched-game.pr).
It extends the [closed-chain experiment](bicycle-rear-fork-and-chain.md). The earlier bike,
saved experiment, and original frame/rim interference witness remain available.

## Steering

The seat tube runs back 0.35 units for each unit of rise. The head tube runs from
(1.02, 0.8, 0) to (0.845, 1.3, 0) at the same slope. The fork crown sits at the
lower endpoint. Its steering child rotates about the inclined local Y axis. The
blades reach the front axle at (1.3, 0, 0). This construction has zero fork offset.
Both axles stay level with a 2.6-unit wheelbase. The game uses the straight steering
setting. The second setting is a stationary steering geometry test.

## Fitted chain

The 42-tooth chainring and 14-tooth rear sprocket share one nominal roller pitch
of 0.040590278678 model units. Keeping the original two axle centres fixed, the
layout solves for pitch using two 29-link straight spans, 23 pitches around the
front and 7 around the rear. Each sprocket's pitch radius is p/(2 sin(π/N)).
The displayed discs and teeth use the fitted radii. The generator rounds the rest
coordinates to 12 decimal places. Proteus checks the squared length of all 88
pin-to-pin chords against the squared bounds for pitch ± 0.000000001, including
the last-to-first link. The two straight spans are chords between indexed pin
locations. Link orientation changes at the entry and exit joints.

Each displayed link has a pin, hollow roller and two bored side plates. Alternating
plate spacing lets adjacent plates overlap at their common pin. Each tooth is a
cylindrical peg on a root disc. At the registered pose, Proteus checks each of the
24 front and 8 rear seated rollers against both neighboring pegs and the disc.
The allowed roller-to-peg surface gap is 0.001 through 0.0025 units. A separate
rear envelope covers all rear pegs, the root disc and the drive sleeve during
rotation and is checked against the bilateral stays, bridges and near housing.

Pin and pocket IDs are zero-based. `material-link(87,1)` gives the endpoints
of link 87 after one whole pitch of travel. Its far endpoint is the same pin
as the near endpoint of link 0. For fractional travel, `front-seat` and
`rear-seat` require a supplied material pin and tooth pocket to coincide in
pitch coordinates on that sprocket's engaged arc. For example,
`front-seat(29,0,7/8,1/48,7/8)` passes. Changing pocket 0 to 1 rejects.
A drive check tests a pair on each wrap, shared travel and wheel coupling at
every action anchor. Signed travel can cross the chain seam or a whole revolution.

These are prescribed engaged kinematics. The game rotates the cranks, both
wheels and their attached teeth. The rendered links show the registered chain
pose throughout playback. Individual link transforms during pickup, full
sub-pitch rigid-chain closure, tooth-profile contact, force transfer, tension,
slack and swept nonpenetration are open. The flank checks describe the
registered pose only. Neither steering under load nor whole-bike collision
clearance is certified.

## Run and verify

Start a private CLIP game with `viewer_open_game`. Pass this scene as `source`
with `source_path="bicycle-pitched-game.pr"`. The `files` map uses the base
names in the scene's `models` list. Supply the World files from
`examples/physical/`, the draft's `public/KernelKB.pr` as `KernelKB.pr`, and
the existing ProteusLab `models/games/bicycle-surfaces.pr` for the shared tube
surface recipe. This creates a separate game session. Open the `viewer_url`
returned by CLIP. The built-in preset continues to open the earlier bicycle.

The scene declares its default Pedal action, guards and continuous motion
function. Preview the default action with `viewer_action` in `preview` mode.
The scene supplies 13 exact S-states, 0.2 seconds apart. At 0.3 seconds the
sample from rest is (1/32, 3/32, 3/32) turns. Commit the proposal on the parent
to finish at (1/4, 3/4, 3/4). The chain travels 10.5 pitches. Further strokes
consume that endpoint. To exercise reverse motion, preview
`pitched-step($start,-1/4)` with the same scene checks.

From the World checkout, run the regression with an existing native worker
and its tube recipe. It stages the World files in a temporary directory.

```sh
python3 tests/check_pitched_bicycle.py \
  "$PROTEUS/LocalBuild/proteus-game" \
  "$PROTEUS/Examples/ProteusLab/models/games/bicycle-surfaces.pr"
```

The regression checks two successive default strokes and a reverse stroke,
every anchor and an intermediate sample, the fitted loop, invalid pitch,
incorrect pocket and front-wheel travel, and steering in the rendered
coordinate frames at both steering settings. It also checks the original
material-overlap witness, rejection both at rest and at a quarter-turn, and
the separated control. Regenerate the rest layout with
`python3 tools/generate_pitched_chain.py`.

In the private CLIP game, the default quarter-turn passed five static guards
and the drive guard at all 13 anchors and at 0.3 seconds. The sampled full-bike
frame and registered drivetrain close-up were inspected. All 144 signed
60 Hz coordinate readings used by browser playback matched the analytic
trajectory. Adding the original obstructed-drive guard rejected the proposal
at time zero and preserved the parent revision and endpoint.
