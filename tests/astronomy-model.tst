# Runtime acceptance cases for the actual World astronomy models and names.
# Run with tests/check_astronomy.py --proteus PATH --normalize.
# Keep intended results while open-history alignment remains incomplete.
astronomy/names/propertyControl, Name property remains ordinary relationship data, {#name=$ #marker=_ #body={marker}}\nbody:{marker:7}^name='Named-Body';~name, name:'Named-Body', multi
astronomy/names/noImplicitBinding, A property does not register a namespace binding, {#name=$ #marker=_ #body={marker}}\nbody:{marker:7}^name='Named-Body'\nbody:{marker:9}\n#Named-Body=%ctx.body\n%Named-Body.marker, marker:9, multi
astronomy/names/fieldSyntax, A description can contain an ordinary external name field, {#marker=_ #body={marker}}\nbody:{marker:7\, ^name='Named-Body'}, , parse
astronomy/names/bearer, An individual binding retains the introduced body, {#marker=_ #body={marker}}\nbody:{marker:7}\n#Named-Body=%ctx.body\n%Named-Body.marker, marker:7, multi
astronomy/names/sharedFacts, Individual aliases share newly established facts, {#marker=_ #body={marker}}\nbody\n#Named-Body=%ctx.body\n#Other=%Named-Body\n%Other.marker=7//:marker:7\n%Named-Body.marker//:marker:7, -, multi
astronomy/earth/firstZ, Earth first orientation, %Earth@[1].thing.orientation.zRot, zRot:0, world, astronomy-context.pr
astronomy/earth/secondZ, Earth second orientation, %Earth@[2].thing.orientation.zRot, zRot:1, world, astronomy-context.pr
astronomy/earth/unchangedX, Earth second X, %Earth@[2].thing.orientation.xRot, xRot:0, world, astronomy-context.pr
astronomy/earth/unchangedY, Earth second Y, %Earth@[2].thing.orientation.yRot, yRot:0, world, astronomy-context.pr
astronomy/earth/readBack, Later read preserves first orientation, %Earth@[2].thing.orientation.zRot//:zRot:1\n%Earth@[1].thing.orientation.zRot//:zRot:0, -, world, astronomy-context.pr
astronomy/sol/earthFirst, Earth in Sol first orientation, %Sol-System@[1].planets@[3]@[1].thing.orientation.zRot, zRot:0, world, astronomy-context.pr
astronomy/sol/earthSecond, Earth in Sol second orientation, %Sol-System@[1].planets@[3]@[2].thing.orientation.zRot, zRot:1, world, astronomy-context.pr
astronomy/galaxy/states, Galaxy items are galaxy states, galaxy:{T {sample:1} {sample:2}}@[2].sample, sample:2, world, astronomy-types-context.pr
astronomy/solarSystem/states, Solar system items are system states, solar-system:{T {sample:1} {sample:2}}@[2].sample, sample:2, world, astronomy-types-context.pr
