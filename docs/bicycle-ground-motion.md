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
