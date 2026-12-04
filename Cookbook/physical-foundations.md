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

For an endpoint-defined tube, the eventual presentation adapter should read the endpoints, displacement and dimensions, compute a floating-point length and align the mesh's longitudinal axis to the displacement at the rendering boundary. Confirm the actual mesh axis and origin convention in the consumer before writing that adapter. Reject or defer degenerate and incomplete geometry; do not invent coordinates for it. A hollow tube needs inner and outer surfaces and annular ends, unless an explicitly chosen solid-cylinder simplification is sufficient. Render canonical constituent parts once, not every alternate view. Preserve the exact model readings, and keep color and material as separate descriptions.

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

The installed spindle model is newer than the GitHub World sources inspected for this draft. Check that those definitions have been synced before reproducing the render from a repository-only checkout. The numeric attachment examples do not require that spindle model. A computed whole-state conversion originally left the spindle unresolved; the Dec 2 08:24:33 engine rebuild fixed that regression and both computed-phase render witnesses returned PNGs. The unspecified color fields still leave the standalone evaluation partial.

## C07 — Compose attachment frames

A spatial frame is an ordered pair `{origin basis-rows}`. `frame-compose(a,b,c)` asserts c = a b; it can relate any of the three frames given two suitable established frames. `placed-frame(a,b)` is a forward view of the composition, and `inverse-rigid-frame(a)` takes the inverse when the basis is orthonormal. Supply proper rigid frames; these operations do not independently validate arbitrary input bases.

```proteus
mounted-child(
    {{0 0 0} {{1 0 0} {0 1 0} {0 0 1}}},
    {{0 2 0} {{1 0 0} {0 1 0} {0 0 1}}},
    {{1 0 0} {{1 0 0} {0 1 0} {0 0 1}}},
    0,1
)
```

The child origin is {0 2 1}, and its basis rows are {{0 0 1} {0 1 0} {-1 0 0}}. The child attachment need not be at the child's origin. The relationship is C = P A R B^-1, with A and B the parent and child attachment frames, and R the joint-local axial rotation.

`hinge-frames(a,b,c,s)` requires the two already-proper frames, expressed in a common reference, to share an origin and Y axis, with the phase pair c,s on the unit circle. The phase can be inferred from two known compatible frames. An incompatible axis or origin rejects. The relation alone does not establish persistent participant identity or contact mechanics.

On the rebuilt engine (Dec 2, 08:24:33, CLIP 0.11, Proteus commit ce618ce), the nested two-joint and four-joint numeric placement tests completed; the unknown-phase norm check and the minimal two-state correspondence regression passed. Direct projection of an unresolved application still remained partial in one probe, although the enclosing-model projection worked.

## C08 — Render an articulated bicycle skeleton

See [bicycle-skeleton.pr](../examples/physical/bicycle-skeleton.pr). Load this document over the private replacement draft kernel. The four bound individuals can be rendered by reference:

- `%bike-frame-view`
- `%bike-wheel-view`
- `%bike-straight-view`
- `%bike-steered-view`

The exact frame geometry uses five shared junctions (rear axle, bottom bracket, seat junction, lower head-tube junction, upper head-tube junction). The six tubes reference those junctions. The rendered frame uses a typed tube adapter whose origin is the starting endpoint and whose axis is +Y before the specified rotation. Inspection of the initial wheel render showed that the current CLIP tube extends from its local origin, not symmetrically about it.

The fixed geometry's lengths and Z rotations are precomputed finite decimal presentation readings. If the junctions change, regenerate those readings from the endpoints; this is not a general endpoint-to-renderer converter. The exact endpoint model does not depend on the approximate angles. The example's display-tube and planar-segment helpers remain local to the example.

The fork is a child of the bicycle at the lower head-tube junction; its wheel is another child, with an independent wheel phase. The second steering setting represents the exact pair {15/17 8/17} by its approximate radian angle (0.489957326254). The steered render changes the steering setting and front wheel phase, leaving the rear wheel unchanged. Exact mounted-child and axial-point-y probes independently verified the steering basis, fixed hub on the joint axis and quarter-turn marker position.

