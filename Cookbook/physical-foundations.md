# Physical modeling cookbook — first draft

These recipes accompany the draft physical foundations in [KernelKB.pr](../public/KernelKB.pr). They use the existing language; there are no proposed engine primitives. The examples are independent queries evaluated with the kernel definitions available. When loading the draft kernel, do not also redefine its models in a query.

## Modeling conventions

- All locations are relative to a specified frame or physical reference. There is no mandatory absolute location or permanent spatial parent.
- Choose an origin for a local model, often `{0 0 0}`. A placement relates that model to an outer reference. Multiple placements are constraints on the same thing, not independent stored facts.
- Preserve the existing renderer-facing `thing`, `location`, `orientation`, `cube`, `tube`, and `cylinder` models during migration. `located-thing` does not require orientation; `oriented-thing` adds it.
- An assembly has constituent identities and relationships that hold in a particular configuration or temporal span. Being assembled, being operational, and being engaged are distinct descriptions. Omitting a relationship does not assert its negation.
- Define connections using references to the actual participants. Do not copy their geometry or readings into unrelated fields.
- Keep motion travel signed and unwrapped. Cyclic phase is a derived characterization.
- The first numeric relations use ordered triples in common units, and explicit basis rows. This is a Cartesian representation, not an axiom selecting a universal geometric algebra. A fixed offset in a common frame alone is not a complete rigid-body attachment.

## C01 — Relative locations and placements

```proteus
physical-offset({0 0 0},{3 4 0})
```

Result: `{3 4 0}`.

```proteus
separation-squared({0 0 0},{3 4 0})
```

Result: 25 in an orthonormal frame. Check a known squared length with `separation-squared({0 0 0},{3 4 0})=25`; replacing 25 with 36 rejects. Do not assume the engine can solve a general unknown square root.

The next example places a point in a translated and rotated local frame. The basis is an ordered list of rows of the transformation, not a list of three Euler angles. A proper orthonormal basis and common length units are supplied as premises, not validated by this model.

```proteus
frame-placement(
    {2 -1 3},
    {{3/5 -4/5 0} {4/5 3/5 0} {0 0 1}},
    {5 0 1},
    {_ _ _}
)
```

The outer location is `{5 3 4}`. Replace the local triple with unknowns and supply that outer location to infer the local triple. Supplying `{5 4 4}` instead with the original local triple rejects. The model returns the two related triples and three zero-valued constraint residuals.

`location-readings(location:{xLoc:1,yLoc:2,zLoc:3})` reads the components of the existing named location record in the prescribed order. It is a read adapter; arbitrary named-field arithmetic and bidirectional adapter composition are not certified.

The same approach can later support changing reference descriptions such as a cube on a TV or in a classroom. Such predicates need not determine an exact point. Their reference, extent, contact or containment constraints and validity spans still need to be modeled. Do not treat the TV as a constituent parent.

## C02 — Shared connection points in a frame

Use three illustrative frame junctions rather than specifying independent poses for every tube. The following triangle is a simplified geometry in a shared frame, not a complete bicycle model or a manufacturable frame.

```proteus
{
    #frame-triangle(a,b,c) = {
        %a %b %c
        fixed-offset(%a,%b,{3 4 0})
        fixed-offset(%b,%c,{3 -4 0})
        fixed-offset(%a,%c,{6 0 0})
    }
    frame-triangle({0 0 0},{_ _ _},{_ _ _})
}
```

The inferred junctions are `{0 0 0} {3 4 0} {6 0 0}`. All three links agree on their shared endpoints. The segment lengths are 5, 5, 6. Replace the final unknown point with `{6 1 0}` and the assembly is rejected.

A tube model should use a segment's two endpoints to characterize its axis and length, then supply diameter and wall thickness. Actual tube geometry, positivity, full rigid attachment, arbitrary rotation, and the renderer bridge remain later work. A disassembled description can retain the inventory but omit particular assembly constraints; an explicit disconnected description must assert more than mere omission.

## C03 — A six-spindle Rubix core

The core's origin is the model origin. Each spindle end is at a fixed offset of one length unit along a signed coordinate axis.

```proteus
{
    #spindle-tips(o,t) = {
        %o %t
        fixed-offset(%o,%t@[1],{1 0 0})
        fixed-offset(%o,%t@[2],{-1 0 0})
        fixed-offset(%o,%t@[3],{0 1 0})
        fixed-offset(%o,%t@[4],{0 -1 0})
        fixed-offset(%o,%t@[5],{0 0 1})
        fixed-offset(%o,%t@[6],{0 0 -1})
    }
    spindle-tips({0 0 0},
        {{_ _ _} {_ _ _} {_ _ _} {_ _ _} {_ _ _} {_ _ _}})
}
```

