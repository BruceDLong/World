# Shape experiments: sections, deformation, and precision

This is an exploratory follow-on to the merged physical foundations PR. No kernel, engine or renderer changes. Load [deformable-tube.pr](../examples/physical/deformable-tube.pr) over the physical foundations kernel.

## Separate material addresses from geometry

A section contains a rigid local frame and a profile. The first profile is an annulus with ordered {inner-radius outer-radius}. A point in the material has a section address, a through-thickness proportion, and a unit direction pair in its local X,Z plane. The supplied profile has 0 < inner < outer. Frames must be proper rigid frames. These are input premises; the constructor does not independently prove them.

```proteus
annulus-address(1/2,{3/5 4/5})
annulus-section-member({3/4 1},{3/5 0 4/5})
annulus-section-member({3/4 1},{0 0 0})
```

The first two accept; the last rejects (the point is in the hole). A nonunit direction and a point outside the section plane also reject in the respective checks. Use the same material address in two sections to establish correspondence even when their radii differ. This parameterization does not itself establish actual microscopic identity, topology changes, or material conservation. No need to enumerate every point in a section.

## A prescribed bend

The two straight section centers are (0,0,0) and (0,10,0), with inner radius 3/4 and outer radius 1. For the bent pair, choose circular centerline radius 13 and endpoint phase (119/169,120/169), with half-angle pair (12/13,5/13). Section frames remain orthonormal and the annular profiles stay unchanged. The bent centers are (0,0,0) and (50/13,120/13,0).

```proteus
sweep-span-squared(bent-sections@[1],bent-sections@[2],1,{1 0})
sweep-span-squared(bent-sections@[1],bent-sections@[2],1,{-1 0})
```

The squared chord lengths are 14400/169 and 19600/169, respectively: inner side 120/13 and outer side 140/13, versus straight lengths 10. The neutral centerline chord is still 10. The chord comparison is a discrete geometric deformation reading, not exact continuum strain: the bent arc length exceeds its chord. For an ideal circular arc, the outer/inner fiber lengths relative to the neutral arc are 14/13 and 12/13. Neither the deformation nor its elastic/plastic response is inferred from applied force.

## Describe a shape at bounded precision

Existing measurement models distinguish exact rational literals, rounded readings and absolute error (see [analog-modeling.md](../analog-modeling.md)). A nominal spherical surface of radius R with permitted radial deviation e has squared radial bounds [(R-e)^2,(R+e)^2] for R>=e>=0.

```proteus
sphere-surface-sample({0 0 0},{0 100.6 0},100,1)
sphere-surface-sample({0 0 0},{0 100.6 0},100,1/10)
```

The first accepts; the second rejects. Both refer to the same sample, not two different objects. This is a geometric tolerance, not printing precision. The test establishes compatibility of one surface sample; a full solid description also needs interior/exterior coverage constraints. For an Earth-like object, a coarse sphere could be refined by an ellipsoid and local terrain, without losing the original compatible description. Shape tolerance, measurement uncertainty and rendering approximation error should remain distinct even when represented with the same range vocabulary.

## Let precision guide geometric refinement

The section sample model maps a local annular address into space. A linear loft interpolates corresponding points between two sections. For the prescribed constant-profile circular bend, each fixed address follows a circular arc in its plane of constant Z. For the outermost generator radius 14, the full chord has a maximum radial sagitta 14*(1-12/13)=14/13. Test the midpoint against the radial shell centered at (13,0,0):

```proteus
sphere-surface-sample({13 0 0},
    loft-sample(bent-sections@[1],bent-sections@[2],1/2,1,{-1 0}),14,11/10)
```

Accepts; tolerance 1/10 rejects. Inserting the exact half-angle frame reduces the maximum outer chord sagitta to 14*(1-5/sqrt(26)), about 0.272. For the first half-span the midpoint squared radial distance is 2450/13: tolerance 3/10 accepts; 1/10 rejects. The second half has the same angle. This bound is specific to this circular bend with constant profile, not a general error estimate for arbitrary interpolation or material correspondence. No automatic subdivision or renderer implementation yet.

## Verification and next questions

CLIP 0.11, engine 0.8 (Dec 2 08:24:33 build) accepted the combined model over the earlier private physical-foundations kernel snapshot. Tested exact and tolerant sphere samples, annular membership and address checks, straight and bent chords, midpoint lofts, variable-radius section samples, and the half-span refinement. The combined source was reloaded and representative cases repeated before commit. Full checkout bootstrap and renderer integration have not been tested.

Next establish an address-space description of arbitrary profiles (including irregular boundaries), shared material correspondence when sections refine or deform, and how to constrain local geometry through elastic energy and history. Do not require a universal fixed spatial grid, and do not conflate a geometric discretization with a material's microscopic constituents.


## Generalize the cross section: occupied intervals and strips

