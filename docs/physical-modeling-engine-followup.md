# Engine follow-up: composed physical relationships and temporal correspondence

Date: 2026-12-02

## Scope and environment

We are developing ordinary Proteus models in World, not adding a physics subsystem to the engine. Preserve the existing engine/language freeze: diagnose and repair existing correspondence/evaluation semantics first. Do not introduce new syntax, physics built-ins, matrix built-ins, a general nonlinear solver, or an independent mutable scene graph to work around these failures. Discuss any necessary broader semantic change before implementing it.

World draft PR: https://github.com/BruceDLong/World/pull/1
Kernel revision: https://github.com/BruceDLong/World/blob/069179b56dce60d69db4ca1b1e2224c663e7a384/public/KernelKB.pr
Branch: draft/physical-foundations
Private CLIP replacement model ID: loaded:d475390efba44e6283edc1d0b87e2ed4
This snapshot was loaded from that kernel with the installed public imports pinned. The live spindle definitions may be ahead of World main. Use the snapshot for reproduction, or load the corresponding kernel revision with matching imports. Do not edit the installed kernel just to reproduce these tests.

Rechecked against live CLIP 0.11, WorldManager 0.8, compiled Dec 2 2026 07:30:02, build status no_newer_project_sources. These are observed symptoms, not a root-cause diagnosis.

## A. Nested joint composition aborts the evaluator (priority 1)

A frame is an ordered pair {origin basis-rows}. In this example all coordinates and rotation matrices are exact rationals. The kernel defines mounted-child(p,a,b,c,s) as the composition P A R B^-1, where P is the parent frame, A and B are attachment frames in parent and child coordinates respectively, and R is an axial rotation with known unit phase pair c,s.

Two independently working joint placements fail when the resulting frame of one is used as the parent frame of the next. There is no nonlinear unknown in this test.

Run with the draft kernel loaded:

```proteus
mounted-child(
    mounted-child(
        {{0 0 0} {{1 0 0} {0 1 0} {0 0 1}}},
        {{0 2 0} {{1 0 0} {0 1 0} {0 0 1}}},
        {{0 1 0} {{1 0 0} {0 1 0} {0 0 1}}},
        0,1
    ),
    {{0 -1 0} {{1 0 0} {0 0 -1} {0 1 0}}},
    {{0 0 0} {{1 0 0} {0 1 0} {0 0 1}}},
    0,1
)
```

Actual: status error; diagnostic "CLIP evaluation terminated by signal 6". Reproduced on the above build. The earlier named fork/wheel wrapper also aborts, even when only wheel(0,1,0,1) is requested.

Expected: complete, with numeric readings equivalent to:

```proteus
{{0 0 0} {{0 1 0} {1 0 0} {0 0 -1}}}
```

Model labels on individual readings need not match the simplified representation.

Controls: evaluate the inner mounted-child call separately. It completes with readings

```proteus
{{0 1 0} {{0 0 1} {0 1 0} {-1 0 0}}}
```

Use those literal readings as the first argument to the outer mounted-child call; the outer call then completes with the expected frame. Thus the arithmetic, dimensions and single-joint semantics are already viable. The failure occurs in composing the computed nested model.

Investigate the abort/assertion with the real stack trace, reduction and occurrence lifetime/aliasing behavior. A smaller generic reproducer is desirable. Do not replace the relationship with manually materialized intermediate coordinates as the permanent solution. The model must remain composable.

Acceptance:
- The exact nested query and named wrapper complete with the same frame as the staged controls.
- Add a generic nested model regression that reproduces the cause without depending on World.
- Neither valid nor invalid nested input aborts the evaluator.
- Preserve the existing forward/reverse frame-compose and hinge-frames controls; rejecting inconsistent geometry must still work.
- Test a deeper finite chain and report scaling/limits rather than asserting unlimited depth.

## B. A T-list result exposes stale readings after successful correspondence (priority 1)

This is the minimal reproduction, independent of the physical models:

```proteus
{
    #f(x)={%x **(%x +1)=3}
    #h(t)={%t f(%t@[1]@[1]) f(%t@[2]@[1])}
    h({T {_} {_}})
}
```

Actual output, as returned by CLIP:

```proteus
{#f(x) = {%x **(%x +1) = 3} #h(t) = {%t f(%t@[1]@[1]) f(%t@[2]@[1])} h({T {2} {2}}):{{T {2} {_}} f:{2 3} f:{2 3}}}
```