CLIP infers all six tip locations. A point on the positive-Z center cubie can then be placed after a quarter-turn around its spindle:

```proteus
frame-placement({0 0 1},
    {{0 -1 0} {1 0 0} {0 0 1}},
    {1 0 0},{_ _ _})
```

Its outer location becomes `{0 1 1}`. This is a geometric witness for one rotation, not yet a rotating-joint or collision model. Reuse the existing discrete cube model for legal aligned puzzle states; the physical core must not overwrite it.

Use `sample-turn({start:0 span:1/4},1/2)` for half a quarter-turn (1/8 turn), and `phase-in-turns(9/8)` for the corresponding wrapped phase (1/8). The full travel 9/8 must remain available when revolution count matters. Converting an arbitrary rational turn to a spatial rotation generally requires additional representation or approximation; it is not implemented by the phase model.

## C04 — Compose mechanical relationships

A sprocket is represented here by an ordered pair of tooth count and signed turns. The chain is represented by its travel in tooth pitches. All refer to the same interval. For a fixed, ideally engaged chain transmission, chain travel equals turns times tooth count.

```proteus
{
    #engaged-drive(d) = {
        %d
        travel-coupling(%d@[1]@[2],%d@[3]@[1],%d@[1]@[1])
        travel-coupling(%d@[2]@[2],%d@[3]@[1],%d@[2]@[1])
    }
    engaged-drive({{42 1} {14 _} {_}})
}
```

The component readings become `{{42 1} {14 3} {42}}`. Starting with `{{42 _} {14 3} {_}}` gives the same result. Giving front travel 1 and rear travel 0 rejects.

```proteus
{
    #partial-drive(d) = {
        %d
        travel-coupling(%d@[1]@[2],%d@[3]@[1],%d@[1]@[1])
    }
    partial-drive({{42 1} {14 0} {_}})
}
```

Now rear travel 0 is compatible, and the chain travel is still 42. If rear travel is unknown it remains unknown (partial). This is a description without a rear engagement constraint, not proof of physical disengagement. Structural attachment, alignment, chain routing, freewheel, torque, gearing changes and no-slip conditions are additional descriptions. A verb such as pedaling can constrain the crank's motion; other effects follow only from the applicable relationships.

## C05 — Define a straight tube by its endpoints

In a common orthonormal frame a straight circular tube is determined geometrically by two distinct endpoints, an outside diameter, and a radial wall thickness. A circular cross section does not distinguish roll about the tube's axis; markings and attachments may add that information.

```proteus
tube-geometry(tube-between({0 0 0},{3 4 0},1,1/10))
```

The derived view, omitting model labels, is `{{3/2 2 0} {3 4 0} 25 1 1/10 4/5}`: midpoint, axis displacement, squared length, outside diameter, thickness and bore diameter. A tube from the origin to `{1 1 0}` has squared length 2; the model remains rational without computing a square root or Euler angles. Do not interpret the axis displacement as a unit vector.

```proteus
valid-tube(tube-between({0 0 0},{3 4 0},1,1/10))
```

This checks positive squared length, positive thickness and positive bore diameter using reciprocal witnesses. The constructor alone describes the structure and does not perform these validity checks. Coincident endpoints, zero or negative thickness and thickness at least half the outside diameter reject when checked. Unknown thickness remains partial rather than being treated as zero. These checks are not material or manufacturing constraints.

Use `segment-point({0 0 0},{3 4 0},1/3)` to locate a mounting point one third of the way along the segment: `{1 4/3 0}`. The proportion includes endpoints; a proportion of 5/4 rejects.

### Assemble the frame and the spindle core

See [frame-tubes.pr](../examples/physical/frame-tubes.pr) and [rubix-core-tubes.pr](../examples/physical/rubix-core-tubes.pr). These are executable illustrative models with the kernel loaded. The frame's three tubes refer to the same three junction parameters, while the six spindles share the core origin. Their offsets establish the assembled geometry. Neither example represents all the mechanical relationships, materials or solid shapes of the final object; the tube descriptions are structural and their supplied dimensions satisfy the tube validity conditions.

### Slipstream rendering boundary

