# Rear fork and closed-chain experiment

Follow-on to [multi-system interactions](multi-system-interactions.md). Load the physical-foundations kernel, bicycle-skeleton.pr, bicycle-drivetrain.pr, multi-system-interactions.pr, bicycle-rear-fork.pr, and bicycle-closed-chain.pr into a private model. Existing bicycle sources and the malformed-bicycle regression remain unchanged.

## Rear assembly

[bicycle-rear-fork.pr](../examples/physical/bicycle-rear-fork.pr) replaces the two original center-plane rear supports in its separate presentation with four stays at z=±0.14, two annular bearing-housing proxies and transverse frame bridges. The stays have diameter .06 and gauge .01. The rear rim occupies z=[-.065,.065]. The nominal lower-bound axial clearance from the stays to the rim is .045. Housing bore radius .085 exceeds the hub radius .08 by .005. The existing axle/joint is still an ideal relationship; actual bearings and attachment construction are not modeled.

The certificates use exact nominal endpoints and conservative radius-expanded coordinate bounds. They establish separation of the specified stays/bridges and rotating rear rim, hub and sprocket, plus coaxial radial clearance for the housings. This is a scoped test, not a general collision solver or whole-bike certification. Spokes lie within the nominal rim's axial extent; the remaining original frame/controls, intended joins, crank and chain engagement interfaces need additional checks. Visual transformations use approximate display angles.

    test-obstructed-drive(1/4,_,_)       // rejected
    fork-checked-drive(1/4,_)           // complete, 3/4 rear-wheel turn

## Chain

[bicycle-closed-chain.pr](../examples/physical/bicycle-closed-chain.pr) uses a cyclic list of 30 shared guide vertices with edges including the last-to-first edge. The path approximates two straight tangent runs and two pitch-circle wraps. The mesh consists of connected tube proxies; it is not a collection of modeled rigid roller links. Route length is about 3.56386 in the polygonal approximation (3.56625 for the nominal circular guide). The 88-pitch coordinate period is illustrative, not a mechanically established 88-link length; the nominal circular path at the original sprocket pitch radii corresponds to about 88.29 pitches. A real chain fit requires pitch geometry and tension adjustment.

The chain's material coordinate and its geometric guide are separate. An initial coordinate plus travel wraps modulo the supplied loop period. For this fixed guide, the coordinate breakpoints approximate arc length, and a supplied guide segment index and within-segment parameter determine its point. The segment-index check rejects a coordinate outside the selected segment. The whole guide remains stationary during circulation. No contact-derived tooth engagement, material volume, individual moving link meshes, automatic segment lookup, slack or tension law has been established. The toothless sprocket meshes are still proxies, so the guide cannot certify physical chain-to-sprocket nonpenetration.

    chain-guide-closure(chain-guide)    // {0 0 0}
    chain-material-coordinate(87,2)   // 1
    corrected-drive-candidate(1/4,_,_) // crank 1/4, chain 21/2 pitches, rear 3/4
    chain-guide-point(1,21/2)          // point on first guide span

These queries use one shared chain travel with the existing 42 and 14 tooth-count relations, assuming engagement. The candidate is not a proof that an actual chain meshes with the teeth.

## Viewer and regression status

The original obstructed-drive rejection and corrected candidate passed in CLIP, including from the new assembly laboratory session. Two rendered snapshots loaded successfully in a private experiment, saved as "Bicycle rear fork and closed chain." The game-specific action controller has not been modified; its original Pedal action is not intercepted by this new model. The next integration must pass the independent admissibility checks to the action controller and reject invalid initial geometry without committing a new interval. Next build link geometry, pitch/tooth contact constraints, and a fully checked swept-motion model. No kernel, engine or renderer changes were made.
