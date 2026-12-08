"""Enclose full off-axis lengths for the entire four-control arclength root box, preserving the physical polynomial pieces."""
from fractions import Fraction as Rat
from itertools import product
from math import comb
from pathlib import Path
import json
import sys

import numpy as np
from flint import arb, arb_poly, ctx

from joined_material import member
from exact_axial_brackets import binary,ball,knot_vector,piece_list,spline_piece,enclosure


def scalar(z, residue, irrational):
    a,b=binary(z.real),binary(z.imag)
    if residue%2 != int(irrational):
        return Rat(0)
    return (a,a-b,-b,-a-b,-a,-a+b,b,a+b)[residue]


def principal(C,co,scale,k,irrational):
    nk=C.shape[1]
    P=[[Rat(0)]*(nk+8) for _ in range(3)]
    for n in range(nk):
        for j in range(5):
            for d in range(3):
                val=scalar(C[j,n,d],n*k%8,irrational)*(1 if n in (0,nk-1) else 2)
                for t in range(j+1):
                    P[d][n+2*t] += val*(-1)**t*comb(j,t)
    data=[]
    for n,row in enumerate(co):
        q=[]
        for i,v in enumerate(row):
            factor=(2 if n else 1)*binary(scale[n,i])
            if (not n and i<2) or (n in (1,2) and not i):
                factor=Rat(0)
            q.append([factor*scalar(z,n*k%8,irrational) for z in v])
        data.append(q)
    return [arb_poly([ball(v) for v in a]) for a in P],data


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());base,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    ctx.prec=224
    with np.load(member(base/str(cfg['parent_archive']),cfg['parent_member'])) as z:
        C,co,S,Y=[z[k] for k in ('parent_fourier','added_bspline','scale','axis_control_coefficients')]
        parts=int(z['parts'])
    rk=knot_vector(parts);ck=knot_vector(14);zeros=0*Y[0];inv=1/arb(2).sqrt();diagnostics=[]
    for k in (1,3,5,7):
        layers=[]
        for irr in (False,True):
            main0,data=principal(C,co,S,k,irr)
            layers.append(piece_list(main0,data,zeros,Rat(0),rk,ck))
        arcs=[]
        for terms,twin in zip(*layers):
            lo,hi,F=terms
            if (lo,hi)!=twin[:2]:
                raise ValueError('polynomial partitions disagree')
            fixed=[f+inv*t for f,t in zip(F,twin[2])]
            center=(lo+hi)/2
            keys=sorted(set(ck));j=next(i for i in range(len(keys)-1) if keys[i]**2 < center < keys[i+1]**2)
            B=spline_piece(ck,(keys[j]+keys[j+1])/2)[3:-3]
            controls=[]
            for idx in ((k//2)%4,(k//2+1)%4):
                controls.append([arb_poly([ball(sum(binary(Y[idx,i,d])*b[v] for i,b in enumerate(B))/4) for v in range(4)]) for d in range(3)])
            arcs.append((lo,hi,fixed,controls))
        price=[]
        for a,b in product((Rat(9,10),Rat(11,10)),repeat=2):
            pieces=[(lo,hi,[f+ball(a)*c0+ball(b)*c1 for f,c0,c1 in zip(F,D[0],D[1])]) for lo,hi,F,D in arcs]
            lo,hi,E,m=enclosure(pieces,512)
            price.append(dict(controls=[str(a),str(b)],length=[str(lo),str(hi)],energy_upper=str(E),chord_speed_lower=str(m)))
        upper=max(arb(v['length'][1]).upper() for v in price)
        eps=(ball(Rat('5.60846617'))**2-upper**2)/(ball(Rat('5.60846617'))**2+upper**2)
        # The target is fixed here. A single cap with (1-eps)g <= G has
        # sqrt(1-eps) L_g as a lower bound for every pole-to-rim path.
        eps_single=1-(upper/ball(Rat('5.60846617')))**2
        report=dict(angle_k=k,vertices=price,box_length_upper=str(upper),
                    fixed_target_symmetric_single_state_floor=str(eps_single),
                    two_state_ratio_floor_at_known_true_reference_length=str(eps))
        diagnostics.append(report)
        print('ENTIRE_FOUR_AMPLITUDE_BOX_AT_ONE_REAL_OFF_AXIS_MATERIAL_CURVE',json.dumps(report),flush=True)
    if not all(arb(x['box_length_upper'])<ball(Rat('5.60846617')) for x in diagnostics):
        print('NOT_ALL_FOUR_DIAGONALS_GIVE_STRICT_SHORT_PATHS',flush=True)
    count=sum(arb(x['box_length_upper'])<ball(Rat('5.60846617')) for x in diagnostics)
    print('DIRECTED_NUMBER_OF_OFF_AXIS_SHORT_PATHS_FOR_THE_ENTIRE_FOUR_ROOT_BOX',count,flush=True)
    (out/'four-oblique-world-curves-over-the-whole-four-parameter-length-box.json').write_text(json.dumps(diagnostics))


if __name__=='__main__':
    main()
