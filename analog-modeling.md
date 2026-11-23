# Modeling rational coordinates and T-lists

Use a coordinate to say where something is, a signed displacement to say
how far it moves, and a whole tick to name a position on a chosen grid.
Unless a section names another model, its examples use the [public kernel](public/KernelKB.pr).

## Declare a rational coordinate

Use `rat` for an unrestricted rational, `proportion` for [0,1], and
`rat-closed(lo,hi)` for any ordered, inclusive rational bounds. Name a
bounded type once and use it to check readings in the model.

```proteus
{#travel-degrees = (rat-closed(0,360))}
rat:1/3
proportion:1
travel-degrees:360
travel-degrees:361
```

The first three readings succeed. The last rejects. The kernel defines
`#rat = *_+_` and `#rat-closed(lo,hi) = ..(%lo %hi)`. The built-in `proportion` uses `rat-closed(0,1)`. The endpoints
bound the reading while both the underlying size and the subdivision
density can stay unknown. `reel` is the existing compatibility name for `rat`.
Bounds may be signed or fractional. Equal endpoints select the sole
coordinate, reversed endpoints reject, and an unknown endpoint stays
unresolved. Intersecting `..(0 1) = ..(1 2)` selects their shared point 1.

## Read a state, a relative position, or a displacement

The expression determines the interpretation. In a sized number the term
after `+` is a reading in the infon's own units. A fraction of a turn
acquires a tick index when the model explicitly converts it on a grid.

| Expression | Interpretation | Result |
| --- | --- | --- |
| `*8+_ = 1/2` | Native reading in an extent of 8 | `*8+1/2` |
| `whole-state(8,1/2)` | Require a whole ordinal from 0 through 7 | Rejected |
| `tick-at(shared-scale({}),8,1/2)` | Locate half a turn on eight equal subdivisions | Tick 4 |
| `turn-at-tick(shared-scale({}),8,4)` | Convert tick 4 back to turns | 1/2 turn |
| `tick-at(shared-scale({}),4,1/8)` | Locate one eighth of a turn on four subdivisions | Rejected |

For the same reason, `*1+1/4` has extent one and a rational reading
of 1/4. The only whole state of a one-state grid is 0. To model 50 percent
of travel, supply `1/2` as the relative position. To select a whole state
in a stored code, use `whole-state`.

At the expression level, `**(*8+4 /8+0)` scales both the extent and the
reading by 1/8 and gives `*1+0.5`. The reciprocal radix `/8+0` can also
use a computed positive divisor. A signed displacement uses the native
units of its receiver. In `**(*12+8 -(*10+3))`, subtracting 3 from 8
gives `*12+5`. In `*12-(*10+3)`, the receiver reads −3 from its end
and gives `*12+9`.

Fractions and finite decimal literals are exact. A computed third can be
checked with `1/3 = **(1 /3+0)`. Comparison with `0.333333333333`
rejects. For exact fraction output from CodeDog, copy the `FlexNum`, set
the copy's `decPlaces` to `-1`, and call `stringify()`. This is a printer
setting. Measurement resolution belongs in the model.

## Leave the grid density unknown

```proteus
{#instrument = (shared-scale({1/4 1/6}))}
instrument.multiple-of
tick-coefficient(instrument,1/4)
tick-coefficient(instrument,1/6)
scale-density(instrument,24)
turn-degrees(1/4)
```

For a scale with factor D and a reading r, `tick-coefficient` gives D×r
when that is a whole tick. Refine the scale first if r needs a finer
denominator. At any compatible N, `tick-at` gives N×r and `turn-at-tick`
recovers r as k/N.

Here the readings constrain N to 12m for any positive integer m. Their ticks
are 3m and 2m, respectively. At density 24 they are 6 and 4, and
`scale-width(instrument,24)` gives the tick spacing 1/24 turn.
`scale-density(instrument)` stays partial. The conversion of a quarter
turn to 90 degrees is exact at every compatible density.

`shared-scale` takes the least common multiple of the readings' reduced
denominators. An empty observation list gives factor 1. For a new reading,
pass `refine-scale(instrument,1/8)` forward. It returns a scale with
factor 24. Building a scale visits the supplied observations once. Refining
it needs only the previous factor and the new reading.
`subdivision-count(n)` checks a positive whole count whenever a count is
supplied. Keep independent instruments on separate density parameters.

## Choose the endpoint rule

| Reading | Kernel expression | Result |
| --- | --- | --- |
| Full travel of a linear control | `proportion:1` | 1 |
| Linear position past full travel | `proportion:9/8` | Rejected |
| Full revolution | `cyclic-coordinate(360,360)` | 0 degrees |
| Quarter turn backward from zero | `cyclic-coordinate(-1/4,1)` | 3/4 turn |
| Whole tick 4 on an eight-division grid | `turn-at-tick(shared-scale({}),8,4)` | 1/2 turn |

On a closed grid the endpoints are ticks 0 and N, giving N+1 positions.
The last step from (N−1)/N to 1 has the same width as the first.

