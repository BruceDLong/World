# Road contact and rear freewheel

Open `examples/physical/bicycle-road-game.pr` or `bicycle-stand-game.pr` with the
native Slipstream viewport that supports `model-motion`. Both use the pitched
bicycle geometry. The rear sprocket has its own joint and follows the chainring
at 3:1 even when the rear rim overruns it. The link meshes depict the fitted pose.

The rider stream accepts `apply-pedal-torque(n)`, `apply-rear-torque(n)` and
`apply-front-torque(n)`. Each signed torque in N·m persists until replaced.
Setting a torque to zero releases the load. `hold-pedals()` models the rider
arresting the crank, and `release-pedals()` removes that constraint.
The velocity readout shows crank and wheel angular speeds in rad/s and frame
speed in m/s. On the road, the camera starts tracking after 0.6 m. The repeating
road markings show further travel; the numerical frame position is unwrapped.

## Contact and transmission

The experiment is straight and level. Both wheels have radius 0.65 m and inertia
0.4225 kg·m². Total translating mass is 10 kg and crank inertia is 0.195 kg·m².
These are illustrative parameters in `bicycle-ground-motion.pr`.

- On the stand, each wheel responds to its own torque and inertia. The chain can
  drive the rear wheel through the freewheel. The frame is fixed.
- On the road, both contacts roll without slip, so frame speed equals each
  wheel's angular speed times its radius. Horizontal contact forces sum to
  mass times frame acceleration. For each wheel the torque balance is
  `I α = axle torque + transmitted clutch torque − R F`, with zero clutch torque
  at the front. Static tire friction transmits force and can spin up a passive
  wheel. It dissipates no energy in ideal rolling.
- In the drive direction, rear-wheel speed must be at least three times crank
  speed. The ideal clutch can transmit positive rear-wheel torque at equality.
  When the rear wheel leads, clutch torque is zero. On catch-up the
  viewport advances to the model's exact regime boundary. Holding the pedals
  while coasting leaves both wheel speeds and the frame speed continuous.
- Each tire has an assumed fixed 49.05 N normal load and a static coefficient
  of 0.6. An input requiring more grip is rejected before it replaces the prior
  live loads. Skid, pitching, load transfer, drag, rolling resistance and
  tooth-level contact dynamics are outside this experiment.

## Native acceptance cases

1. On the stand, apply front torque with the rear unloaded. Only the front wheel
   accelerates. Repeat with rear torque and combine independent signed inputs.
2. On the road, apply 7.8 N·m at the rear only. The frame accelerates at 1 m/s²;
   the rear contact force is +11 N and the front is −1 N. Applying the same
   torque only at the front exchanges the two force readings.
3. Apply 23.5 N·m at the pedals with the clutch engaged. The rear hub receives
   7.8 N·m and the frame accelerates at 1 m/s². Release torque and then hold
   the pedals. The crank stays fixed while both wheels and the frame coast.
4. With the wheel already ahead, apply a persistent pedal torque. The crank
   accelerates freely until the clutch engages, with no additional input event.
5. An out-of-grip load preserves the previous loads and motion. The existing
   fixed-gear `forward-motion` scene continues to use its original behavior.

Run the native D-Bus/GTK regression from the Slipstream draft with
`xvfb-run -a dbus-run-session -- /usr/bin/python3 Tests/check_ground_motion.py /path/to/World`.
For a visible window, launch `Slipstream --world-dir /path/to/World --user-file /path/to/World/examples/physical/bicycle-road-game.pr`
from its LocalBuild directory on the desktop.

## Rear-brake and skid experiment

Open `bicycle-skid-game.pr` on the desktop. Apply pedal torque, hold the pedals
while moving, then try `rear-pad-force(25)` for rolling braking or
`rear-pad-force(600)` for a skid. Send `rear-pad-force(0)` during the skid
to release the brake. The frame and rear-tread readings are both in m/s.

The rotor follows the rear hub and the caliper follows the frame. Combined pad
normal force times 0.4 times a 0.175 m track radius gives the available brake
torque. A locked rotor takes only the torque needed to remain stationary.
The fixed rear load and coefficients of 0.6 static and 0.35 sliding friction
govern road contact. During rolling each tire has a 2.34 N·m rolling-resistance
moment. During a rear skid, sliding friction replaces the rear rolling loss.
The front tire continues to roll. The road can spin the released rim back up,
and static grip resumes when tread and frame speeds match.

For a constant-torque interval, `pad-heat` evaluates pad/rotor work from the
actual torque and rotor travel. `skid-dissipation` evaluates road loss from the
sliding force and relative travel. Heat is accounted for across each interface
as a total. Pad temperature, pad travel, tire deformation and dynamic axle
loads are outside this straight-line, held-crank skid experiment.
