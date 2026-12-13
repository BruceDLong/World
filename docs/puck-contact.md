# Contact between two free pucks

Open one of these user files from `examples/physical` in the local Slipstream
draft. Send `puck-launch(1)` once from rest. It gives the orange puck a 1 m/s
velocity increment in X. Both radii are 0.5 m. The orange puck has mass 1 kg. The blue puck has mass 1 kg in the original three scenes and 2 kg in the heavy-target scene.

| Scene | Target offset | Expected result |
| --- | --- | --- |
| `puck-straight-game.pr` | 0 m | At 1 s the orange puck stops and the blue puck moves at 1 m/s. |
| `puck-heavy-game.pr` | 0 m | At 1 s the 1 kg orange puck rebounds at 1/3 m/s and the 2 kg blue puck moves forward at 2/3 m/s. |
| `puck-offset-game.pr` | 0.6 m | At 1.2 s the orange puck leaves with velocity (0.36, −0.48) m/s and the blue with (0.64, 0.48) m/s in X,Z. |
| `puck-clear-game.pr` | 1.05 m | At 2 s the closest edges are 0.05 m apart. The blue puck stays stationary. |

The four scenes use one contact law. Free flight advances the independent
centers. The squared center distance must stay at least the squared sum of
radii. At first inward contact the two bodies exchange equal and opposite
normal impulses. Their positions stay continuous and their tangential
velocities are preserved. The tests check both components of momentum and
total kinetic energy. The cases assume smooth circular sides, elastic impact
and a frictionless plane. There is one pair and no spin transfer or side walls.

The native viewer resolves these crossings at exact rational times between
frames. Layouts requiring an irrational crossing time currently report that
limitation. The supplied scenes all have exact outcomes.