All four views returned PNG files without render diagnostics on the updated live CLIP. The images are illustrative, not a detailed or dynamically simulated bicycle. The wheel rim and simple spokes are tubes; fork geometry and steering axis are simplified. The original skeleton omitted pedals, seat, handlebars and drivetrain. Later examples add the drivetrain and brakes; the shared skeleton now also includes the seat and handlebars. Tire contact geometry, joint limits and persistent assembly-history constraints remain incomplete. A typed primitive constructor and named subassembly resolved the earlier presentation difficulty; this does not prove that every unresolved assembly has been repaired.

C09 extends this skeleton with the crank, rear sprocket and ideal chain travel correspondence from C04. Keep operational engagement distinct from structural assembly. A future renderer-side endpoint adapter can remove the need for the hand-supplied display angles and lengths.

### Add fixed and steering-mounted accessories

The saddle and seatpost are described by `prototype-seat(p)`, anchored at the third frame junction. The post follows the seat tube's direction, from local {0 0 0} to {-0.14 0.4 0}. The saddle's attachment is that same endpoint. The saddle surface is a temporary two-disc approximation made from short, thick-walled tubes.

The handlebars are a part of `prototype-fork`, attached at the steerer endpoint {0 0.48 0} in the fork frame. The riser, stem, crossbar and grips have local placements. They inherit the fork's steering transform; do not give the handlebars their own independent steering phase. The seat remains in the bicycle frame.

The updated skeleton's straight and steered views, the drivetrain quarter-turn view, and the braking stopped view all rendered without diagnostics. The seat and handlebars are included in all three example assemblies. Seat adjustment, flexible or contoured saddle shapes, controls and their physical interactions remain future work.

## C09 — Describe pedaling and coasting

Load [bicycle-drivetrain.pr](../examples/physical/bicycle-drivetrain.pr) over the draft kernel and [bicycle-skeleton.pr](../examples/physical/bicycle-skeleton.pr), in that order. The interval reading layout is

```proteus
{crank-turns chainring-turns chain-pitches rear-sprocket-turns
 rear-wheel-turns front-wheel-turns road-distance}
```

These words describe the seven positions, not a separate runnable record declaration. The same interval variables participate in each relationship. The crank and chainring are fixed together; both sprockets engage the same chain. For pedaling with an engaged freewheel, rear sprocket and rear wheel travel agree. Straight rolling with equal effective circumferences couples both wheel travels to the road distance.

```proteus
pedaling({1/4 _ _ _ _ _ _},42,14,4)
pedaling({_ _ _ _ _ _ 3},42,14,4)
```

Run the queries separately. Both give the readings {1/4 1/4 21/2 3/4 3/4 3/4 3}. The effective circumference of 4 is an illustrative calibration, not an assertion that the rendered rim of diameter 1.3 has exact circumference 4. Tooth counts and circumference are supplied positive quantities. The operating descriptions are ideal kinematic constraints, not force laws.

The same assembled bicycle can coast without driving-wheel engagement. The chain remains engaged with its sprockets; only the sprocket-to-wheel travel equality is omitted. The caller establishes the coasting condition; omission alone is not proof of physical disengagement.

```proteus
ride-intervals({T {1/4 _ _ _ _ _ _} {0 _ _ _ 1 _ _}})
```

The returned history contains {1/4 1/4 21/2 3/4 3/4 3/4 3} followed by {0 0 0 0 1 1 4}. The first interval travels 3 units under power, the second 4 units while coasting. Neither specifies elapsed time, speed, torque, or a transition law. In the engaged description, a quarter crank turn and zero rear wheel travel reject.

### Visualize the consequences

Render %drive-start and %drive-quarter. These individuals are the same body-frame presentation at crank travels 0 and 1/4, with zero initial phases. The separate %drive-steered individual uses the complete drivetrain, seat, handlebars and fork at the second steering setting with zero crank travel. This is a stationary pose, not a solution for curved rolling. The new steering parameterization preserves the original driving-bike(t) entry point. It still needs a live rendering regression check. The render uses a forward expression of the same 42:14 ratio; the phases are not independently supplied. The quarter-turn adapter wraps travel to an ordinal on the exact four-state grid. A full crank turn drives three wheel turns but returns to phase zero, so never replace travel with phase for odometry.

