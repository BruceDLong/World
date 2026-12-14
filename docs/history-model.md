# Stage 1 history model

Stage 1 supplies a small, extensible knowledge model for Earth history: persistent
entities, dated events and relationships, locations, and collections of known
records. The arbitrary orientations from the completed traversal probe are
removed. The five seed events establish the interfaces; they
are not a complete geological or biological history. The broader content plan is
in [history-stages.md](history-stages.md).

## Source organization

| Source | Responsibility |
| --- | --- |
| [Time.pr](../public/History/Time.pr) | Historical coordinates, uncertain dates, occupied spans, calendar-era labels, explicit ordering records |
| [Foundation.pr](../public/History/Foundation.pr) | Entity identities, events, participants, changes, relationships, catalogs, estimate metadata |
| [Places.pr](../public/History/Places.pr) | Places, body-fixed coordinate frames, positions and geographic configurations |
| [Space.pr](../public/Nature/Space/Space.pr) and [Sol.pr](../public/Nature/Space/Sol.pr) | Astronomy vocabulary and named Solar System individuals |
| [Earth/History.pr](../public/Nature/Earth/History.pr) | Five initial events, modern geographic names and qualitative rotation facts |
| [PublicKB.pr](../public/PublicKB.pr) | Public individuals and catalogs reached from the World context |

Development references remain in the [research ledger](history-research-ledger.md).
There is no runtime ontology of publications, researchers or source credibility
in this stage. Life, including humans and persons, is stage 2; civilizations are
stage 3; academic fields and credit are stage 4.

## Identity and descriptions

`#Earth` binds one constructed planet; `%Earth` selects that individual. A dated
relationship or location describes it without replacing it or inventing a new
Earth. No fixed number of physical states or constant orientation is implied.
For example:

```proteus
%Earth.history-label
%Earth.entity-kind
%Earth-Orbits-Sun.history-time
%Earth-Orbits-Sun.relation-object@[1].history-label
```

The expected readings are `Earth`, `planet`, `2026`, and `Sun`, respectively.
The orbit assertion has a fixed modern reference date; its presence does not
assert an eternal, unchanged orbit.

Reference roles use **closed singleton lists**. The `@[1]` selects the referenced
individual; it is not a time index:

```proteus
relation-subject:{%Earth}
relation-object:{%Sun}
change-subject:{%Earth}
```

`participant`, `frame-body`, `surface-body`, and `location-frame` use the same
convention. Focused runtime probes verified that checked facts established
through these direct reference wrappers remain visible through the original
individual. Matching values alone are not the identity criterion.

Names are case-insensitive. A reusable model and an individual must have distinct
spellings: the model `cosmos` and individual `%Universe` avoid a `universe`/
`Universe` collision.

The minimum event template requires its label; participant collections are optional
fields. The minimum geographic configuration requires label and time; its region
collection is optional. This permits partially known, open collections without
making the identity depend on proving a closed collection endpoint.

Nested estimates and spans have concrete bindings, such as
`%Earth-Formation-Estimate` and `%Holocene-Span`. Event changes also have named
identities. These are actual descriptive parts that can later receive research
attribution. Their names make current field selection reliable and avoid treating
an anonymous compound description as a completed instance.

## Catalog order

Catalog indices are **presentation order**, not chronology, causation, or the
simultaneous population of every historical state. Catalogs have no `T` marker.
Their open continuation permits additional known records.

```proteus
#known-events = {history-event| ...}
#Example-Catalog = known-events:{%Pangaea-Breakup %Earth-Formation ...}
```

An event's own date can precede, overlap or follow its neighbor's date, or remain
unknown. `history-before(a,b)` records independently supplied ordering through
`history-earlier` and `history-later` singleton references. It does not run a
transitive-order or causal solver.

The event listSpec is significant. Merely using `{...}` for its model, or using
comma-separated repeated event records, reaches unsupported nominal or unordered
matching paths in the current engine. The typed presentation sequence passed
tests with 64 independent events, reversed display order, overlapping dates,
unknown dates, and shared references.

## Dates, estimates and duration

Historical coordinates use astronomical year numbering: **0 is 1 BCE**, **1 is
1 CE**, and 2 BCE maps to -1. BCE/CE conversion functions accept positive whole
era-labelled years. These coordinates do not implement civil calendars, calendar
reforms, time zones, or conversion to seconds. See [history-time.md](history-time.md).

Three representations have different meanings:

- `history-date(lo,hi)` is one uncertain instant in a closed interval. Both
  endpoints are allowed; its width describes uncertainty, not event duration.
