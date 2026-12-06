"""Evaluate actual displacements on the prefix endpoint and tighten the original diameter."""
from fractions import Fraction as Q
import heapq
import json
import sys
from bisect import bisect_right
from pathlib import Path
import numpy as np
from flint import arb
import r940_certify_the_normal_tube_over_every_material_latitude_azimuth_and_time_of_the_actual_extended_capped_spindle_motion as u

h=u.h;A=h.A;I=h.I


def endpoint(K,C,nodes,s):
    q=list(map(lambda a:Q(float(a)),nodes))
    c=[]
    for i,a in enumerate(q):
        w=Q(1)
        for j,b in enumerate(q):
            if i!=j:w*=(s*s-b*b)/(a*a-b*b)
        c.append([A(w*(s/a)**(1 if n//2%2 else 2)) for n,j in u.FIELDS])
    return sum((C[:,i,:]*np.array(w,dtype=object) for i,w in enumerate(c)),np.zeros(C[:,0,:].shape,dtype=object))


def initial_rho(profile,a,b):
    t=h.arb_interval(A(a).sqrt().union(A(b).sqrt()))
    w0=h.arb_interval(A(1-b).sqrt().union(A(1-a).sqrt()))
    R=w0*profile.radial(a,b)[0]
    return (R.sq()+(h.arb_interval(profile.top)*t).sq()).sqrt()


def enclose_diameter(profile,K):
    todo=[];lower=0.;calls=0
    def insert(a,b):
        nonlocal lower,calls
        mid=(a+b)/2
        lower=max(lower,float(initial_rho(profile,mid,mid).l));calls+=1
        upper=float(initial_rho(profile,a,b).h)
        heapq.heappush(todo,(-upper,a,b))
    for a,b in zip(K,K[1:]):
        if a<b:insert(a,b)
    while -todo[0][0]-lower>3.e-6:
        upper,a,b=heapq.heappop(todo);m=(a+b)/2
        insert(a,m);insert(m,b)
        if calls>100000:raise ArithmeticError('initial radius interval did not converge')
    return -todo[0][0],lower,calls


def main(cfg,out):
    out.mkdir(exist_ok=True);K,C,_,_,world,q,az=u.read(cfg);f=h.Profile(cfg)
    s=Q(cfg['time'][1])
    with np.load(cfg['layer']) as data:C=endpoint(K,C,data['t'],s)
    r0,lr,calls=enclose_diameter(f,K)
    best=(0.,None);mark=(0.,None)
    for angle in (0,1):
        phi=arb.pi()*angle/2
        trig=[((n*phi).cos(),(n*phi).sin()) for n in u.MODES]
        for t in sorted(set([Q(0),Q(1)]+[Q(float(np.sin(v))) for v in q])):
            y=t*t
            j=min(len(K)-7,bisect_right(K,y)-1)
            co=h.cert.blossom(K,C,j,[y]*5)
            d=m=e=arb(0)
            tr=h.cert.unpack(co,A(t),A(1-y).sqrt())
            d,m,e=h.cert.combine(tr,trig)
            radius=h.arb_interval(A(1-y).sqrt())*f.radial(y,y)[0]+h.arb_interval(d)
            height=h.arb_interval(f.top*A(t)+e)
            length=(radius.sq()+height.sq()+h.arb_interval(m).sq()).sqrt()
            dl=h.cert.lo((d*d+m*m+e*e).sqrt())
            if length.l>best[0]:best=(float(length.l),[str(t),angle])
            if dl>mark[0]:mark=(dl,[str(t),angle])
    upper,which=h.cert.global_upper(K,C)
    # Three spatial/material reflections and the all-time embedding proof
    # identify the marked quotient with the pointwise displacement supremum.
    delta=float(h.down(best[0]-r0))
    data=dict(time=str(s),half_initial_diameter_upper=r0,half_initial_diameter_lower=lr,initial_boxes=calls,
              new_half_diameter_witness=best,unmarked_rigid_quotient_lower=delta,
              marked_lower=mark,marked_upper=upper,marked_upper_box=which)
    (out/'prefix_endpoint_geometry.json').write_text(json.dumps(data)+'\n')
    print('TRUE_PREFIX_ENDPOINT_GEOMETRY',json.dumps(data),flush=True)


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_bytes()),Path(sys.argv[2]))