Both renders returned PNGs without diagnostics in CLIP 0.11 (Dec 2 build 08:24:33). The crank, pedals, rear sprocket, and two chain runs use existing tubes. Disc-like tubes are temporary visual stand-ins for capped cylinders: the inherited cylinder definition still fails with "Embedded member needs a closed list" in the tested context. No renderer or engine edits were made. The chain runs are approximate external tangents for the fixed frame; there are no wrapped link meshes, actual tooth contact, tension, friction, or freewheel dynamics. The images show body-relative configurations, not absolute road displacement.

C10 adds a first ideal braking model. Remaining operational extensions include actual freewheel engagement conditions and rolling with steering. Keep energy transfer and the time/dynamics model separate from these ideal kinematic correspondences. General shape rendering can wait until the shape vocabulary is clearer.

## C10 — Braking and thermal-energy transfer

Load [bicycle-braking.pr](../examples/physical/bicycle-braking.pr) after the draft kernel, bicycle-skeleton.pr and bicycle-drivetrain.pr. This example uses a reduced, ideal forward-rolling model with effective mass M (including wheel rotational inertia), no driving, no other losses, no tire slip, and no cooling. The brake-track/road travel ratio r is supplied by the geometry/calibration, and f is a positive, constant sliding friction force at the brake track. Road contact supplies the external longitudinal impulse; the brake itself is an internal interaction between rotor and caliper.

The S-state has readings {road-position speed accumulated-brake-heat}. Each interval describes {road-travel brake-track-slip heat-transfer}. The interval law is M(v1-v0)=-r*f*dt, x1-x0=dt*(v0+v1)/2, slip=r*road-travel, heat=f*slip. Accumulated brake heat increases by that transfer. These relations imply exactly that kinetic energy M*v^2/2 plus accumulated thermal energy stays constant over admissible intervals.

```proteus
braking-step({0 3 0},{_ _ _},{_ _ _},2,2,1/4,4)
```

The next state is {5 2 5}, and the interval {5 5/4 5}. Supplying only the final state with the same constants recovers the initial state. An incompatible heat reading rejects. The effective mass and units are illustrative, not realistic bicycle dimensions or engineering specifications.

```proteus
braking-history(
    {T {0 3 0} {%? %? %?} {%? %? %?} {%? %? %?}},
    {T {_ _ _} {_ _ _} {_ _ _}}
)
```

The returned history has readings {T {0 3 0} {5 2 5} {8 1 8} {9 0 9}}, and the three interval readings are {T {5 5/4 5} {3 3/4 3} {1 1/4 1}}. Use explicit %? in the changing state fields to withhold temporal retention. On the tested build, replacing those three states' %? with plain underscores produced correct inferred argument readings but stale repeated initial readings in the returned history and step views, despite complete status. The %? version, backward inference and S-list control work. This is a specific remaining occurrence/retention observation, not a root-cause diagnosis.

```proteus
brake-energy-check({T {0 3 0} {5 2 5} {8 1 8} {9 0 9}},_)
held-brake({9 0 9},{_ _ _},{_ _ _})
```

The shared invariant is 9 for every state. Changing the final accumulated heat to 8 rejects. The stationary description returns the same final state and zero interval transfers. Apply forward-braking-check to resolved adjacent states to confirm 0 <= v1 <= v0. It accepts the last sliding interval ending at rest, and rejects an extrapolated reversal. The sliding law alone does not automatically locate a stopping event or switch to the stationary description; choose admissible interval durations and descriptions.

The brake-heat-partition(q,rotor,pads) relation expresses an additive accounting constraint. With total 9 and rotor contribution 6 it infers pad contribution 3; with both unknown it remains partial. It does not establish a physical partition law or positivity of arbitrary supplied readings. Temperature, heat capacity, heat exchange, microscopic thermal motion, and cooling require additional information. Mathematical backward inference under the same forward braking assumptions is not a claim that friction is physically reversible.