- `history-estimate` retains an approximate center, display resolution and note.
  A rounded center does not manufacture hard bounds or an exact date.
- `history-span(lo,hi)` is an occupied interval `[lo,hi)`. Its end is excluded;
  duration is the nonnegative difference. Unknown endpoints stay unknown.

Compatible date assertions can narrow existing knowledge:

```proteus
(%Earth-Formation.history-time) == -4540000000
%Moon-Formation.history-time
%Moon-Formation.history-estimate.estimate-center
```

The Earth query supplies a date within the seed's working envelope. Moon
formation retains an unknown admissible date despite its approximate estimate.
Parenthesize a projected date before applying a numerical identity. Such
identities establish constraints; use separate fresh test contexts when checking
alternative dates that should not all hold together.

Geological ages in this seed explicitly name **year 2000 CE** as their reference
epoch. `history-years-before(epoch,age)` computes `epoch - age` using compatible
year units. Loading a file in a later year does not move its events. The Holocene
seed uses its published before-2000 convention; this policy must not silently
reinterpret conventional radiocarbon BP or another source's epoch.

## Locations and changing geography

A geographic identity, its position, and a dated geographic configuration are
separate records. Construct a position directly so body and frame references
remain explicit:

```proteus
#Example-Position = surface-position:{
    surface-body:{%Earth},
    location-frame:{%Earth-Geographic-Frame},
    latitude:(valid-latitude(40)),
    longitude:(normalized-longitude(190))
}
%Example-Position.surface-body@[1].history-label
%Example-Position.latitude
%Example-Position.longitude
```

These read Earth, 40 degrees and -170 degrees. Latitude is restricted to
[-90,90]; longitude wraps to [-180,180). Numeric tests use `<READINGS>` where
compressed printing retains sized-number notation. The frame names Greenwich
longitude but does not yet specify a survey datum.

The parameterized compound point constructor is deliberately not used: direct
records with scalar coordinate helpers passed identity-propagation tests that
the compound convenience form did not. There are no geographic polygons,
coastline meshes, plate reconstructions or automatic region-containment queries.

## Initial content

| Event | Representation |
| --- | --- |
| Earth formation | Approximate 4.54-billion-year age; explicit working uncertainty envelope, not accretion duration |
| Moon formation | Rounded estimate near 4.5 billion years; exact date and admissible bounds unspecified |
| Pangaea assembly | Coarse estimate near 300 million years; separate change description |
| Pangaea breakup | Coarse estimate near 200 million years; independently asserted ordering after assembly |
| Holocene beginning | 11,700 years before 2000 CE, with the stated 99-year counting-error bound |

Modern geography names seven continents and five regions of the connected global
ocean under an explicit naming convention and reference year 2026. Those names
are not projected unchanged into deep time. Rotation and day/night are qualitative
relationships; the spin trend describes long-term tidal slowing without a
constant rate or a claim that Earth's solar orbit simply slowed.

## Validation and limits

No Proteus engine source or built-ins were changed. The fresh verification
runtime uses Proteus `81910ac9` and CodeDog `f848e0c6`. Time checks pass **33/33**.
Existing model regressions pass **49/49 analog** and **23/23 closed-rational**
cases. Measurement checks are **49/51**, retaining the same two failures reproduced
against World base `d6b7b16`; they are not hidden by changed expectations.

The final run of `python3 tests/check_history.py` passes **9/9 actual-source
parser cases and 74/74 runtime cases**: 33 time cases and 41 integrated-model
cases. Coverage includes the actual PublicKB bootstrap, the full Universe →
galaxy → system → Earth path, event estimates and changes, unknown dates and
period endings, shared references, rejected contradictions, and 64 independent
events stored in reverse presentation order. This is a functional acceptance
sample, not a large-dataset performance benchmark.

The regression exceptions are `observation/sameReading` (the expected cancellation
of an uncertain reading remains unresolved) and `observation/unknownTick` (the
status differs from its expected partial result). Both reproduce on the complete
pre-change World public tree with the same runtime; their expectations were not
changed.

The runner checks exit status and printed totals because this executable can
exit zero despite reported failures. Numeric `<READINGS>` assertions require
complete results; intended unknowns and rejections have explicit markers. Ordinary
text assertions compare rendered text without a separate completeness-status
check. No live viewer deployment or rendered geography is certified by this run.

Historical coordinate agreement does not align independent Proteus T-supports.
There is no automatic event ordering, causal inference, orbital simulation or
geological evolution solver. These are extensible, queryable descriptions whose
unknown details remain unknown.
