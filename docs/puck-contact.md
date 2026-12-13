# Contact between two free pucks

Open one of these user files from `examples/physical` in the local Slipstream
draft. Send `puck-launch(1)` once from rest. It gives the orange puck a 1 m/s
velocity increment in X. Each puck has mass 1 kg and radius 0.5 m.

| Scene | Target offset | Expected result |
| --- | --- | --- |
| `puck-straight-game.pr` | 0 m | At 1 s the orange puck stops and the blue puck moves at 1 m/s. |
| `puck-offset-game.pr` | 0.6 m | At 1.2 s the orange puck leaves with velocity (0.36, −0.48) m/s and the blue with (0.64, 0.48) m/s in X,Z. |
| `puck-clear-game.pr` | 1.05 m | At 2 s the closest edges are 0.05 m apart. The blue puck stays stationary. |

The three scenes use one contact law. Free flight advances the independent
centers. The squared center distance must stay at least the squared sum of
radii. At first inward contact the two bodies exchange equal and opposite
normal impulses. Their positions stay continuous and their tangential
velocities are preserved. The tests check both components of momentum and
total kinetic energy. The cases assume smooth circular sides, elastic impact
and a frictionless plane. There is one pair and no spin transfer or side walls.

The native viewer resolves these crossings at exact rational times between
frames. Layouts requiring an irrational crossing time currently report that
limitation. The three supplied layouts all have exact outcomes.
