# Run from Proteus/LocalBuild with -t /path/to/World/tests/closed-rationals.tst:
rat/lower, first coordinate, proportion:0//:proportion:0, -, world, public/KernelKB.pr
rat/third, exact fractional coordinate, proportion:1/3//:proportion:1/3, -, world, public/KernelKB.pr
rat/last, last coordinate, proportion:1//:proportion:1, -, world, public/KernelKB.pr
rat/above, no wrap past the upper endpoint, proportion:10001/10000//:<REJECTED>, -, world, public/KernelKB.pr
rat/below, signed coordinate below zero, proportion:-1/4//:<REJECTED>, -, world, public/KernelKB.pr
rat/degrees, closed upper endpoint in degrees, rat-closed(0\,360):360//:rat-closed(0\, 360):360, -, world, public/KernelKB.pr
rat/degreesAbove, degree span does not wrap, rat-closed(0\,360):361//:<REJECTED>, -, world, public/KernelKB.pr
rat/signed, negative fractional coordinate, rat-closed(-1/2\,1/2):-1/3//:rat-closed(-1/2\, 1/2):-1/3, -, world, public/KernelKB.pr
rat/signedLow, reject lower than a negative limit, rat-closed(-1/2\,1/2):-2/3//:<REJECTED>, -, world, public/KernelKB.pr
rat/reversed, empty reversed span, rat-closed(1\,0):1//:<REJECTED>, -, world, public/KernelKB.pr
rat/single, zero width has one coordinate, rat-closed(2\,2):2//:rat-closed(2\, 2):2, -, world, public/KernelKB.pr
rat/singleOutside, reject a different coordinate, rat-closed(2\,2):-1//:<REJECTED>, -, world, public/KernelKB.pr
rat/asType, read the bounded type without selecting a value, proportion//:proportion:..(0 1), -, world, public/KernelKB.pr
rat/computed, type checks a computed endpoint, proportion:**(3/4 +1/4)//:proportion:1, -, world, public/KernelKB.pr
rat/offset, signed displacement inside the interval, proportion:**(1/2 -1/4)//:proportion:1/4, -, world, public/KernelKB.pr
rat/negativeOffset, signed displacement takes the result below zero, proportion:**(0 -1/4)//:<REJECTED>, -, world, public/KernelKB.pr
rat/inferSingle, a singleton supplies its value, rat-closed(-2\,-2)//:rat-closed(-2\, -2):-2, -, world, public/KernelKB.pr
rat/member, compute and check a bounded field, {#vessel={proportion}}\nvessel:{proportion:**(1/2 +1/4)}//:vessel:{proportion:3/4}, -, world, public/KernelKB.pr
rat/memberOutside, reject invalid reading in a record, {#vessel={proportion}}\nvessel:{proportion:3/2}//:<REJECTED>, -, world, public/KernelKB.pr
rat/pendingBound, unknown upper endpoint stays unresolved, rat-closed(0\,_)//:rat-closed(0\, _), -, world, public/KernelKB.pr
rat/projected, validate a selected reading, {#vessel={proportion}}\nvessel:{proportion:3/2}.proportion//:<REJECTED>, -, world, public/KernelKB.pr
rat/projectedExpr, validate a computed reading through a field, {#vessel={proportion}}\nvessel:{proportion:**(1 +1/3)}.proportion//:<REJECTED>, -, world, public/KernelKB.pr
rat/indexed, validate a selected list member, {proportion:2}@[1]//:<REJECTED>, -, world, public/KernelKB.pr