The visible Slipstream source in [reactiveWidgets.dog](https://github.com/BruceDLong/Slipstream/blob/main/reactiveWidgets.dog) reads `thing.location` and `thing.orientation`, initializes unit scale, and uses fixed arguments for the cylinder mesh. Its switch has an empty pipe case and no tube case. Merely converting the new model to an old tube or cylinder record is therefore not evidence that the renderer can display the desired geometry.

For an endpoint-defined tube, the eventual presentation adapter should read the derived midpoint, displacement and dimensions, compute a floating-point length and align the mesh's longitudinal axis to the displacement at the rendering boundary. Confirm the actual mesh axis and origin convention in the consumer before writing that adapter. Reject or defer degenerate and incomplete geometry; do not invent coordinates for it. A hollow tube needs inner and outer surfaces and annular ends, unless an explicitly chosen solid-cylinder simplification is sufficient. Render canonical constituent parts once, not every alternate view. Preserve the exact model readings, and keep color and material as separate descriptions.

No rendering changes are made in this draft. General direction/length inference, arbitrary rotation and attachment to a cubie's frame are still future work; the engine's nonlinear inference is not certified.

## C06 — Attach parts and rotate about a shared axis

An attachment relates a point a in the child's frame to a point o in its parent's frame. For a child point p, the corresponding parent point is q = o + B(p − a), where B maps child-frame displacements to the parent frame. Apply the same anchor and basis to every point on a rigid part; the caller supplies a proper orthonormal basis.

```proteus
attachment-point({3 4 0},{{1 0 0} {0 1 0} {0 0 1}},
    {1 0 0},{2 0 0},{_ _ _})
```

The outer point is {4 4 0}. Supply that outer point and leave the child point unknown to recover {2 0 0}.

A hinge is expressed in a joint-aligned frame, with +Y along the hinge axis. Its rotation is characterized by a pair c,s with c²+s²=1. The pair is a rational representation of cosine and sine, not an angle in radians. With c=0 and s=1, positive quarter rotation takes +X to −Z.

```proteus
hinge-point-y({2 3 4},0,1,{1 0 0},{_ _ _})
```

The outer point is {2 3 3}. Reversing known and unknown points recovers the original location. Points on the axis are unchanged relative to the joint origin. A nonunit pair (1,1) or an incompatible outer point rejects. The examples use supplied phases; general unknown phase inference is not certified.

`quarter-phase-pair(1)` returns {0 1}. Use whole-state to establish the four-state ordinal; invalid indexing may stay partial, so do not interpret a partial result as valid. Keep signed/unwrapped travel separate. `axial-point-y` calculates the forward point reading for a known phase. Its norm is not checked independently; use `hinge-point-y` to assert that constraint. The separate forward view is useful because projecting an unknown member before resolving the enclosing constraint model can leave that reading partial.

For another hinge orientation, compose its joint-local rotation with frame-placement. A joint can be assembled with its phase unknown. The above relations describe a point on an aligned hinge, not yet a complete bearing, contact, attachment lifetime, or arbitrary-axis solver.

### Render a phase-dependent assembly

[hinge-render.pr](../examples/physical/hinge-render.pr) is a private-upload example using the existing live `rubix-cube-spindle` model. Its single phase infon determines both the cap's rotation and a red marker's coordinates. Load it over the draft kernel and render `%hinge-generated-zero` and `%hinge-generated-quarter`. Both rendered successfully in CLIP 0.11. They are bound individuals, so use % rather than #. The red tube is an off-axis visualization witness, not a physical part of the spindle.

The installed spindle model is newer than the GitHub World sources inspected for this draft. Check that those definitions have been synced before reproducing the render from a repository-only checkout. The numeric attachment examples do not require that spindle model. A computed whole-state conversion passed into the spindle remained partial; passing the original sized phase worked. No engine change was made.

## Verification and next work

The numeric placement, squared length, frame closure, six tip positions, quarter-turn witness, transmission forward/backward inference and contradiction/partial cases were exercised with the new definitions supplied inline to live CLIP with the installed kernel loaded (engine 0.8, CLIP 0.9, build Dec 2 2026 04:26:02). This is not a full bootstrap, test-suite or Slipstream render verification of the draft branch.

Use existing CLIP and the World/Proteus test harness to verify the branch after checkout. Next implement the renderer-side endpoint tube adapter (the geometry models and examples are now in C05), compose frame placements with persistent references and T-lists, and model structural/kinematic/operational relationships independently. Test shared references, closure, assembled/disassembled descriptions, and renderer regressions. Defer general joint solvers, arbitrary rotations, nonlinear dynamics, units and normal-mode discovery until their modeling needs become concrete. The prior named-record arithmetic probe returned unsupported; use the tested ordered layouts for now, without changing the engine.

Update (Dec 2): The complete draft KernelKB.pr was also successfully loaded as a replacement in a private CLIP snapshot with the installed imports pinned. The final attachment definitions were tested in that replacement before commit. Tube geometry, placement, zero-length rejection and the installed Rubix core query succeeded. This validates the replacement kernel with the installed imports, not the full repository-only bootstrap or Slipstream regression suite.
