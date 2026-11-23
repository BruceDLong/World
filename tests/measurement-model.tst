# Padding, instrument resolution and shared-density identities through the kernel.
observation/encode, encode, padded-state(13\,256\,12)//:padded-state(13\, 256\, 12):*256+12, -, world, public/KernelKB.pr
observation/decode, decode, *13+12 = whole-state(13\,*256+12)//:whole-state:*13+12, -, world, public/KernelKB.pr
observation/roundtrip, roundtrip, *13+12 = whole-state(13\,padded-state(13\,256\,12))//:whole-state:*13+12, -, world, public/KernelKB.pr
observation/equalWidth, equalWidth, padded-state(13\,13\,0)//:padded-state(13\, 13\, 0):*13+0, -, world, public/KernelKB.pr
observation/wide, wide, padded-state(13\,18446744073709551616\,12)//:padded-state(13\, 18446744073709551616\, 12):*18446744073709551616+12, -, world, public/KernelKB.pr
observation/reserved, reserved, whole-state(13\,*256+13)//:<REJECTED>, -, world, public/KernelKB.pr
observation/fractionalCode, fractionalCode, whole-state(13\,*256+1/2)//:<REJECTED>, -, world, public/KernelKB.pr
observation/short, short, padded-state(13\,12\,0)//:<REJECTED>, -, world, public/KernelKB.pr
observation/fractionalStorage, fractionalStorage, padded-state(13\,513/2\,0)//:<REJECTED>, -, world, public/KernelKB.pr
observation/badValue, badValue, padded-state(13\,256\,13)//:<REJECTED>, -, world, public/KernelKB.pr
observation/badLogical, badLogical, padded-state(0\,256\,0)//:<REJECTED>, -, world, public/KernelKB.pr
observation/fractionalState, fractionalState, padded-state(13\,256\,1/2)//:<REJECTED>, -, world, public/KernelKB.pr
observation/negativeState, negativeState, padded-state(13\,256\,-1)//:<REJECTED>, -, world, public/KernelKB.pr
observation/sample, sample, sample-code(1024\,1025/2048)//:sample-code(1024\, 1025/2048):*1024+512, -, world, public/KernelKB.pr
observation/codeBoundary, codeBoundary, sample-code(1024\,513/1024)//:sample-code(1024\, 513/1024):*1024+513, -, world, public/KernelKB.pr
observation/sampleEnd, sampleEnd, sample-code(1024\,1)//:<REJECTED>, -, world, public/KernelKB.pr
observation/sampleZero, sampleZero, sample-code(1024\,0)//:sample-code(1024\, 0):*1024+0, -, world, public/KernelKB.pr
observation/badCount, badCount, sample-code(3/2\,0)//:<REJECTED>, -, world, public/KernelKB.pr
observation/badIndex, badIndex, sample-cell(1024\,1/2)//:<REJECTED>, -, world, public/KernelKB.pr
observation/cellInterior, cellInterior, sample-cell(1024\,512) == 1025/2048//:sample-cell(1024\, 512):1025/2048, -, world, public/KernelKB.pr
observation/cellLower, cellLower, sample-cell(1024\,512) == 1/2//:sample-cell(1024\, 512):1/2, -, world, public/KernelKB.pr
observation/cellUpper, cellUpper, sample-cell(1024\,512) == 513/1024//:<REJECTED>, -, world, public/KernelKB.pr
observation/topCell, topCell, sample-cell(1024\,1023) == 1//:<REJECTED>, -, world, public/KernelKB.pr
observation/width, width, rounded-reading(10.3\,0.1) == 10.25//:rounded-reading(10.3\, 0.1):10.25, -, world, public/KernelKB.pr
observation/widthTie, widthTie, rounded-reading(10.3\,0.1) == 10.35//:<REJECTED>, -, world, public/KernelKB.pr
observation/length, length, rounded-reading(11.98\,0.01) == 11.975//:rounded-reading(11.98\, 0.01):11.975, -, world, public/KernelKB.pr
observation/negativeTie, negativeTie, rounded-reading(-1\,1) == -1.5//:rounded-reading(-1\, 1):-1.5, -, world, public/KernelKB.pr
observation/badQuantum, badQuantum, rounded-reading(10\,0)//:<REJECTED>, -, world, public/KernelKB.pr
observation/negativeBin, negativeBin, reading-bin(0\,-1)//:<REJECTED>, -, world, public/KernelKB.pr
observation/margin, margin, reading-with-error(10\,1/2) == 10.5//:reading-with-error(10\, 1/2):10.5, -, world, public/KernelKB.pr
observation/zeroError, zeroError, reading-with-error(10\,0)//:reading-with-error(10\, 0):10, -, world, public/KernelKB.pr
observation/badRadius, badRadius, reading-with-error(10\,-1/2)//:<REJECTED>, -, world, public/KernelKB.pr
observation/independentReadings, independentReadings, reading-difference(rounded-reading(10.3\,0.1)\,rounded-reading(10.3\,0.1)) = 1/100//:<PARTIAL>, -, world, public/KernelKB.pr
observation/exactWitness, exactWitness, 1/100 = reading-difference(10.30\,10.29)//:reading-difference:1/100, -, world, public/KernelKB.pr
observation/incompatibleReadings, incompatibleReadings, rounded-reading(10.3\,0.1) = rounded-reading(11\,1)//:<REJECTED>, -, world, public/KernelKB.pr
observation/sameReading, sameReading, {#d(x)=(reading-difference(%x\,%x))}\nd(rounded-reading(10.3\,0.1))//:d(rounded-reading(10.3\, 0.1)):0, -, world, public/KernelKB.pr
observation/shared, shared, {#d(n)=(reading-difference((.affine (tick-at(shared-scale({1/4 1/6})\,%n\,1/4)) 2 0)\,(.affine (tick-at(shared-scale({1/4 1/6})\,%n\,1/6)) 3 0)))}\nd(_)//:d(_):0, -, world, public/KernelKB.pr
observation/omitted, omitted, {#d(n)=(reading-difference((.affine (tick-at(shared-scale({1/4 1/6})\,%n\,1/4)) 2 0)\,(.affine (tick-at(shared-scale({1/4 1/6})\,%n\,1/6)) 3 0)))}\nd()//:d():0, -, world, public/KernelKB.pr
observation/badDensity, badDensity, {#d(n)=(reading-difference((.affine (tick-at(shared-scale({1/4 1/6})\,%n\,1/4)) 2 0)\,(.affine (tick-at(shared-scale({1/4 1/6})\,%n\,1/6)) 3 0)))}\nd(18)//:<REJECTED>, -, world, public/KernelKB.pr
observation/finer, finer, {#d(n)=(reading-difference((.affine (tick-at(shared-scale({1/4 1/6})\,%n\,1/4)) 2 0)\,(.affine (tick-at(shared-scale({1/4 1/6})\,%n\,1/6)) 3 0)))}\nd(24)//:d(24):0, -, world, public/KernelKB.pr
observation/separate, separate, {#d(n\,m)=(reading-difference((.affine (tick-at(shared-scale({1/4 1/6})\,%n\,1/4)) 2 0)\,(.affine (tick-at(shared-scale({1/4 1/6})\,%m\,1/6)) 3 0)))}\nd(_\,_)//:<PARTIAL>, -, world, public/KernelKB.pr
observation/counterexample, counterexample, {#d(n\,m)=(reading-difference((.affine (tick-at(shared-scale({1/4 1/6})\,%n\,1/4)) 2 0)\,(.affine (tick-at(shared-scale({1/4 1/6})\,%m\,1/6)) 3 0)))}\nd(12\,24)//:d(12\, 24):-6, -, world, public/KernelKB.pr
observation/logicalExtent, decoded state retains its logical extent, *256+12 = whole-state(13\,*256+12)//:<REJECTED>, -, world, public/KernelKB.pr
observation/physicalExtent, encoded state has the physical extent, *13+12 = padded-state(13\,256\,12)//:<REJECTED>, -, world, public/KernelKB.pr
observation/negativeCoordinate, normalized sampler rejects a negative coordinate, sample-code(1024\,-1/4)//:<REJECTED>, -, world, public/KernelKB.pr
observation/sizedCoordinate, normalized sampler reads a supplied coordinate, sample-code(1024\,*8+1/2)//:sample-code(1024\, *8+1/2):*1024+512, -, world, public/KernelKB.pr
observation/unknownTick, quarter-turn tick can be three on the unknown shared density, tick-at(shared-scale({1/4 1/6})\,_\,1/4) = 3//:<PARTIAL>, -, world, public/KernelKB.pr
observation/offLattice, quarter-turn tick cannot be four on the shared density, tick-at(shared-scale({1/4 1/6})\,_\,1/4) = 4//:<REJECTED>, -, world, public/KernelKB.pr
observation/motionCode, quantize a sample of a represented segment, {#motion={T {start:0 span:1/4}}}\nsample-code(1024\,sample-turn(motion@[1]\,1/2))//:sample-code(1024\, sample-turn(motion@[1]\, 1/2)):*1024+128, -, world, public/KernelKB.pr
observation/motionCell, check a predicted position against an observation, {#motion={T {start:0 span:1/4}}}\nsample-cell(1024\,128) ==: sample-turn(motion@[1]\,1/2)//:sample-cell(1024\, 128):1/8, -, world, public/KernelKB.pr
observation/motionConflict, a neighboring observation excludes the prediction, {#motion={T {start:0 span:1/4}}}\nsample-cell(1024\,129) ==: sample-turn(motion@[1]\,1/2)//:<REJECTED>, -, world, public/KernelKB.pr