### Render the brake and the stopped bicycle

Render %brake-released-view, %brake-engaged-view, and %braking-bike-stopped. The rotor and wheel share the same phase, while the caliper is fixed in the wheel mounting frame. The gap is a supplied presentation parameter, not a constitutive model of force versus contact. The rotor, pads and caliper are simplified tube assemblies; the renderer and engine remain unchanged. The sprocket and crank stay stationary while wheel travel accumulates. The displayed final phase is one quarter-turn because the cumulative road travel is 9 and the calibrated wheel circumference is 4. The render is body-relative, not a view of absolute travel. The ratio r=1/4 is an illustrative effective-track calibration; no contact mechanics or thermal solver is implemented by the mesh.

Live CLIP 0.11, build Dec 2 08:24:33, completed the single-step forward/backward probes, three-interval history with %?, shared-energy check, stationary hold and both brake views. The combined document was uploaded and the forward history, energy check, hold and stopped-bike PNG were reverified before commit. The actual complete World repository bootstrap and Slipstream regressions are not established.

## C11 — Decompose collective and internal motion

Load [collective-internal-motion.pr](../examples/physical/collective-internal-motion.pr) over the draft kernel. It is independent of the bicycle presentation. For two unit masses with state {x1 x2 v1 v2}, the mean velocity is (v1+v2)/2 and half the relative velocity is (v2-v1)/2. Squaring and adding the two readings gives the exact kinetic energy. The elastic energy is k*(x2-x1)^2/2, with x1 and x2 measured as displacements from equilibrium. The material's internal energy in this reduced model is the sum of relative kinetic energy and elastic energy.

```proteus
{collective-energy({0 0 2 2}) internal-energy({0 0 2 2},1)}
{collective-energy({0 0 -2 2}) internal-energy({0 0 -2 2},1)}
```

Run separately. The readings are {4 0} and {0 4}. The distinction is a reversible decomposition of the velocities, not a claim that ordered vibration is heat.

### Translation, rotation and residual motion

For four unit masses at {1 0}, {0 1}, {-1 0}, {0 -1} in their center-of-mass frame:

```proteus
planar-split({{3 2} {0 1} {1 -2} {4 -1}})
planar-energy({{3 2} {0 1} {1 -2} {4 -1}})
```

The first yields the collective velocity {2 0}, angular velocity 2, and residual velocities {{1 0} {0 1} {-1 0} {0 -1}}. The second gives {8 8 2 18}: translation, rotation, residual kinetic and total kinetic energy. The residual carries no net momentum or angular momentum about the center of mass. The planar example uses fixed instantaneous positions and unit masses; it is not a general evolving geometry or rigid-body solver. Generalize using mass-weighted center-of-mass velocity, moment of inertia and angular momentum. In 3D the inertia tensor may be singular; do not assume all bodies have three rotational freedoms.

### Energy transferred through a microscopic interaction

Use a third unit mass initially moving at velocity 3 to drive the first of the two material particles. The drive particle and material are connected by a bilateral elastic spring of stiffness 1; the material spring also has stiffness 1. The midpoint step uses unit duration and equal/opposite impulses. All coordinates are displacements from equilibrium. This is a conservative spring coupling, not a unilateral contact, friction, or impact solver.

```proteus
contact-step({0 3},{_ _},{0 0 0 0},{_ _ _ _},{_ _},1,1)
```

The driver state becomes {87/35 69/35}; the material state becomes {3/7 3/35 6/7 6/35}. The two impulses are {36/35 -6/35}. CLIP may print inferred rationals as decimals. Supply these final states and unknown initial states to recover the initial configuration. The contact-two model chains two steps without independently supplying the intermediate state.

The initial total energy is 9/2. At the first step it is divided into driver kinetic 4761/2450, material collective 324/1225, material internal 216/1225 and coupling elastic 2592/1225. These sum to 9/2. The internal energy is generated by the unequal velocities and extension, not an extra independent state variable. The system's full center-of-mass velocity is still 1, with translational energy 3/2; it is the subsystem's collective motion that varies.

