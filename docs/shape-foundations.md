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
