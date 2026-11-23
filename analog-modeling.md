# Modeling rational coordinates and T-lists

Use a coordinate to say where something is, a signed displacement to say
how far it moves, and a whole tick to name a position on a chosen grid.
Write readings as fractions when their exact ratios matter.

## A scale can stay unknown

```proteus
{#instrument = (shared-scale({1/4 1/6}))}
instrument.multiple-of
tick-coefficient(instrument,1/4)
tick-coefficient(instrument,1/6)
scale-density(instrument,24)
turn-degrees(1/4)
```

The readings constrain N to 12m for any positive integer m. Their ticks
are 3m and 2m, respectively. At density 24 they are 6 and 4. With no chosen count the coordinates and the 90-degree
conversion are still exact. For one evolving scale, pass the result of
`refine-scale(instrument,1/8)` to later observations. Its factor is 24.
Keep separate instruments on separate scales when they can have different
densities.

## Choose the endpoint rule

| Reading | Kernel expression | Result |
| --- | --- | --- |
| Full travel of a linear control | `proportion:1` | 1 |
| Linear position past full travel | `proportion:9/8` | Rejected |
| Full revolution | `cyclic-coordinate(360,360)` | 0 degrees |
| Quarter turn backward from zero | `cyclic-coordinate(-1/4,1)` | 3/4 turn |
| Whole tick 4 on an eight-division grid | `turn-at-tick(shared-scale({}),8,4)` | 1/2 turn |

On a closed grid the endpoints are ticks 0 and N, giving N+1 positions.
For periodic coordinates, wrap to [0, period) to give the common endpoint
one representation. Apply wrapping at the point where orientation is needed.
Keep the signed, unwrapped travel when direction or revolution count matters.

## Sample a represented transition

```proteus
{#motion = {T {start:0 span:1/4}}}
sample-turn(motion@[1],0)
sample-turn(motion@[1],1/2)
sample-turn(motion@[1],1)
```

The three queries return 0, 1/8, and 1/4 turn. The one-based list index
selects the represented segment. Its progress is an exact rational in the
closed unit interval. A negative span reverses motion and zero span holds
position. Store a new segment when the motion law changes. Interior samples
do not require new list members or a subdivision count. For a timeline with multiple durations, select the segment and convert elapsed
time to local progress before calling the sampler.