For a half-open phase on N ticks, use indices 0 through N−1. The Proteus
reference model `Resources/scaledPhase.pr` supplies `phase-reading(turn)`,
`scaled-phase(n,k)`, `tick-width(n)` and `phase-tick(n,turn)` for that
convention. With that file loaded, `phase-tick(4,1/2)` gives `*4+2`
and `phase-tick(4,1)` rejects. The kernel's closed-grid
`turn-at-tick(shared-scale({}),4,4)` gives 1.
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
do not require new list members or a subdivision count. For a segment
starting at time t₀ with positive duration d, use local progress
(t − t₀)/d. Select the segment before sampling. Progress outside [0,1]
rejects. When motion crosses a turn boundary, carry the unwrapped endpoint
into the next segment and wrap only for an orientation query. For example,
a motion from 7/8 turn with span 1/4 ends at 9/8 turns, with orientation 1/8.

## Compare ticks without choosing a density

Pass the same density parameter to both conversions when they refer to the
same instrument. Using `instrument` defined above, the argument may be
omitted.

```proteus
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

For a positive whole count N, `sample-code(N,x)` returns code
k = floor(Nx). Code k asserts `k/N ≤ x < (k+1)/N`, with 0 ≤ k < N.
For negative values the same floor rule applies. For example,
`floor-value(-1/4)` gives −1.
The encoder returns `*1024+512` in this example. Code 512 admits every rational in
[1/2, 513/1024). The last query rejects because 513/1024 is the first
coordinate of cell 513. The upper end 1 is outside this encoder. A device
with 1024 *marks* including both ends of [0,1] has 1023 gaps instead.
Its nominal mark k is k/1023. Specify how it rounds between marks and
how it treats the two ends. A device's resolution can be known while
the density of the modeled coordinate stays unknown.

To store the same 1024-code sample in a 16-bit word, apply the two
operations in order. On reading the word back, check its logical code
before interpreting the observation.

```proteus
padded-state(1024,65536,sample-code(1024,1025/2048))
sample-cell(1024,whole-state(1024,*65536+512)) == 1025/2048
```

The first query stores `*65536+512`. The second accepts the original
coordinate in cell 512. Widening storage preserves the width of that cell.

## Report rounded dimensions and absolute error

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
admits 10.5. Both a bin width and a rounding quantum must be positive.
An error radius can be zero for an exact reading. A negative radius rejects.
Resolution alone supplies no bound on calibration error.

## Interpret a result from uncertain readings

`reading-difference(x,y)` computes x − y in the readings' common unit.
To refer twice to one observation, bind it once and reuse that parameter.
Two separate calls to `rounded-reading` can describe independent observations.

```proteus
{#same-reading(x) = (reading-difference(%x,%x))}
same-reading(rounded-reading(10.3,0.1))
reading-difference(rounded-reading(10.3,0.1),rounded-reading(10.3,0.1)) = 1/100
reading-difference(rounded-reading(10.3,0.1),rounded-reading(10.3,0.1)) = 1/10
```

The first query is **exactly 0** for every admitted reading. The second
is **partial**. A difference of 1/100 is possible (10.30 and 10.29 feet),
and other pairs give different answers. The third is **rejected**.
The difference lies strictly between −1/10 and 1/10 because each upper
rounding boundary is open. If both observations include their extreme
values, as with a closed error bound, the extreme differences are attainable.

`(.affine x a b)` computes a×x+b. A known scale factor preserves linear
relationships, including cancellations of a repeated reading. With two
unknown factors, `(.affine _ _ 0)` stays partial. The room dimensions
alone therefore do not establish an exact area.

## Check a T-list prediction against a sample

For the quarter-turn `motion` segment above, these queries connect the
instrument reading directly to the modeled transition.

```proteus
sample-code(1024,sample-turn(motion@[1],1/2))
sample-cell(1024,128) ==: sample-turn(motion@[1],1/2)
```

Halfway through the segment the coordinate is 1/8 turn. The first query
reports code 128. In this scalar check, `==:` lets the observed cell
and the named prediction contribute their numeric readings across different
types and sizes. The cell accepts 1/8. Substituting code 129 rejects the prediction.

## Source and executable examples

The kernel builds scales with `(.common-denominator readings)`, validates
counts with `(.positive-multiple n factor)`, converts coordinates with
`(.affine x a b)`, and wraps them with `(.mod x period)` for a positive
period. A dot directly after the opening parenthesis selects one of these
numeric operations. Use ordinary named calls to invoke the kernel definitions.

The regression fixtures contain the declarations, queries and expected
results for each technique. Run these commands from `Proteus/LocalBuild`
in the sibling checkout layout.

```sh
./TestProteus -T 3 -t ../../World/tests/closed-rationals.tst:
./TestProteus -T 3 -t ../../World/tests/analog-scales.tst:
./TestProteus -T 3 -t ../../World/tests/measurement-model.tst:
./TestProteus -T 3 -t scaledPhaseTests.tst:
./TestProteus -T 3 -t linearReadingTests.tst:
```

Check the printed failure count. The World fixtures cover [closed rational
types](tests/closed-rationals.tst), [shared grids and T-list
sampling](tests/analog-scales.tst), and [padding and measurement
precision](tests/measurement-model.tst).
