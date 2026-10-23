# Runtime acceptance cases for the actual World astronomy models and names.
# Run with tests/check_astronomy.py --proteus PATH --normalize.
# Keep intended results while individual resolution and named composition are incomplete.
astronomy/names/propertyControl, Resolution retrieves an established external name, {#name=$ #marker=_ #body={marker}}\nbody:{marker:7}^name='Named-Body';~name, name:'Named-Body', multi
astronomy/names/wordName, A name association can use a word value, {#marker=_ #body={marker}}\nbody:{marker:7}^name=Named-Body;~name, Named-Body, multi
astronomy/names/fieldSyntax, A description can contain an external name field, {#marker=_ #body={marker}}\nbody:{marker:7\, ^name=Named-Body}, , parse
astronomy/names/bearer, Resolution finds the named body, {#marker=_ #body={marker}}\nbody:{marker:7}^name=Named-Body;~Named-Body.marker, marker:7, multi
astronomy/names/sharedFacts, Resolved names share newly established facts, {#marker=_ #body={marker}}\nbody^name=Named-Body\n~Named-Body.marker=7//:marker:7\n~Named-Body.marker//:marker:7, -, multi
astronomy/earth/firstZ, Earth first orientation, ~Earth@[1].thing.orientation.zRot, zRot:0, world, astronomy-context.pr
astronomy/earth/secondZ, Earth second orientation, ~Earth@[2].thing.orientation.zRot, zRot:1, world, astronomy-context.pr
astronomy/earth/unchangedX, Earth second X, ~Earth@[2].thing.orientation.xRot, xRot:0, world, astronomy-context.pr
astronomy/earth/unchangedY, Earth second Y, ~Earth@[2].thing.orientation.yRot, yRot:0, world, astronomy-context.pr
astronomy/earth/readBack, Later read preserves first orientation, ~Earth@[2].thing.orientation.zRot//:zRot:1\n~Earth@[1].thing.orientation.zRot//:zRot:0, -, world, astronomy-context.pr
astronomy/sol/earthFirst, Earth in Sol first orientation, ~Sol-System@[1].planets~Earth@[1].thing.orientation.zRot, zRot:0, world, astronomy-context.pr
astronomy/sol/earthSecond, Earth in Sol second orientation, ~Sol-System@[1].planets~Earth@[2].thing.orientation.zRot, zRot:1, world, astronomy-context.pr
astronomy/galaxy/states, Galaxy items are galaxy states, galaxy:{T galaxy-state:{sample:1} galaxy-state:{sample:2}}@[2].sample, sample:2, world, astronomy-types-context.pr
astronomy/solarSystem/states, Solar system items are system states, solar-system:{T solar-system-state:{sample:1} solar-system-state:{sample:2}}@[2].sample, sample:2, world, astronomy-types-context.pr
