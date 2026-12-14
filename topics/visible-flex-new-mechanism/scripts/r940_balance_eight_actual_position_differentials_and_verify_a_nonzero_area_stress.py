"""Choose eight physical clocks, then verify the balanced Gram determinant with Arb."""
import json
import sys
from pathlib import Path

from flint import arb, arb_mat
import numpy as np
import r940_a_two_pose_obstruction_outside_eleven_regions_and_a_true_local_quartic_position_change as physical


def tangents(rows, x, f):
    A, one = physical.A, physical.one
    bern = [A(physical.c.comb(5,i))*f**i*(one-f)**(5-i) for i in range(6)]
    return [[sum(r*poly(x) for r,poly in zip(bern,row[k:k+6])) for k in range(0,36,6)] for row in rows]


def choose(jets):
    z = np.array(jets,dtype=float)
    z -= z[:1].copy()
    design = np.column_stack((np.ones(len(z)),z))
    u,sv,v = np.linalg.svd(design,full_matrices=False)
    left = v/sv[:,None]
    gram = np.array([[q[:3]@q[:3],q[:3]@q[3:],q[3:]@q[3:]] for q in z])
    rng = np.random.default_rng(61150)
    best,indices = -1.,None
    for _ in range(16000):
        subset = np.sort(rng.choice(len(z),8,replace=False))
        _,sval,vt = np.linalg.svd(u[subset].T,full_matrices=True)
        if sval[-1]<.0003:
            continue
        a = vt[-1]/np.linalg.norm(vt[-1],ord=1)
        q = a@gram[subset]
        merit = abs(q[0]*q[2]-q[1]*q[1])
        if merit>best:
            best,indices = merit,subset
    assert indices is not None
    return indices.tolist(),left


def verify(jets,pre):
    z = [[x-y for x,y in zip(row,jets[0])] for row in jets]
    B = arb_mat([[arb(1)]+row for row in z]).transpose()
    M = arb_mat([[arb(float(a)) for a in row] for row in pre])*B
    a = [(-1)**j*arb_mat([[M[i,k] for k in range(8) if k!=j] for i in range(7)]).det() for j in range(8)]
    unit = sum(abs(v) for v in a)
    if not unit>0:
        return arb(0)
    a = [v/unit for v in a]
    forms = [[sum(t*t for t in q[:3]),sum(v*w for v,w in zip(q[:3],q[3:])),sum(t*t for t in q[3:])] for q in z]
    A,B,C = [sum(w*q[k] for w,q in zip(a,forms)) for k in range(3)]
    return A*C-B*B


def main():
    physical.initialize(sys.argv[4])
    model = physical.quartics(physical.full(6),6,50)[2]
    positions = [link[0] for link in model]+[model[-1][-1]]
    assert len(positions)==72
    rows = [physical.m.derivs(P,50,False) for P in positions]
    x = -arb(306890212)/1000000000
    f = arb(103048978)/1000000000
    point = tangents(rows,x,f)
    idx,pre = choose(point)
    # Centering at the first selected clock changes the design by a unimodular
    # change of coordinates. Recompute the preconditioner for these eight clocks.
    z = np.asarray([point[i] for i in idx],dtype=float)
    design = np.column_stack((np.ones(8),z-z[:1]))
    _,sv,v = np.linalg.svd(design,full_matrices=False)
    pre = v/sv[:,None]
    basis = [rows[i] for i in idx]
    det = verify(tangents(basis,x,f),pre)
    assert abs(det)>0,det
    print('EIGHT_SIGNED_TIMES',idx,'DETERMINANT',str(det),'AREA_DENSITY',str(abs(det).sqrt()),flush=True)
    for exponent in range(4,15):
        delta = arb(1)/10**exponent
        box = arb(0,delta)
        det = verify(tangents(basis,x+box,f+box),pre)
        if abs(det)>arb(1)/10**9:
            result=dict(times=idx,local_angular_coordinate=str(x),radial_fraction=str(f),
                        half_width=str(delta),determinant=str(det),determinant_lower=str(abs(det).lower()),
                        density_lower=str(abs(det).sqrt().lower()),
                        position_source='C11, left material cell (6,50), original native derivative frame')
            print('BALANCED_STRESS_RECTANGLE',json.dumps(result),flush=True)
            Path('balanced-rectangle.json').write_text(json.dumps(result))
            return
    raise RuntimeError('No positive-width rectangle passed the determinant check.')


if __name__=='__main__':
    main()
