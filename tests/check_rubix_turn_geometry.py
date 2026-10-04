#!/usr/bin/env python3
"""Check generated turn relations independently of the engine.

This verifies finite geometry only. check_rubix_turns.cpp exercises Proteus.
"""
from pathlib import Path
import re
from check_rubix_cube import coordinates, description, transform, close, NORMALS

AXES=((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))
FACE_COLORS=dict(zip(('front','back','up','down','left','right'),('red','orange','white','yellow','blue','green')))

def rotate(point, normal, cw):
    # Integral Rodrigues formula for a quarter turn about a coordinate axis.
    x,y,z=point;a,b,c=normal
    cross=(b*z-c*y,c*x-a*z,a*y-b*x)
    parallel=a*x+b*y+c*z
    return tuple(normal[i]*parallel+(-1 if cw else 1)*cross[i] for i in range(3))

def read_model(root):
    pieces={};addresses={};face=None
    for line in (root/'public/Things/rubixCube.pr').read_text().splitlines():
        if re.match(r'\s+(?:center|edge|corner)-cube:',line):
            pieces[description(line)]=tuple(round(x/1.1) for x in coordinates(line,'Loc'))
        elif 'face:{face-color=' in line:
            color=re.search(r'face-color=(\w+)',line)[1]
            face=next(k for k,v in FACE_COLORS.items() if v==color)
        elif '=face-slot:' in line:
            direction=re.search(r'(\w+)=face-slot:',line)[1]
            addresses.setdefault(description(line),face+'.'+direction)
    text=(root/'public/Things/rubixTurns.pr').read_text()
    catalog=re.findall(r'\{axes:\{([1-6 ]+)\}, orientation:(\{[^}]+\})\}',text)
    frames=[tuple(map(int,a.split())) for a,_ in catalog]
    assert len(frames)==len(set(frames))==24
    for axes,(_,pose) in zip(frames,catalog):
        for i,local_axis in enumerate(axes):
            assert close(transform(AXES[local_axis-1],coordinates(pose,'Rot')),AXES[i])
    return {addresses[k]:p for k,p in pieces.items()},frames,text

def expected(state, positions, frames, verb):
    face=verb.removeprefix('rubix-').split('-')[0]
    cw=verb.endswith('-clockwise');normal=NORMALS[FACE_COLORS[face]]
    by_position={p:name for name,p in positions.items()};out=dict(state)
    for src,position in positions.items():
        if sum(a*b for a,b in zip(position,normal))!=1:continue
        dest=by_position[rotate(position,normal,cw)]
        old_frame,body=state[src]
        axes=frames[old_frame-1]
        new_axes=tuple(axes[AXES.index(rotate(axis,normal,not cw))] for axis in AXES)
        out[dest]=(frames.index(new_axes)+1,body)
    return out

def check(root):
    positions,frames,text=read_model(root)
    assert len(positions)==26
    for face,color in FACE_COLORS.items():
        normal=NORMALS[color]
        for direction,cw in (('clockwise',True),('counterclockwise',False)):
            name=f'rubix-{face}-{direction}'
            mapping=list(map(int,re.search(r'#'+name+r'-frames = \{([0-9 ]+)\}',text)[1].split()))
            assert sorted(mapping)==list(range(1,25))
            for i,axes in enumerate(frames):
                required=tuple(axes[AXES.index(rotate(axis,normal,not cw))] for axis in AXES)
                assert frames[mapping[i]-1]==required,(name,i)
            body=text.split('#'+name+' = ',1)[1].split('\n    }}',1)[0]
            routes=re.findall(r"rubix-([\w-]+)-slot:\{\s+occupant:%\?=%@\[1\]~rubix-placement:\{slot-name:'([^']+)'",body)
            assert len(routes)==9,(name,len(routes))
            for destination,source in routes:
                # Convert only the last separator: face-local direction names.
                destination=destination.rsplit('-',1);destination='.'.join(destination)
                assert positions[destination]==rotate(positions[source],normal,cw)
            seed={name:(i%24+1,name) for i,name in enumerate(positions)}
            out=seed
            for _ in range(4):out=expected(out,positions,frames,name)
            assert out==seed
    print('12 turn relations; 24 proper frames; 108 directional transfers; four-turn identities verified.')

if __name__=='__main__':check(Path(__file__).resolve().parents[1])
