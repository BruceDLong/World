# Multi-system interaction experiments

This is a first experimental extension to the shape foundations. Load [multi-system-interactions.pr](../examples/physical/multi-system-interactions.pr) over the physical foundations kernel. It uses ordinary Proteus models, with no engine or renderer modifications.

## Separate participants and shared interaction

Each participating system retains its own S-state descriptions, internal relationships and local reference frame. An interaction describes the relationship between established participants in a common spatial reference and temporal support. Where a transfer occurs, it is one interaction with contributions to both participants, not two unrelated actions. A coupled T-list contains simultaneous participant states; equal indices in independently stored histories do not by themselves establish common support.

Keep distinct:
- structural membership and attachments;
- material occupancy (including holes), precision and boundary geometry;
- spatial relations: proved separation, touching, proved interior overlap, and unresolved;
- contact laws (normal reaction, restitution, sliding/static friction, etc.);
- momentum/energy transfer and change of each participant's state.

A nonpenetration constraint is a physical premise for distinct impenetrable parts, not a rule against every pair of intersecting descriptions. A permitted common boundary, overlapping views of the same material, and an attachment are not by themselves forbidden. Establish which physical material occurrences participate and which relations apply.

## Exact bicycle interference

The Slipstream bicycle preset was inspected in a private game session on Dec 12 (local), using CLIP 0.12 and Slipstream CPU. The actual lower frame support had diameter 0.115 and gauge 0.018, from {-1.3 0 0} to {-0.1 0.1 0}. The rear rim has diameter 1.3, gauge 0.085 and axial width 0.13, centered at {-1.3 0 0}, with nominal axis Z. The nominal exact frame describes the geometry, not its approximate render angles.

For the test point {-0.7 0.05 0.05}, the perpendicular foot on the support is its midpoint (u=1/2); the rim foot has axial proportion 23/26. The squared radial distances are 1/400 and 29/80. Both finite hollow tube material regions contain that point at least 1/250 length units inside their end and radial boundaries. The support bore radius is 0.0395; the rim bore radius is 0.565. This is a strict interior witness, not a test of solid bounding cylinders.

Run independently:

    material-overlap-witness(test-support,test-rim,test-witness,1/2,23/26,1/250)
    tube-core-witness(test-support,{-7/10 1/20 0},1/2,1/250)
    drive-candidate(1/4,_)
    test-obstructed-drive(1/4,_,_)
    test-obstructed-drive(0,_,_)
    test-separated-drive(1/4,_,_)

The first completes; the second rejects (inside the bore). The unconstrained drivetrain gives 3/4 rear-wheel turn. Both obstructed-drive requests reject: the initial nominal geometry already overlaps even at rest, and the axisymmetric rim's occupied region is unchanged by rotation about its axle. This is an invalid rigid configuration, not a physically valid jammed equilibrium. A true contact obstruction from a valid initial configuration is a subsequent test.

The separated control moves only the hypothetical support's axis to z=1/5. Its minimum z bound lies 31/400 above the rim's maximum z. The control permits 3/4 wheel turn. It certifies only that one pair, not the full bicycle; it is not the actual repair.

The overlap test requires a supplied witness and perpendicular projection parameters. Failure of a candidate witness is not a separation proof. The separation check is a sufficient certificate for the specified relative axial arrangement, not a general tube intersection algorithm. The gate must receive independently established evidence, and must not turn an unknown into clear merely by requiring its clearance flag to be zero. A robust action controller must reject invalid initial configurations and report unchecked cases distinctly. Broad-phase bounds and mesh previews may suggest witnesses; they are not proof of exact physical contact.

## Shared impulse

For a first physical transfer, the normal-line impact uses two independently described positive-mass participants with position, momentum, mass. They are touching, approaching, and exchange a single impulse J with opposite signs. The perfectly inelastic normal law requires equal final normal velocities. No external impulse is assumed.

    approaching-impact({0 2 1},{1 0 1},{0 _ 1},{1 _ 1},_,1)
    impact-internal-gain({0 2 1},{1 0 1},{0 1 1},{1 1 1})

The first infers J=1 and final momenta 1 and 1. The second gives one unit of mechanical kinetic energy available to internal degrees of freedom. The partition and physical form of that energy remain unspecified. A separating pair rejects under this approaching-impact description. The combined two-state T-list can validate known endpoint states; inference through the compound unknown T-state remains partial in the tested build. This law does not yet model rolling contact, sliding, static friction, angular impulse, sustained loads, contact onset, or contact during a swept interval.

## Integration and acceptance gates for the game viewer

1. Before committing a requested next interval, establish candidate geometry of each exclusive material pair in a common frame and use the model's applicable interaction descriptions to test admissibility, including the initial state.
2. Expose exact collision witnesses/diagnostics and participant paths in the console and inspector. Distinguish a proved overlap, a proved separation, legitimate contact and an unresolved check; do not silently ignore unresolved cases.
3. Do not commit the proposed pedaling interval in the obstructed-bike acceptance case. Preserve the original model and highlight the frame and rim. Report invalid starting geometry, rather than assigning zero travel as if the invalid state were valid.
4. After replacing the rear supports with a proper fork/stays, verify their whole geometry (including the axle and intentional attachments) against the wheel's permitted swept motion. Then model the chain as a continuous loop of material with tooth engagement and appropriate contact relations. Retain a regression that the old malformed geometry is rejected.

The current CLIP game viewer exposed the preset via viewer_load_model and allowed inspection of the exact infons and drivetrain probes. The action-editing/installation path for a new Proteus interaction model in this live game session was not established in this chat; an attempt to evaluate the full new local-definition wrapper in that session returned "Call needs an available definition." The independently loaded native Proteus snapshot completed the overlap, separated control, impact and rejection probes, and the combined source was tested before commit. No actual game action has yet been intercepted. The user/Codex can use the file and these acceptance cases to wire up the controller, with no duplicated object-specific physics in the viewer.
