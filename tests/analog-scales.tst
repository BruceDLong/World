# Kernel and represented quarter-turn history.
analog/shared, two observations constrain the still unknown density, shared-scale({1/4 1/6})//:shared-scale({1/4 1/6}):{multiple-of:12}, -, world, public/KernelKB.pr
analog/factor, read the inferred divisor, shared-scale({1/4 1/6}).multiple-of//:multiple-of:12, -, world, public/KernelKB.pr
analog/twelve, coarsest compatible density, scale-density(shared-scale({1/4 1/6})\,12)//:scale-density(shared-scale({1/4 1/6})\, 12):12, -, world, public/KernelKB.pr
analog/twentyFour, a finer compatible density, scale-density(shared-scale({1/4 1/6})\,24)//:scale-density(shared-scale({1/4 1/6})\, 24):24, -, world, public/KernelKB.pr
analog/eighteen, incompatible common density, scale-density(shared-scale({1/4 1/6})\,18)//:<REJECTED>, -, world, public/KernelKB.pr
analog/zero, density must be positive, scale-density(shared-scale({})\,0)//:<REJECTED>, -, world, public/KernelKB.pr
analog/negative, reject negative multiple, scale-density(shared-scale({1/4})\,-4)//:<REJECTED>, -, world, public/KernelKB.pr
analog/fractional, whole ticks require integral density, scale-density(shared-scale({})\,3/2)//:<REJECTED>, -, world, public/KernelKB.pr
analog/width, width of a compatible grid, 1/24 = scale-width(shared-scale({1/4 1/6})\,24)//:scale-width:1/24, -, world, public/KernelKB.pr
analog/unselected, no default density, scale-density(shared-scale({1/4 1/6})\,_)//:<PARTIAL>, -, world, public/KernelKB.pr
analog/independent, a separate sixth-turn scale admits 18, scale-density(shared-scale({1/6})\,18)//:scale-density(shared-scale({1/6})\, 18):18, -, world, public/KernelKB.pr
analog/endpoint, cyclic upper endpoint, cyclic-coordinate(360\,360)//:cyclic-coordinate(360\, 360):0, -, world, public/KernelKB.pr
analog/linearEndpoint, linear upper endpoint, rat-closed(0\,360):**(359 +1)//:rat-closed(0\, 360):360, -, world, public/KernelKB.pr
analog/periodIdentity, whole-turn translation preserves cyclic coordinate, cyclic-coordinate(**(1/4 +3)\,1) = cyclic-coordinate(1/4\,1)//:cyclic-coordinate(**(1/4 +3)\, 1):0.25, -, world, public/KernelKB.pr
analog/forward, cross zero forwards, 1/8 = cyclic-coordinate(**(7/8 +1/4)\,1)//:cyclic-coordinate:1/8, -, world, public/KernelKB.pr
analog/backwards, cross zero backwards, 7/8 = cyclic-coordinate(**(1/8 -1/4)\,1)//:cyclic-coordinate:7/8, -, world, public/KernelKB.pr
analog/degrees, negative degree angle wraps, cyclic-coordinate(-90\,360)//:cyclic-coordinate(-90\, 360):270, -, world, public/KernelKB.pr
analog/start, sample the same represented T-list segment, {#turn-history={T {start:0 span:1/4}}}\nsample-turn(turn-history@[1]\,0)//:sample-turn(turn-history@[1]\, 0):0, -, world, public/KernelKB.pr
analog/middle, sample the same represented T-list segment, {#turn-history={T {start:0 span:1/4}}}\n1/8 = sample-turn(turn-history@[1]\,1/2)//:sample-turn:1/8, -, world, public/KernelKB.pr
analog/fine, sample the same represented T-list segment, {#turn-history={T {start:0 span:1/4}}}\n1/388 = sample-turn(turn-history@[1]\,1/97)//:sample-turn:1/388, -, world, public/KernelKB.pr
analog/end, sample the same represented T-list segment, {#turn-history={T {start:0 span:1/4}}}\n1/4 = sample-turn(turn-history@[1]\,1)//:sample-turn:1/4, -, world, public/KernelKB.pr
analog/early, sample the same represented T-list segment, {#turn-history={T {start:0 span:1/4}}}\nsample-turn(turn-history@[1]\,-1/8)//:<REJECTED>, -, world, public/KernelKB.pr
analog/late, sample the same represented T-list segment, {#turn-history={T {start:0 span:1/4}}}\nsample-turn(turn-history@[1]\,9/8)//:<REJECTED>, -, world, public/KernelKB.pr
analog/sameScale, two checks on one named scale, {#instrument=(shared-scale({1/4 1/6}))}\n{scale-density(instrument\,12) scale-density(instrument\,24)}//:{scale-density(instrument\, 12):12 scale-density(instrument\, 24):24}, -, world, public/KernelKB.pr
analog/atTick, map half a turn to whole ticks, tick-at(shared-scale({1/2})\,8\,1/2)//:tick-at(shared-scale({1/2})\, 8\, 1/2):4, -, world, public/KernelKB.pr
analog/offGrid, tick cannot be fractional, tick-at(shared-scale({})\,4\,1/8)//:<REJECTED>, -, world, public/KernelKB.pr
analog/atEnd, closed upper endpoint has tick N, tick-at(shared-scale({1/2})\,8\,1)//:tick-at(shared-scale({1/2})\, 8\, 1):8, -, world, public/KernelKB.pr
analog/fromTick, map a whole tick back to turns, 1/2 = turn-at-tick(shared-scale({1/2})\,8\,4)//:turn-at-tick:1/2, -, world, public/KernelKB.pr
analog/fromEnd, upper tick is ordered, turn-at-tick(shared-scale({1/2})\,8\,8)//:turn-at-tick(shared-scale({1/2})\, 8\, 8):1, -, world, public/KernelKB.pr
analog/beyond, exclude tick N+1, turn-at-tick(shared-scale({1/2})\,8\,9)//:<REJECTED>, -, world, public/KernelKB.pr
analog/fractionalTick, whole ticks only, turn-at-tick(shared-scale({1/2})\,8\,1/2)//:<REJECTED>, -, world, public/KernelKB.pr
analog/unknownGridDegrees, degrees at unknown density, turn-degrees(1/8)//:turn-degrees(1/8):45, -, world, public/KernelKB.pr
analog/wrapTwice, wrap is idempotent, 3/4 = cyclic-coordinate(cyclic-coordinate(-1/4\,1)\,1)//:cyclic-coordinate:3/4, -, world, public/KernelKB.pr
analog/completeTurn, linear endpoint converts before an explicit wrap, turn-degrees(proportion:1)//:turn-degrees(proportion:1):360, -, world, public/KernelKB.pr
analog/translated, nonzero segment origin, 5/8 = sample-turn({start:1/2 span:1/4}\,1/2)//:sample-turn:5/8, -, world, public/KernelKB.pr
analog/refine, add an observation without replaying the first one, refine-scale(shared-scale({1/4})\,1/6).multiple-of//:multiple-of:12, -, world, public/KernelKB.pr
analog/refineRedundant, compatible observation preserves existing factor, refine-scale(shared-scale({1/4 1/6})\,1/3).multiple-of//:multiple-of:12, -, world, public/KernelKB.pr
analog/reverseSegment, signed displacement over a represented segment, 3/8 = sample-turn({start:1/2 span:-1/4}\,1/2)//:sample-turn:3/8, -, world, public/KernelKB.pr
analog/flatSegment, stationary segment, sample-turn({start:2 span:0}\,1/2)//:sample-turn({start:2 span:0}\, 1/2):2, -, world, public/KernelKB.pr
analog/quarterCoefficient, quarter turn is tick 3m without choosing m, tick-coefficient(shared-scale({1/4 1/6})\,1/4)//:tick-coefficient(shared-scale({1/4 1/6})\, 1/4):3, -, world, public/KernelKB.pr
analog/sixthCoefficient, sixth turn is tick 2m on the same scale, tick-coefficient(shared-scale({1/4 1/6})\,1/6)//:tick-coefficient(shared-scale({1/4 1/6})\, 1/6):2, -, world, public/KernelKB.pr
analog/refineFirst, an eighth requires refining the family of twelfths, tick-coefficient(shared-scale({1/4 1/6})\,1/8)//:<REJECTED>, -, world, public/KernelKB.pr
analog/refinedEighth, after refinement an eighth is tick 3m, tick-coefficient(refine-scale(shared-scale({1/4 1/6})\,1/8)\,1/8)//:tick-coefficient(refine-scale(shared-scale({1/4 1/6})\, 1/8)\, 1/8):3, -, world, public/KernelKB.pr
analog/omitted, omitting N leaves all compatible densities available, scale-density(shared-scale({1/4 1/6}))//:<PARTIAL>, -, world, public/KernelKB.pr
analog/invalidFactor, fractional scale factor cannot authorize fractional N, scale-density({multiple-of:1/2}\,3/2)//:<REJECTED>, -, world, public/KernelKB.pr
analog/invalidRefinement, reject a malformed scale on refinement, refine-scale({multiple-of:3/2}\,1/6)//:<REJECTED>, -, world, public/KernelKB.pr
analog/zeroFactor, zero cannot be a scale factor, tick-coefficient({multiple-of:0}\,1/4)//:<REJECTED>, -, world, public/KernelKB.pr
analog/turnRoundTrip, keep an exact sixth through whole ticks, {#instrument=(shared-scale({1/4 1/6}))}\n1/6 = turn-at-tick(instrument\,24\,tick-at(instrument\,24\,1/6))//:turn-at-tick:1/6, -, world, public/KernelKB.pr
analog/tickRoundTrip, recover the original tick from the modeled turn, {#instrument=(shared-scale({1/4 1/6}))}\n4 = tick-at(instrument\,24\,turn-at-tick(instrument\,24\,4))//:tick-at:4, -, world, public/KernelKB.pr