[section-regions.pr](../examples/physical/section-regions.pr) extends deformable-tube.pr. Load in that order over the physical foundations kernel. Instead of a count of equal-sized cells in a row, use a finite collection of occupied closed intervals. Different rows can contain different numbers of intervals; unoccupied gaps can represent holes or disconnected components. The first construction uses linear strip patches, not a universal lattice.

A strip has the ordered layout {z0 z1 {left0 right0} {left1 right1}}, with z0<z1 and left<=right at both ends (supplied premises). The planar point is {x 0 z}. For example:

```proteus
strip-row({0 2 {-3 -1} {-2 -1/2}},1/2)
strip-point({0 2 {-3 -1} {-2 -1/2}},1/2,1/2)
```

The row is {1 -5/2 -3/4}; its center is {-13/8 0 1}. The first argument after the strip is longitudinal progress t, the second transverse progress u. Both are in [0,1]. The coordinates of the two endpoints can differ in every row. The representation covers polygonal regions using sufficiently many strips with nonoverlapping interiors; curved boundaries need interpolation other than linear or a tolerance-controlled approximation. At changes of row topology, split into patches explicitly.

The example perforated-profile is a union of four patches (bottom, left, right, top). At z=1, the intervals are [-5/2,-3/4] and [3/4,5/2]. A finite scalar alternative domain retains both possible x ranges:

```proteus
*_+[ (strip-x-range(hole-left,1)) (strip-x-range(hole-right,1)) ] ==: -2
*_+[ (strip-x-range(hole-left,1)) (strip-x-range(hole-right,1)) ] ==: 2
*_+[ (strip-x-range(hole-left,1)) (strip-x-range(hole-right,1)) ] ==: 0
```

The first two accept; the third rejects. Brackets without the *_+ prefix select the last member, not a union. The profile-member-at query with an established patch index checks membership in that patch. For a known point an exhaustive enumeration of all patches would certify membership/nonmembership in the finite union. On the tested build, an unknown alternative patch index remains partial; putting parameter-dependent alternatives directly into a helper yielded "Parameter 'z' has no application scope" (a limitation observed, not a root-cause diagnosis), and alternative input using <~ was unsupported or errored. No generic existential region-membership solver is claimed. For a known z but unknown x, strip-member was partial. Do not treat unsupported or partial cases as proof of absence.

perforated-area returns exactly 15 from the trapezoid areas (5 + 7/2 + 7/2 + 3); this summation assumes disjoint interiors. Shared edges have zero area.

### Use precision to describe occupied and possibly occupied material

For a row with nominal left and right edges l and r, suppose each actual edge is independently within an absolute horizontal error e of its nominal coordinate. Keep the row's z and interval topology fixed. The certain interval is [l+e,r-e] when the width is at least 2e; the possible interval is [l-e,r+e]. If the certain interval is empty, the current helper is not applicable. These are horizontal bounds, not a general Euclidean offset of a surface.

```proteus
strip-certain-range(hole-left,1,1/4) ==: -2
strip-possible-range(hole-left,1,1/4) ==: -3/5
strip-certain-range(hole-left,1,1/4) ==: -3/5
strip-possible-range(hole-left,1,1/10) ==: -3/5
```

The first two accept; the last two reject. The third is not a proof of absence, only failure to belong to the guaranteed core. The fourth excludes that point from the admissible left strip at the finer tolerance. Combining bounds across a profile requires preserving gaps, and checking every relevant patch. Distinguish uncertainty about a boundary from a known precise irregular boundary whose coarse description is valid.

### Correspondence through deformation and refinement

A strip address is a patch identity together with (t,u), not a world coordinate. strip-loft maps the same supplied parameters through the two local section frames and interpolates between their spatial points. It works with differing strip widths and heights. This is a chosen correspondence, not inferred microscopic identity, and a generally valid sweep needs nonfolding and compatible boundary/seam constraints. At a topology change, supply an explicit patch correspondence or a material-history event rather than silently pairing row indices.

A geometric refinement can split a strip without changing the represented region:

```proteus
{strip-area(hole-left)
 **(strip-area({0 1 {-3 -1} {-5/2 -3/4}})
    +(strip-area({1 2 {-5/2 -3/4} {-2 -1/2}})))}
{strip-point(hole-left,3/4,1/2)
 strip-point({1 2 {-5/2 -3/4} {-2 -1/2}},1/2,1/2)}
```

The area readings both equal 7/2. The original address (3/4,1/2) and the second half's address (1/2,1/2) both give {-23/16 0 3/2}. A shared geometric address may therefore have two compatible representations, without asserting that extra material was introduced by subdivision. Stable material addresses need an explicit map back to the parent patch.

All the positive and rejection probes above were executed in CLIP 0.11 on the Dec 2 08:24:33 build over the prior private shape model; representative membership, area, precision and loft checks were repeated against the complete section-regions source before commit. No renderer, engine or kernel changes. The next question is how to choose and constrain patch correspondences without assuming a uniform material grid, and how to derive deformation from rest-configuration relationships and energy. A more general region union and precision-refinement routine remain open.