Status is complete with no diagnostics. Both constraint applications establish 2, and even the printed argument has both 2s. Yet the returned %t view contains an unknown second cell.

Expected: both the argument and the returned history view should contain {T {2} {2}}, consistently with the two constraint results. Investigate whether this is stale serialization/materialization or a deeper failure to propagate to the same occurrence. Do not merely change the displayed text if projections/inference still see the stale state.

Working controls:

```proteus
{#f(x)={%x **(%x +1)=3} #h(t)={%t f(%t@[1]@[1]) f(%t@[2]@[1])} h({{_} {_}})}
```

The S-list analogue completes with both cells inferred in its returned view.

```proteus
{#f(x)={%x **(%x +1)=3} #h(a,b)={%a %b f(%a) f(%b)} h(_,_)}
```

The direct scalar-parameter control also completes with both readings 2.

Physical motivation: an assembly history contains corresponding body and joint-frame readings in each S-state. Applying hinge constraints to two temporal states inferred the second joint frame in the constraint result and argument but left its returned history frame unknown. The small reproducer isolates the same symptom without geometry.

Acceptance:
- The exact T-list regression yields both 2s in the original history and returned view.
- Read each inferred cell through a separate projection of the constrained history; both must be established, not simply printed as established.
- A contradictory second observation must reject, and an unconstrained cell must remain unknown.
- Preserve temporal occurrence distinction: identity of a persistent role is not equality of all its readings across time.
- Preserve existing temporal retention and %? semantics, and existing D138-D140 field-history tests. Do not globally merge equal-looking temporal cells.

## C. Computed phase arguments and nested renderable assemblies (investigate after A/B)

The renderer itself can return a PNG for a private uploaded model. The existing spindle with a literal four-state phase works geometrically. A computed phase is less reliable:

```proteus
rubix-cube-spindle(0,0,green,*4+1)
rubix-cube-spindle(0,0,green,whole-state(4,1))
```

Run these as separate queries with the installed spindle model available.

The first is partial only in the observed output's color fields, with its geometry and quarter-turn orientation present and no diagnostics; the second is partial with "List source still has unresolved member work" and no resolved spindle body. Do not interpret the first query's partial status as a geometry failure, or claim the second has been proved to share A's root cause.

The existing World example examples/physical/hinge-render.pr successfully rendered zero and quarter-phase configurations when its original sized phase was passed to the spindle. Replacing the literal/parameter phase with a computed whole-state conversion previously caused the containing renderable list to remain unresolved. More complex steering-fork/wheel presentation models also remained partial, but the final render retry was interrupted; do not diagnose renderer geometry from that interrupted call.

Acceptance:
- Determine why the computed compatible phase is not normalized into the spindle argument, and add a focused ordinary-language regression if appropriate.
- Once normalization succeeds, render the existing witness and a small nested assembly with two joints driven by independent phases.
- Distinguish normalization errors, deliberately incomplete render geometry, renderer errors, and connector transport failures.
- Do not add a bespoke bike renderer or alter physical model semantics to force an image.

## D. Related limitation: recover phase, then check its norm

The same established frames support linear phase inference but the combined nonlinear check remains partial:

```proteus
hinge-frame-linear(
    {{2 3 4} {{0 -1 0} {1 0 0} {0 0 1}}},
    {{2 3 4} {{0 -1 0} {0 0 1} {-1 0 0}}},
    _,_
)
```

This completes with c=0, s=1. Substitute hinge-frames for hinge-frame-linear: it remains partial (unresolved member work). Supplying 0,1 completes and a bad axis/origin rejects. This is not a request for arbitrary nonlinear solving: the linear constraints already determine the operands of the norm check. Investigate scheduling/revisiting dependent known-operand arithmetic, after the more serious failures.

## Completion / verification

Please isolate and explain the causes, add regression fixtures in Proteus, preserve the existing passing test baseline, run the targeted and full suites, and report any remaining failures separately. Keep World changes limited to the existing model draft unless a model correction is independently justified. Rebuild/restart the online CLIP service once the engine changes are ready and report engine_info and the actual status/readings of the reproduction queries. Commit/push the fixes and report commit IDs. Do not claim the render case is fixed until it actually returns a PNG.

No engine repair has been performed in preparing this report.
