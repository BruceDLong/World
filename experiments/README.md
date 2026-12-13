# Slipstream experiments

Start the local Slipstream executable from its build directory. Pass an
absolute path to the World checkout and the user file you want to open.

```sh
./Slipstream --world-dir /path/to/World --user-file /path/to/World/experiments/bike.pr
```

| User file | What to try |
| --- | --- |
| [bike.pr](bike.pr) | Inspect the assembled public `bike`. |
| [bicycle-chain-game.pr](bicycle-chain-game.pr) | Follow the cyan link as it picks up and releases load on both sprockets. The readout shows its tooth force in newtons. |
| [bicycle-road-game.pr](bicycle-road-game.pr) | Apply torque to the pedals or either axle on a level road. |
| [bicycle-stand-game.pr](bicycle-stand-game.pr) | Turn each wheel independently on the stand. |
| [bicycle-coast-game.pr](bicycle-coast-game.pr) | Apply pedal torque, set it to zero and hold the pedals. Watch rolling resistance bring the bike to rest. |
| [bicycle-skid-game.pr](bicycle-skid-game.pr) | Squeeze and release the rear brake. Compare frame and rear tread speeds. |
| [bicycle-pitched-game.pr](bicycle-pitched-game.pr) | Advance a quarter-turn through 13 modeled states. |
| [bicycle-live-game.pr](bicycle-live-game.pr) | Try the original single-speed live drivetrain. |
| [puck-straight-game.pr](puck-straight-game.pr) | Launch the orange puck into an equal-mass target. |
| [puck-heavy-game.pr](puck-heavy-game.pr) | Repeat with a blue puck of twice the mass. |
| [puck-offset-game.pr](puck-offset-game.pr) | Try a glancing collision. |
| [puck-clear-game.pr](puck-clear-game.pr) | Observe a near miss with 5 cm of clearance. |

The other `.pr` files in this folder supply experiment-specific actions,
scene arrangements and contact laws. Each user file loads its own helpers.