A six-state exact rational calculation (midpoint recurrence) gives:

| Step | Driver kinetic | Material collective | Material internal | Coupling elastic |
| --- | ---: | ---: | ---: | ---: |
| 0 | 4.500000 | 0 | 0 | 0 |
| 1 | 1.943265 | 0.264490 | 0.176327 | 2.115918 |
| 2 | 0.005041 | 2.101908 | 0.973610 | 1.419441 |
| 3 | 0.187550 | 3.262457 | 1.016407 | 0.033585 |
| 4 | 0.012049 | 2.023174 | 1.650428 | 0.814349 |
| 5 | 0.737753 | 0.796820 | 2.610323 | 0.355103 |

Later states were computed outside CLIP by exact rational matrix recurrence; CLIP inferred the first two steps in one query and verified total energy 9/2 at all six exact configurations. An altered velocity at step 2 rejected under total energy equality. The committed source was loaded privately and the decomposition, two-step forward, one-step reverse and conservation probes completed on CLIP. No engine changes were made.

### Implications for thermal models

A local interaction can couple collective and internal descriptions of a subsystem even though the normal modes of the entire harmonic system remain independent. In this finite conservative system energy can return to the driver. Coherent internal modes are not automatically heat, and conservation of physical energy is not equivalent to conservation of information. To model friction microscopically, investigate larger coupled lattices, nonlinear interactions or scattering that redistributes energy among modes, and a coarse description that leaves their individual phases unspecified. Temperature, equilibration, and entropy require additional statistical assumptions. Avoid counting collective, elastic and thermal descriptions twice in the energy budget.

## Verification and next work

The numeric placement, squared length, frame closure, six tip positions, quarter-turn witness, transmission forward/backward inference and contradiction/partial cases were exercised with the new definitions supplied inline to live CLIP with the installed kernel loaded (engine 0.8, CLIP 0.9, build Dec 2 2026 04:26:02). This is not a full bootstrap, test-suite or Slipstream render verification of the draft branch.

Use existing CLIP and the World/Proteus test harness to verify the branch after checkout. Next generalize the renderer-side endpoint tube adapter (C08 demonstrates the fixed-geometry presentation), compose frame placements with persistent references and T-lists, and model structural/kinematic/operational relationships independently. Test shared references, closure, assembled/disassembled descriptions, and renderer regressions. Defer general joint solvers, arbitrary rotations, nonlinear dynamics, units and normal-mode discovery until their modeling needs become concrete. The prior named-record arithmetic probe returned unsupported; use the tested ordered layouts for now, without changing the engine.

Update (Dec 2): The complete draft KernelKB.pr was also successfully loaded as a replacement in a private CLIP snapshot with the installed imports pinned. The final attachment definitions were tested in that replacement before commit. Tube geometry, placement, zero-length rejection and the installed Rubix core query succeeded. This validates the replacement kernel with the installed imports, not the full repository-only bootstrap or Slipstream regression suite.

### Consolidation status (December 3)

Reviewed the public kernel additions against the examples. Forward-reading views and bidirectional constraints are deliberately separate where direct projection from an unresolved application can still be partial. The linear hinge relation is retained as a useful diagnostic/control for the full unit-phase relation. No functional kernel changes were made in consolidation. The remaining redundant formulas can be consolidated after regression coverage establishes equivalence; avoid destabilizing the existing tested models.

Added a stationary full-drivetrain steering witness, %drive-steered, to C09 and indexed the recipes in the README. The CLIP service returned an internal error for both engine_info and a trivial numeric query during this pass, so the new rendering and a latest-build retest are pending. The earlier Dec 2 test results are historical, not a claim that the new revision has been executed. Review the full repository checkout with matching public imports, run the engine and World regression suites (compare any pre-existing astronomy failures with the baseline), and verify the three drivetrain renders and Slipstream compatibility before merging. The full repository-only bootstrap remains unverified.
