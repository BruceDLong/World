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

## Compare ticks without choosing a density

Pass the same density parameter to both conversions when they refer to the
same instrument. The argument may be omitted.

```proteus
{#instrument = (shared-scale({1/4 1/6}))}
{#tick-gap(n) = (reading-difference(
    (.affine (tick-at(instrument,%n,1/4)) 2 0),
    (.affine (tick-at(instrument,%n,1/6)) 3 0)))}
tick-gap()
```

The result is exactly 0. For every admitted density N = 12m, twice the
quarter-turn tick and three times the sixth-turn tick both equal 6m.
`tick-gap(18)` rejects because a quarter turn would fall between ticks.
Two instruments with the same divisibility requirement can still have
different densities. Taking 12 for the first and 24 for the second gives
2 × 3 − 3 × 4 = −6. Use distinct parameters for that case.

## Store a logical state in a wider slot

```proteus
padded-state(13,256,12)
whole-state(13,*256+12)
whole-state(13,*256+13)
```

The first query produces `*256+12`. The second recovers state 12 in an
extent of 13. The third rejects. This encoding places logical states 0
through 12 at the same unsigned codes and reserves codes 13 through 255.
A 64-bit unsigned slot uses storage extent 18446744073709551616. The
arguments count states, so use 256 for one byte. An undersized slot, a
fractional state, or an out-of-range state rejects.

The encoding uses `++` to append a zero-valued summand of extent
`storage − states + 1`. Structural sum combines extents as
`a + b − 1` and adds the selected states. Decode before interpreting a
code as a proportion. For state 12 the logical offset fraction is 12/13,
while the raw byte's offset fraction is 12/256. If a device treats its
first and last marks as the endpoints of full travel, its calibration
uses 12 equal gaps between the 13 marks. These definitions specify the
numeric code. Byte order and physical layout belong to the storage interface.

## Record what a measuring device can distinguish

For an instrument with 1024 equal bins across [0,1), store the whole code
and use its cell as the assertion about the underlying rational coordinate.

```proteus
sample-code(1024,1025/2048)
sample-cell(1024,512) == 1025/2048
sample-cell(1024,512) == 513/1024
```

The encoder returns `*1024+512`. Code 512 admits every rational in
[1/2, 513/1024). The last query rejects because 513/1024 is the first
coordinate of cell 513. The upper end 1 is outside this encoder. A device
with 1024 *marks* including both ends of [0,1] has 1023 gaps instead.
Its nominal mark k is k/1023. Specify how it rounds between marks and
how it treats the two ends. A device's resolution can be known while
the density of the modeled coordinate stays unknown.

Use the reporting convention and unit for each dimension of a room.
With feet as the common unit and readings rounded to the nearest stated
quantum, the underlying dimensions have these bounds.

| Reported (ft) | Quantum (ft) | Kernel model | Allowed dimension (ft) |
| --- | --- | --- | --- |
| 10 | 1 | `rounded-reading(10,1)` | [9.5, 10.5) |
| 12 | 1 | `rounded-reading(12,1)` | [11.5, 12.5) |
| 10.3 | 0.1 | `rounded-reading(10.3,0.1)` | [10.25, 10.35) |
| 11.98 | 0.01 | `rounded-reading(11.98,0.01)` | [11.975, 11.985) |

The half-open bins assign midpoint ties to the larger reported value.
Ordinary decimal literals are exact rationals. Supply the quantum from
the measurement procedure, even when trailing zeros disappear in printed
output. Use `reading-bin(lower,width)` for an instrument that reports
a lower bin edge, or `reading-with-error(value,radius)` for an explicit
inclusive absolute error bound. For example, `reading-with-error(10,1/2)`
admits 10.5. Resolution alone supplies no bound on calibration error.

Pass one reading twice through the same parameter to express that both
uses refer to the same observation. Its difference from itself is exactly
zero. Two independent measurements both reported as 10.3 to the nearest
tenth can differ by any rational strictly between −0.1 and 0.1.
Asserting a difference of 1/100 remains partial until the readings are
known. Readings of 10.30 and 10.29 witness it. A difference of 1/10 rejects.
Use `reading-difference(x,y)` to compare numeric coordinates of named
readings. For a T-list, attach an observed cell to a sample of the
represented motion and retain the segment's own coordinate and time scale.

For the quarter-turn `motion` segment above, these queries connect the
instrument reading directly to the modeled transition.

```proteus
sample-code(1024,sample-turn(motion@[1],1/2))
sample-cell(1024,128) ==: sample-turn(motion@[1],1/2)
```

Halfway through the segment the coordinate is 1/8 turn. The first query
reports code 128. The second accepts that prediction against the observed
cell. Substituting code 129 rejects the prediction.
