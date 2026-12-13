"""Check the working flanks against the assembled World parts and exact model readings."""
import argparse
from cmath import exp
from fractions import Fraction
from math import pi
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

from check_pitched_bicycle import WORLD, EXPERIMENTS, worker


def travel_pins(rest, hubs, fraction):
    """Independent reconstruction from measured pin centers and tooth counts."""
    pins = [a+(b-a)*fraction for a, b in zip(rest, rest[1:]+rest[:1])]
    for start, count, teeth, center in [(29,23,42,hubs[0]), (81,7,14,hubs[1])]:
        for k in range(start, start+count):
            pins[k] = center+(rest[k]-center)*exp(-2j*pi*fraction/teeth)
        for k, entering in [((start-1)%88, True), ((start+count)%88, False)]:
            a, b = rest[k], rest[(k+1)%88]
            derivative = -2j*pi/teeth*((b if entering else a)-center)
            t = fraction
            pins[k] += (derivative-(b-a))*(-t*t*(1-t) if entering else t*(1-t)**2)
    return pins


def numbers(call, rows):
    response = call("query", expression="clip://playback/coordinates {"+" ".join(rows)+"}")
    assert "turns" in response, response
    return [list(map(Fraction, row)) for row in response["turns"]]


def check(call):
    objects = []
    for offset in range(0,196,64):
        objects.extend(call("inspect", offset=offset, limit=64)["objects"])
    centers = lambda name: [complex(*o["position"][:2]) for o in objects if o["type"] == name]
    pins, pegs = centers("roller-link"), centers("sprocket-peg")
    assert len(pins) == 88 and len(pegs) == 56
    # The rear assembly is visited first in the public bike.
    rear, front = pegs[:14], pegs[14:]
    hubs = [sum(front)/42, sum(rear)/14]
    pitch = abs(pins[1]-pins[0])
    arms = numbers(call, ["{front-flank-arm rear-flank-arm}"])[0]
    worst_pitch, min_distance = 0., 1.
    for step in range(513):
        f = step/512
        moved = travel_pins(pins, hubs, f)
        for a,b in zip(moved,moved[1:]+moved[:1]):
            worst_pitch = max(worst_pitch, abs(abs(b-a)-pitch))
        for gear,(teeth,start,count,shift) in enumerate([(front,29,23,-1),(rear,81,7,0)]):
            hub = hubs[gear]
            rotated = [hub+(p-hub)*exp(-2j*pi*f/len(teeth)) for p in teeth]
            # Also test the unseated rollers against every peg.
            min_distance = min(min_distance,min(abs(a-b) for a in moved for b in rotated))
            for k in range(count):
                pin = moved[start+k]
                flank = pin-rotated[(k+shift)%len(teeth)]
                assert abs(abs(flank)-0.0195) < 3e-10
                lever = ((pin-hub).conjugate()*flank/abs(flank)).imag
                assert abs(lever - (-1 if gear==0 else 1)*float(arms[gear])) < 3e-10
    assert min_distance >= 0.0195-3e-10 and worst_pitch < 0.0042-0.004

    for travel in [Fraction(0),Fraction(1,4),Fraction(87,2),Fraction(-1,4),Fraction(705,8)]:
        forces = []
        for start in range(0,88,8):
            forces.extend(numbers(call,[f"pin-flank-forces({i},{travel},8)" for i in range(start,start+8)]))
        for gear,(entry,span,torque) in enumerate([(29,23,24),(81,7,8)]):
            for pin,load in enumerate(forces):
                u = (pin+travel-entry)%88
                weight = Fraction(max(0,min(1,u,span-u)),span-1)
                assert load[gear]*arms[gear] == torque*weight, (pin, gear, travel, load, weight)
            assert sum(row[gear] for row in forces)*arms[gear] == torque
    assert numbers(call,["pin-flank-forces(30,0,0)","pin-flank-forces(82,0,0)"]) == [[0,0],[0,0]]
    for gear, pin, peg, turn, force in [
        ("front", 29, 41, "1/84", 24/(44*arms[0])),
        ("rear", 81, 0, "1/28", 8/(12*arms[1])),
    ]:
        args = f"{pin},{peg},1/2,{turn},1/2,8"
        assert call("check", expression=f"{gear}-working-contact({args},{force})").get("passed")
        assert call("check", expression=f"{gear}-working-contact({args},0)").get("error")
    for expr in ["front-working-flank(29,41,1/2,1/84,1/2)", "rear-working-flank(81,0,1/2,1/28,1/2)"]:
        assert call("check",expression=expr).get("passed"), expr
    for expr in ["front-working-flank(29,0,1/2,1/84,1/2)", "rear-working-flank(81,1,1/2,1/28,1/2)"]:
        assert call("check",expression=expr).get("error"), expr
    print(f"88 pins, 56 teeth, 513 sub-pitch poses. Minimum center distance {min_distance:.9f} m. "
          f"Maximum pin offset in the plate eye {1000*worst_pitch:.3f} mm. Exact torque balance on both sprockets.")


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("worker",type=Path)
    args = parser.parse_args()
    with TemporaryDirectory() as temp:
        public = Path(temp)/"public"
        shutil.copytree(WORLD/"public",public)
        for name in ("bike.pr","bicycle-scenes.pr"):
            shutil.copyfile(EXPERIMENTS/name,public/name)
        with worker(args.worker.resolve(),public,scene="bike.pr",actions=()) as (call,state):
            check(call)
