"""Two-center support on complete time intervals of the actual 79-ppm sphere.

Each time slice uses Bernstein convex hulls of the true positions and both
tangents. For each normalized angular panel and meridian cell the resulting
normal is the outward angular-tangent cross meridian-tangent. The last cell
uses the regular divided angular tangent supplied by the existing verifier.
"""
import sys
import json
import time
import multiprocessing as mp
from pathlib import Path
import numpy as np
import r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds as data
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import A,one,zero,c,q,panel,curves
from r940_position_jets_of_the_joint_72_real_controls_with_the_full_cubic_history import jets
C=A('.7');R=A('.31')
TWO=A(2)


def cross(v,u):
    return [v[(i+1)%3]*u[(i+2)%3]-v[(i+2)%3]*u[(i+1)%3] for i in range(3)]


def mid_split(block):
    rows=[block]
    while len(rows[-1])>1:rows.append([(x+y)/2 for x,y in zip(rows[-1],rows[-1][1:])])
    return [r[0] for r in rows],[r[-1] for r in rows[::-1]]


def bounds(row):
    low=min(r.lower() for r in row)
    high=max(r.upper() for r in row)
    return low.union(high)


def ranges(net):
    return [bounds(r) for r in net]


def hulls(boxes):
    return [bounds(x) for x in zip(*boxes)]


def support(box):
    p=[box[0],box[1],box[2]-C]
    N=cross(box[6:],box[3:6])
    T=sum(v*w for v,w in zip(p,N))
    M=sum(w*w for w in N)
    return T>0 and T*T>R*R*M


def section(controls,k,angle,rd=0):
    # Position scale is physical. Tangent vectors can use positive
    # meridian/angle normalizations independently of the normal inequality.
    rows=[]
    for P in controls:
        D=jets(P,k)
        rows.append([[x(angle)*(q.scale if j<3 else one) for x in qrow] for j,qrow in enumerate(D)])
    stats=[0,0]
    def test(ind,nets,d):
        rays=[ranges(row) for row in nets]
        if support(hulls(rays)):
            stats[0]+=1
            stats[1]=max(stats[1],d)
            return True
        if d>=6:return False
        split=[[mid_split(r) for r in row] for row in nets]
        return all(test(ind,[[p[side] for p in row] for row in split],d+1) for side in (0,1))
    # Each polynomial link is tested separately. Time control rows are
    # ordered as 44 affine vertices then 28 groups of four cubic controls.
    boxes=list(map(ranges,rows))
    tested=[list(range(i,i+2)) for i in range(43)]+[list(range(44+4*i,48+4*i)) for i in range(28)]
    bad=[]
    for j,ids in enumerate(tested):
        if support(hulls([boxes[n] for n in ids])):stats[0]+=1
        elif not test(j,[rows[n] for n in ids],0):bad.append(j)
    return bad,stats


def run(j):
    T=panel(j);rows=[]
    for k in range(102):
        _,aff,cub,_=curves(T,k,j)
        Q=aff+[P for group in cub for P in group]
        bad,stats=section(Q,k,c.unit)
        if bad:
            split=[]
            for center in (-one/2,one/2):
                failed,n=section(Q,k,center+c.unit/2)
                split+=failed
                stats[0]+=n[0];stats[1]=max(stats[1],n[1])
            bad=sorted(set(split))
        rows.append([k,bad,stats])
    print('CENTER_PANEL',j,len(rows),sum(len(z[1]) for z in rows),flush=True)
    return [j,rows]


def main():
    data.initialize(sys.argv[4])
    start=time.monotonic()
    which=list(map(int,sys.argv[5:]))
    with mp.get_context('fork').Pool(min(4,len(which))) as pool:rows=pool.map(run,which)
    fail=[[j,k,x] for j,v in rows for k,x,s in v if x]
    print('CENTER_TOTAL',json.dumps(dict(panels=which,cells=102*len(rows),failed=len(fail),examples=fail[:20],
          elapsed=time.monotonic()-start)),flush=True)
    Path('full-cap-center-panels.json').write_text(json.dumps(rows))
    if fail:raise RuntimeError('some time links remain unverified')
if __name__=='__main__':main()
