# Historical time foundation

`public/History/Time.pr` supplies the first temporal vocabulary for the World
skeleton. It is ordinary Proteus knowledge and loads independently. It uses the
existing exact rational, closed-range, affine, and positive-whole operations also
used in `public/KernelKB.pr`; it adds no engine operations.

## Coordinate convention

The origin is the beginning of **astronomical year 0**, the year conventionally
labelled 1 BCE or 1 BC. Integer coordinates name the beginnings of numbered
astronomical years. Year 1 is 1 CE / AD 1. Year -1 is 2 BCE / 2 BC. The stable
named instant `%History-Origin` has coordinate 0.

Rational coordinates permit finer descriptions without requiring a fixed tick
grid. At this stage they are positions on this documented year coordinate, not
an implementation of civil dates. No calendar reform, time zone, leap-day rule,
or conversion to seconds is asserted. In particular, subtracting two calendar
year coordinates does not silently supply an exact number of SI seconds.

| Operation | Meaning | Example |
| --- | --- | --- |
| `history-from-ce(n)` / `history-from-ad(n)` | Positive whole CE/AD year to astronomical year | 2026 → 2026 |
| `history-from-bce(n)` / `history-from-bc(n)` | Positive whole BCE/BC year to astronomical year, `1 - n` | 1 → 0; 44 → -43 |
| `history-to-ce(y)` / `history-to-ad(y)` | Positive astronomical whole year to CE/AD number | 2026 → 2026 |
| `history-to-bce(y)` / `history-to-bc(y)` | Nonpositive astronomical whole year to BCE/BC number, `1 - y` | 0 → 1; -43 → 44 |
| `history-years-before(epoch,age)` | Subtract a nonnegative age from an explicitly supplied epoch | `(2000,11700)` → -9700 |

Era conversions reject year zero in BCE/BC or CE/AD notation, fractional year
labels, and attempts to render a year in the wrong era. Unknown inputs stay
unresolved. Age conversion requires compatible year units; it never substitutes
the date on which a query runs. Its numerical result is a coordinate conversion,
not a claim about the physical timing of a particular historical event.

## An uncertain date is different from an occupied span

`history-date(lo,hi)` describes **one instant** whose coordinate lies in the
inclusive range `[lo,hi]`. `history-about(center,radius)` supplies symmetric
inclusive bounds. A negative radius rejects. The interval's width measures
uncertainty about that instant; it is not how long an event lasted.

```proteus
history-date(1800,1850) == 1850
history-date(1800,1850) = history-date(1850,1900)
history-about(1800,2)
```

The first query admits the endpoint. The second conjunction establishes 1850
because it is the only shared admissible date. The third leaves the date within
1798 through 1802. Unknown bounds remain unresolved. A literal numeral is exact;
its display precision does not manufacture an error bound.

`history-span(lo,hi)` records an **occupied interval**, with separate
`history-start` and `history-end` fields. Its convention is `[start,end)`.
`history-contains(span,t)` checks actual membership, including the start and
excluding the end. It returns the admitted coordinate, not a Boolean flag.

```proteus
history-contains(history-span(1800,1900),1800)
history-contains(history-span(1800,1900),1899.5)
history-contains(history-span(1800,1900),1900)
history-duration(history-span(1800,1900))
```

The first two membership checks admit their coordinate; the third rejects.
The duration is 100 year-coordinate units. Membership uses the same half-open
numeric-domain construction as the kernel's `reading-bin`, so the endpoint rule
is executable rather than merely a label in a record.

Coincident endpoints describe an empty interval with zero duration. Use
`history-date(t,t)` or `history-instant:{history-time:t}` for an instant.
Reversed endpoints reject duration and membership checks. Merely storing a
`history-span` record does not eagerly validate every possible later query.

Endpoints may themselves have uncertain date descriptions. Start uncertainty,
end uncertainty, and duration remain different relationships; the engine can
leave their combined arithmetic partial. Do not substitute the width of a date
estimate for duration or claim a general inverse solver. A `history-duration`
query checks that a resolved difference is nonnegative. No duration is invented
for an unknown endpoint.

## Named periods are individuals

The following are actual named `history-period` instances, not reusable
templates that construct a fresh period on every reference:

| Binding | Extent | Label |
| --- | --- | --- |
| `%History-Year-Zero` | `[0,1)` | astronomical year 0; aliases 1 BCE and 1 BC |
| `%History-1800s` | `[1800,1900)` | 1800s |
| `%History-20th-Century` | `[1901,2001)` | 20th century |
| `%History-1980s` | `[1980,1990)` | 1980s |

For example, `%History-20th-Century.history-span.history-end` is 2001.
The year 2000 is inside that century. The 1800s are deliberately distinct from
the nineteenth century: the latter would run from 1801 to the beginning of 1901.

`history-label` and `history-aliases` are ordinary text descriptions. The alias
`"'80s"` is recorded on the 1980s as one familiar usage. It does not implement a
global natural-language resolver or declare that this spelling can only mean
the 1980s. Cultural and conversational interpretation can be added later.

## Independent chronological order

`history-before(earlier,later)` records an asserted relation between the supplied
referents. Each role contains one reference: `.history-earlier@[1]` selects the
earlier referent and `.history-later@[1]` the later one. A known order can therefore
remain represented while the two date estimates overlap.

This assertion records knowledge supplied by the model; it does not infer order
from overlapping numeric ranges, turn precedence into causation, or implement
automatic transitive closure. The present record also does not automatically
push an inequality into the dates of arbitrary referenced objects. Such
relationships can be made more specific as the event vocabulary develops.

## Boundary with Proteus temporal support

A numeric date, a period record, and a Proteus T-list's identity-bearing support
are distinct. The year-zero coordinate is established here. These declarations
do **not** claim to root every history on that coordinate or align an Earth's
subhistory with a Solar-System state. `.begin` and `.end` on an actual temporal
support must not be mistaken for the numeric `history-start` and `history-end`
fields merely because they describe boundaries.

General cross-history rooting and span correspondence remain engine limitations
documented by the existing astronomy diagnostics. This stage supplies usable
data relationships without replacing an unsupported temporal proof with equal
list indices or equal date labels.

## Validation

Run the focused fixture from the sibling Proteus build directory:

```sh
./TestProteus -T 3 -t ../../World/tests/history-time.tst:
```

The fixture covers the year-zero era boundary, invalid year labels, unknown
dates, conjunctive estimates, half-open interval boundaries, duration, explicit
epochs, named periods, and independent ordering. The 33 cases passed against a
freshly regenerated Proteus executable from commit
`81910ac9eef33448dd9dc31beec295ca95122bc2`, with Time.pr loaded in isolation.
Read the printed failure count; the inherited test harness may exit zero even
when a case fails. These checks verify this vocabulary, not general T-support
rooting or the complete application bootstrap.
