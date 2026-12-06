"""Test the required initial area without any reflection or coordinate restrictions on the chosen baseline."""
import json
from fractions import Fraction as Q
from pathlib import Path
import sys
import numpy as np
from flint import arb
import r940_certify_the_normal_tube_over_every_material_latitude_azimuth_and_time_of_the_actual_extended_capped_spindle_motion as m
import r940_enclose_the_unmarked_and_entire_marked_displacements_at_the_common_metric_prefix_endpoint_of_the_extended_spindle as geom

h=m.h;I=h.I;A=h.A


def radial(net,a,b):
    t=h.arb_interval(A(a).sqrt().union(A(b).sqrt()))
    w0=A(1-b).sqrt();w1=A(1-a).sqrt()
    W=[h.arb_interval((w0**j).union(w1**j)) for j in range(16)]
    val,dy=[part.hull(0) for part in net]
    def jet(i):
        d=val[:,i];e=2*t*dy[:,i]
        return d,e
    rows=[];k=0
    for n in m.MODES:
        slots=[]
        for order,sign,kind in ([(1,1,0),(0,0,1)] if n==0 else [(n-1,-1,0),(n+1,1,0),(n,0,1)]):
            f,fp=jet(k);k+=1
            if kind:f,fp=t*f,f+t*fp
            d=W[order+1]*fp;e=I(np.zeros_like(f.l))
            if order:e=order*W[order-1]*f;d=d-t*e
            slots.append((d,e,sign,kind))
        rows.append(slots)
    return rows


def tangents(rows,angles):
    n=len(angles[0][0].l);nz=rows[0][0][0].l.shape[0]
    P=[I(np.zeros((nz,n))) for c in range(3)];U=[I(np.zeros((nz,n))) for c in range(3)]
    for rid,parts in enumerate(rows):
        co,si=angles[rid]
        for d,e,s,k in parts:
            d=d[:,None];e=e[:,None]
            if k:P[2]=P[2]+d*co;U[2]=U[2]-e*si
            else:
                P[0]=P[0]+d*co;P[1]=P[1]+s*d*si
                U[0]=U[0]-e*si;U[1]=U[1]+s*e*co
    return P,U


def gram(p,u):
    return [m.norm2(p),m.dot(p,u),m.norm2(u)]


def floor_area(P,U,eps,angles):
    p=[[q[i] for q in P] for i in range(P[0].l.shape[0])]
    u=[[q[i] for q in U] for i in range(U[0].l.shape[0])]
    g=[gram(a,b) for a,b in zip(p,u)]
    best=np.zeros(angles)
    # The choices are fixed rational trial weights. Selecting the maximum
    # retains a true lower area estimate on the full closed source cell.
    for j,z,base in [(0,2,Q(2)),(1,2,Q(4,3)),(0,1,Q(3,2))]:
        for shift in (Q(-1,8),Q(-1,32),Q(0),Q(1,32),Q(1,8)):
            beta=base+shift;w=h.arb_interval(A(beta))
            C=[a-w*b for a,b in zip(g[z],g[j])]
            J=gram([a-w*b for a,b in zip(p[z],p[j])],[a-w*b for a,b in zip(u[z],u[j])])
            for power in range(-4,20):
                l=Q(2)**(-power)
                il=h.arb_interval(A(1/l))
                a,b,c=[v-il*w for v,w in zip(C,J)]
                den=h.arb_interval(1/(A(l)+(1+A(beta))*eps))
                det=a*c-b.sq()
                lb=(den*det.sqrt()).l
                positive=(a.l>0)&(c.l>0)&(det.l>0)
                best=np.maximum(best,np.where(positive,lb,0.))
    return best


def main(cfg,out):
    out.mkdir(exist_ok=True);K,C,_,_,_,_,_=m.read(cfg)
    with np.load(cfg['layer']) as data:nodes=[Q(float(x)) for x in data['t']]
    Ts=[Q(1,2),Q(3,4),Q(1)]
    E=np.stack([geom.endpoint(K,C,nodes,t) for t in Ts],axis=1)
    eps=2*A(Q(1,10**6))/(1-A(Q(1,10**6)))
    N=cfg['angular'];d=cfg['radial_depth'];angles=h.angles(N);area=arb(0);ledger=[]
    for j in range(5,len(K)-6):
        l,r=K[j:j+2]
        if r==l:continue
        c=np.stack([h.cert.blossom(K,E,j,[l]*(5-i)+[r]*i) for i in range(6)])
        dc=(c[1:]-c[:-1])*A(5/(r-l))
        stack=[(h.from_arb(c),h.from_arb(dc))]
        for _ in range(d):
            stack=[x for pair in stack for x in m.branch_net(pair)]
        aa=arb(0)
        for idx,part in enumerate(stack):
            a=l+(r-l)*idx/2**d;b=l+(r-l)*(idx+1)/2**d
            P,U=tangents(radial(part,a,b),angles)
            floor=floor_area(P,U,eps,N)
            aa+=8*arb.pi()/(2*N)*(A(b).sqrt()-A(a).sqrt())*sum((A(Q(float(v))) for v in floor),arb(0))
        area+=aa;ledger.append(h.cert.lo(aa))
    cert=json.loads(Path('baseline.json').read_bytes())
    witness=A(Q(cert['endpoint_field_upper']));length_area=h.cert.lo((area/(arb.pi()*A(Q(107,75)))).sqrt())
    result=dict(area_lower=h.cert.lo(area),baseline_diameter_lower_if_thick=length_area,
                allowed_diameter_upper=h.cert.hi(witness/A(Q(3,10))),
                necessarily_below_macro=bool(A(Q(length_area))>witness/A(Q(3,10))),
                sectors=N,radial_subdivision=2**d,positive_spans=sum(u>0 for u in ledger))
    (out/'unrestricted-baseline-area.json').write_text(json.dumps(dict(result,contributions=ledger))+'\n')
    print('UNRESTRICTED_BASELINE_AREA',json.dumps(result),flush=True)


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_bytes()),Path(sys.argv[2]))
