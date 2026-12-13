"""Exercise the World scene with an existing CLIP proteus-game worker."""
import argparse
from contextlib import contextmanager
from fractions import Fraction
import json
from math import dist
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory


WORLD = Path(__file__).resolve().parents[1]
EXPERIMENTS = WORLD / "experiments"
SCENE = "bicycle-pitched-game.pr"


@contextmanager
def worker(binary, public, scene=SCENE, actions=("Pedal ¼ turn",)):
    with subprocess.Popen([binary, public, scene], cwd=public.parent, stdin=subprocess.PIPE,
                          stdout=subprocess.PIPE, text=True) as process:
        def call(op, **kwargs):
            process.stdin.write(json.dumps({"op": op, **kwargs}) + "\n")
            process.stdin.flush()
            return json.loads(process.stdout.readline())

        try:
            state = json.loads(process.stdout.readline())
            assert state.get("actions") == list(actions), state
            yield call, state
        finally:
            process.stdin.close()


def check_geometry(call, steered):
    page = call("inspect", offset=0, limit=48)
    objects = page["objects"]
    # First four frame members, fork steerer, front and rear hub, in assembly order.
    seat, head, steerer, front, rear = [objects[i-1] for i in (1, 4, 19, 26, 31)]
    axis = head["basis"][1]
    assert dist(seat["basis"][1], axis) < 1e-9
    assert dist(steerer["basis"][1], axis) < 1e-9
    assert abs(axis[0]/axis[1] + 0.35) < 1e-9
    assert dist(steerer["position"], head["position"]) < 1e-9
    for hub, x in [(front, 1.3), (rear, -1.3)]:
        center = [a + 0.18*b for a, b in zip(hub["position"], hub["basis"][1])]
        assert dist(center, (x, 0, 0)) < 1e-9
    assert (abs(front["basis"][1][0]) > 0.1) == steered
    links = call("inspect", offset=page["total"]-100, limit=100)["objects"]
    assert sum(o["type"] == "roller-link" for o in links) == 88


def check_constraints(call):
    for field, expected in [
        ("bike.parts@[1].parts@[4].thing.location.xLoc", Fraction(-13, 10)),
        ("bike.parts@[2].parts@[1].parts@[1].diameter", Fraction(38, 100)),
        ("bike.parts@[3].parts@[1].parts@[1].diameter", Fraction(9, 100)),
    ]:
        reply = call("query", expression=f"(.affine {field} 1 0)")
        assert reply["status"] == "complete" and Fraction(reply["result"]) == expected, (field, reply)
    positives = [
        "material-overlap-witness(test-support,test-rim,test-witness,1/2,23/26,1/250)",
        "test-separated-drive(1/4,3/4,0)",
        "{registered-link(87)}", "rear-seat(0,7,0,0,7)",
        "front-seat(29,0,7/8,1/48,7/8)", "moving-seats(189/2,9/4,27/4)",
        "fixed-offset(material-link(87,1)@[2],material-link(0,1)@[1],{0 0 0})",
        "fixed-offset(material-link(0,-1)@[1],pitch-site(87),{0 0 0})",
    ]
    for expr in positives:
        reply = call("check", expression=expr)
        assert reply.get("passed"), (expr, reply)
    invalid = {
        "test-obstructed-drive(0,_,_)": "Inconsistent linear",
        "test-obstructed-drive(1/4,_,_)": "Inconsistent linear",
        "link-pitch-fit(pitch-site(87),pitch-site(1))": "Disjoint numeric",
        "front-seat(29,1,0,0,0)": "Incompatible scalar",
        "rear-seat(1,8,0,0,8)": "Disjoint numeric",
        "front-pocket(29,1)": "Disjoint numeric",
        "pitched-drive({1/4 3/4 0},10.5)": "Incompatible scalar",
        "rake-check(prototype-junctions,front-axle)": "Incompatible scalar",
    }
    for expr, error in invalid.items():
        reply = call("check", expression=expr)
        assert error in reply.get("error", ""), (expr, reply)


def check_stroke(call, start, delta, steps, guards):
    previous = [str(start), str(3*start), str(3*start)]
    options = {}
    if delta < 0:
        options["trajectory"] = "pitched-step({" + " ".join(previous) + "},-1/4)"
    state = call("propose", previous=previous, steps=steps, **options)
    anchors = state["anchors"]
    assert len(anchors) == 13 and state["motion_function"] == "pitch-progress"
    for i, row in enumerate(anchors):
        turn = start + delta * i/12
        assert Fraction(row["exact_seconds"]) == Fraction(i, 5)
        assert row["turns"] == list(map(str, [turn, 3*turn, 3*turn]))
    mid = call("sample", seconds=0.3, exact_seconds="3/10")
    turn = start + delta/8
    assert mid["displayed_turns"] == list(map(str, [turn, 3*turn, 3*turn]))
    assert mid["endpoint_turns"] == anchors[-1]["turns"]
    for guard in guards:
        readings = [row["turns"] for row in anchors] + [mid["displayed_turns"]]
        for turns in readings if "$state" in guard else [previous]:
            expr = guard.replace("$state", "{" + " ".join(turns) + "}")
            result = call("check", expression=expr)
            assert result.get("passed"), (expr, result)
    return Fraction(mid["endpoint_turns"][0])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("worker", type=Path)
    parser.add_argument("bicycle_surfaces", nargs="?", type=Path,
                        help="Legacy argument. Tube surfaces now load from World.")
    args = parser.parse_args()
    binary = args.worker.resolve()
    with TemporaryDirectory() as directory:
        public = Path(directory) / "public"
        shutil.copytree(WORLD / "public", public)
        for name in (SCENE, "bicycle-scenes.pr"):
            shutil.copyfile(EXPERIMENTS / name, public / name)
        with worker(binary, public) as (call, state):
            check_geometry(call, steered=False)
            check_constraints(call)
            start = Fraction(0)
            for steps, delta in enumerate([Fraction(1, 4), Fraction(1, 4), Fraction(-1, 4)]):
                start = check_stroke(call, start, delta, steps, state["checks"])
        scene = public / SCENE
        scene.write_text(scene.read_text().replace("assembly:{raked-bike(0)}", "assembly:{raked-bike(1)}"))
        with worker(binary, public) as (call, _):
            check_geometry(call, steered=True)
    print("Passed chain, engagement, interference, steering and three signed 13-state strokes.")


if __name__ == "__main__":
    main()
