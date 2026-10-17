#!/usr/bin/env python3
"""Run real Proteus verbs and independently check cube geometry and render poses."""
import argparse
from pathlib import Path
import os
import subprocess
import sys
import tempfile


def verify(root, output):
    sys.path.insert(0, str(root/'tests'))
    from check_rubix_cube import transform
    sys.path.insert(0, str(root/'tools'))
    from generate_rubix_turns import model_data
    pieces, faces, canonical = model_data(root/'public/Things/rubixCube.pr')
    # Recover physical frames from the displayed orientation catalogue, rather
    # than reproducing the generator's frame-index permutation algorithm.
    import re
    source = (root/'public/Things/rubixVerbs.pr').read_text()
    catalogue = source.split('#rubix-turn-orientations = {', 1)[1].split('\n    }', 1)[0]
    angles = [tuple(float(x) for x in row) for row in re.findall(r'orientation:\{xRot:([^,]+), yRot:([^,]+), zRot:([^}]+)\}', catalogue)]
    axes = ((1,0,0),(0,1,0),(0,0,1))
    frames = [tuple(tuple(round(x) for x in transform(axis, pose)) for axis in axes) for pose in angles]
    assert len(frames) == len(set(frames)) == 24
    colors = dict(red='0', orange='30', yellow='55', green='110', blue='4', white='white')
    positions = {canonical[p].replace('.','-'): tuple(round(x/1.1) for x in pose[0]) for p,pose in pieces.items()}
    position_names = {pos:name for name,pos in positions.items()}
    initial = {canonical[p].replace('.','-'):(tuple(tuple(round(x) for x in transform(axis, pose[1])) for axis in axes), ','.join(colors[c] for c in p[1])) for p,pose in pieces.items()}
    normals = dict(red=(0,0,1),orange=(0,0,-1),white=(0,1,0),yellow=(0,-1,0),blue=(-1,0,0),green=(1,0,0))
    def rotate(vector, normal, clockwise):
        a,b,c=normal; x,y,z=vector
        parallel=a*x+b*y+c*z
        cross=(b*z-c*y,c*x-a*z,a*y-b*x)
        return tuple(normal[i]*parallel+(-1 if clockwise else 1)*cross[i] for i in range(3))
    def step(state, color, clockwise):
        normal=normals[color]; result=dict(state)
        for slot,pos in positions.items():
            if sum(a*b for a,b in zip(pos,normal)) != 1: continue
            orientation,stickers=state[slot]
            destination=position_names[rotate(pos,normal,clockwise)]
            result[destination]=(tuple(rotate(axis,normal,clockwise) for axis in orientation),stickers)
        return result
    actual={}; poses={}; work={}
    for line in output.splitlines():
        words=line.split()
        if not words: continue
        if words[0]=='STATE':
            _,label,n,slot,frame_id,stickers=words
            values=actual.setdefault(label,{}).setdefault(int(n),{})
            assert slot not in values
            values[slot]=(frames[int(frame_id)-1],stickers)
        elif words[0]=='POSE':
            _,label,n,slot,*values=words
            position=tuple(map(float,values[:3])); name=position_names[tuple(round(x/1.1) for x in position)]
            rendered=poses.setdefault((label,int(n)),{});assert name not in rendered
            rendered[name]=(position,tuple(map(float,values[3:6])),values[6],values[7])
        elif words[0]=='WORK':
            _,label,n,low,high=words;work[label]=tuple(map(int,(n,low,high)))
    assert 'VERBS_OK' in output
    assert len(actual)==16, len(actual)
    steps=0
    for label,states in actual.items():
        expected=initial
        assert states[0]==initial, (label,'initial')
        for n in range(1,len(states)):
            if label=='example' or label.startswith('mixed'):
                color,cw=('red',True) if n%2 else ('blue',False)
            else:
                color,kind=label.split('-');cw=kind=='four' or n==1
            expected=step(expected,color,cw)
            assert states[n]==expected, (label,n,[(k,states[n].get(k),v) for k,v in expected.items() if states[n].get(k)!=v][:2])
            steps+=1
        if label.endswith(('-inverse','-four')): assert expected==initial,label
        count,low,high=work[label]
        assert count==len(states)-1 and high<1000 and high<=2*low+64,(label,work[label])
    assert max(work['mixed'+str(n)][2] for n in (8,32,128)) <= 2*work['mixed8'][2]+64
    for (label,n),rendered in poses.items():
        assert len(rendered)==26
        for slot,(position,angles,stickers,surfaces) in rendered.items():
            assert all(abs(a*1.1-b)<1e-9 for a,b in zip(positions[slot],position))
            expected_frame,expected_stickers=actual[label][n][slot]
            assert stickers==expected_stickers,(label,n,slot,'stickers')
            body=stickers.split(',');expected_surfaces=[body[1] if len(body)>1 else 'gray','gray',body[2] if len(body)>2 else 'gray','gray',body[0],'gray']
            assert surfaces.split(',')==expected_surfaces,(label,n,slot,'surfaces',surfaces)
            for axis,expected_axis in zip(axes,expected_frame):
                assert max(abs(a-b) for a,b in zip(transform(axis,angles),expected_axis))<1e-8,(label,n,slot,'orientation')
    assert len(poses)==3
    print(f'12 verbs; {steps} evaluated turns; inverse/four-turn identities; mixed-face sequences; 78 projected cubies and 468 drawing surfaces verified.')
    print('Source recipes and definitions preserved; direct cached occurrences; backward/forward hits and cleared-prefix replay verified.')
    print('Mixed sequence frame ranges:', {k:v[1:] for k,v in work.items() if k.startswith('mixed')})


def main():
    root=Path(__file__).resolve().parents[1]
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--engine',type=Path,default=root.parent/'Proteus4-redesign')
    parser.add_argument('--output',type=Path,help='Verify an existing driver log')
    args=parser.parse_args()
    if args.output: verify(root,args.output.read_text());return
    engine=args.engine.resolve()/'SharedBuild'
    with tempfile.TemporaryDirectory(prefix='rubix-verbs-') as tmp:
        binary=Path(tmp)/'check-verbs'
        subprocess.run(['g++','-std=gnu++17','-O1',str(root/'tests/check_rubix_verbs.cpp'),'-I'+str(engine),'-L'+str(engine),'-Wl,-rpath,'+str(engine),'-lproteusGraph','-lgmp','-lgmpxx','-pthread','-o',str(binary)],check=True)
        env=os.environ.copy();env['LD_LIBRARY_PATH']=str(engine)
        result=subprocess.run([str(binary),str(root)],cwd=tmp,env=env,text=True,capture_output=True,timeout=240)
        if result.returncode:raise RuntimeError(result.stderr[-3000:])
        verify(root,result.stdout)


if __name__=='__main__':main()
