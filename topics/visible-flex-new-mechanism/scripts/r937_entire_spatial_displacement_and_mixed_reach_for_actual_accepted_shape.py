"""Certify all moving-to-stationary contacts of the actual accepted R937 shape when the bounds resolve.

Old controls are the true binary coefficients from the 15-accept state. The extra clamped B-spline
has the exact binary knots and coefficients from the accepted contact continuation. The older
polynomial source uses its canonical rational material coordinates as in R937. All computations
here concern a continuous reconstruction; the finite rounding of pointwise numpy operations is
not a model of the C2 surface.
"""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import comb
from pathlib import Path
import argparse, hashlib, io, json, zipfile
import numpy as np
from r894_certified_mass_energy_on_registered_tangent_boxes import I,hull,interval,wave
from r912_displaced_circular_meridian_and_folded_sheet import add,mul,atq,DRIFT
from r937_repair_the_actual_bvp_contact_and_curvature import read_current
from r937_continue_real_contact_and_fold_with_time_eliminated import recover

T=Q(4,5);END=Q(41,50);START=Q(1,25);SPAN=END-START;W=Q(1,1024)
ONE=(Q(1),);ZERO=(Q(0),)


def times(p,q):return tuple(q*x for x in p)
def sub(p,q):return add(p,times(q,-1))
def power(p,n):
    r=ONE
    for _ in range(n):r=mul(r,p)
    return r
def unit(t,a,b):return times(sub(t,(a,)),1/(b-a))


def controls(p,n):
    return [sum(p[k]*Q(comb(i,k),comb(n,k)) for k in range(min(i,len(p)-1)+1)) for i in range(n+1)]


def cut(p):
    mid=atq(p,Q(1,2))
    if mid<=0:return ZERO
    if mid>=1:return ONE
    return mul(power(p,4),add((35,),mul(p,add((-84,),mul(p,add((70,),times(p,-20)))))))


def radial_polys(a,b,knots):
    t=(a,b-a);mid=(a+b)/2
    region='bridge' if mid<T else 'return'
    start,stop=(START,T) if region=='bridge' else (T,END)
    v=unit(t,start,stop);v0=unit(t,START,END)
    switch=v0 if region=='bridge' else unit(sub((END,),t),0,END-T)
    gate=cut(times(sub(switch,(W,)),1/W))
    # Preserve the binary coefficient used by the old scientific writer; the caller
    # also encloses its exact 7/100 normalization at the end.
    amp=Q.from_float(.07)*64
    def env(x):return times(power(mul(x,sub(ONE,x)),3),amp)
    base=mul(gate,env(v0));local=mul(gate,env(v))
    @lru_cache(None)
    def cheb(i):
        x=sub(times(v0,2),ONE)
        if i==0:return ONE
        if i==1:return x
        return sub(times(mul(x,cheb(i-1)),2),cheb(i-2))
    @lru_cache(None)
    def radial(key):
        if key[0]=='world':return mul(base,cheb(key[1]))
        _,patch,n,i=key
        if patch!=region:return ZERO
        z=sub(times(v,n),(i,))
        if abs(atq(z,Q(1,2)))>=1:return ZERO
        return mul(local,power(sub(ONE,power(z,2)),3))
    @lru_cache(None)
    def bs(i,d):
        if d==0:return ONE if knots[i]<=mid<knots[i+1] else ZERO
        left=right=ZERO
        if knots[i+d]>knots[i]:
            left=mul(unit(t,knots[i],knots[i+d]),bs(i,d-1))
        if knots[i+d+1]>knots[i+1]:
            right=mul(sub(ONE,unit(t,knots[i+1],knots[i+d+1])),bs(i+1,d-1))
        return add(left,right)
    return radial,bs


def build(a,b,entries,qextra,knots,modes):
    radial,bs=radial_polys(a,b,knots)
    # Add Fourier coefficients of the physical modes *before* bounding any cell;
    # this retains shape cancellations between the source and the accepted correction.
    old=defaultdict(lambda:ZERO);extra=defaultdict(lambda:ZERO)
    for key,j,k,q in entries:
        r=radial(key)
        if r!=ZERO:old[j,k]=add(old[j,k],times(r,q))
    for i,row in enumerate(qextra):
        z=bs(i+3,3)
        if z==ZERO:continue
        for j,qq in zip(modes,row,strict=True):
            for k,c in enumerate(qq):
                if c:extra[j,k]=add(extra[j,k],times(z,c))
    keys=sorted(set(old)|set(extra))
    scale=Q(7,100)/Q.from_float(.07)
    result={}
    for key in keys:
        z,w=old[key],extra[key]
        p=add(z,w);p2=add(times(z,scale),w)
        c=controls(p,len(p)-1)+controls(p2,len(p2)-1)
        result[key]=hull(min(c),max(c))
    return result


def drift(t):
    x=max(Q(0),(t/Q(4,5)-Q(1,20))/(1-Q(1,20)))
    for a,b,co,_,_ in DRIFT:
        a,b=Q(a),Q(b)
        if a<=x<=b:return atq(co,(x-a)/(b-a))
    raise ValueError('outside the increasing original bridge clock')


def gap(a,b,dxy,dz):
    capz=Q(47,40);capr=Q(305,1000)
    if b<=T:
        # The radial support measurement is applied only far above the change to the
        # generalized cylinder. Everywhere the original height bound is independent of phi.
        z=Q(26,100)+b+Q(105,1000)+Q(35,10000)+dz
        f=drift(a)
        r=(Q(72,100)+f/10-(1-f)*(Q(55,100)+Q(1,80))-Q(1,100000)-dxy
           if a>=Q(3,5) else Q(0))
        # Use both reflected halves. The real upper surface z before all displacements
        # is positive, hence |z_corrected| <= z_original_upper + |delta z|.
    else:
        r=Q(4,5)-Q(1,100000)-dxy;z=Q(10)
    return (max(Q(0),r-capr)**2+max(Q(0),capz-z)**2)


def table(st,q,rawknots,modes,nr,na):
    knots=tuple(Q.from_float(float(x)) for x in rawknots);modes=tuple(map(int,modes))
    shape=[list(map(tuple,st['labels'])),list(map(Q.from_float,map(float,st['q'])))]
    if any(shape[1][:3]):raise ValueError('true geometric ports have changed')
    inside=set([START,T,END,START+SPAN*W,START+2*SPAN*W,END-(END-T)*W,END-2*(END-T)*W,Q(3,5)])
    inside.update(x for x in knots if START<x<END)
    entries=[]
    for z,c in zip(shape[0][3:],shape[1][3:],strict=True):
        if z[0]=='world':_,i,j,k=z;key=('world',i)
        elif z[0]=='local':
            _,reg,n,i,j,k=z;key=('local',reg,n,i)
            l,r=(START,T) if reg=='bridge' else (T,END)
            inside.update(l+(r-l)*Q(h,n) for h in (i-1,i+1) if 0<=h<=n)
        else:raise ValueError('unrecognized actual spatial mode')
        if c:entries.append((key,j,k,c))
    degree=len(knots)-4-6
    if q.shape!=(degree*len(modes),3):raise ValueError('different live B-spline basis')
    zz=[[[Q.from_float(float(h)) for h in row] for row in rad] for rad in q.reshape(degree,len(modes),3)]
    cuts=sorted(inside);cells=[];largest=Q(0);smallest=None
    for lo,hi in zip(cuts[:-1],cuts[1:],strict=True):
        for ir in range(nr):
            a=lo+(hi-lo)*Q(ir,nr);b=lo+(hi-lo)*Q(ir+1,nr)
            spins=build(a,b,entries,zz,knots,modes)
            for ia in range(na):
                p=Q(ia,na);v=Q(ia+1,na);delta=[interval(0) for _ in range(3)]
                for (j,k),co in spins.items():
                    trig=interval(1) if j==0 else wave(p,v,abs(j))[int(j<0)]
                    delta[k]+=co*trig
                xy=(delta[0].sq()+delta[1].sq()).sqrt().hi;dz=max(-delta[2].lo,delta[2].hi)
                d=(interval(xy).sq()+interval(dz).sq()).sqrt().hi;sep=gap(a,b,xy,dz)
                largest=max(largest,d);smallest=sep if smallest is None else min(smallest,sep)
                cells.append(dict(cell=list(map(str,(a,b,p,v))),displacement_upper=str(d),
                                  corrected_core_to_entire_static_squared_lower=str(sep)))
    # The moving and stationary marked caps and the straight waist are unchanged, and
    # the complete stationary-to-wing graphs have the Hessian bound proved in R937.
    D=Q(2919,1000)+2*(largest+Q(1,65536));tau=3*D/100
    held=Q(894,1000)-largest-Q(1,65536)
    # The opposite static cap has even greater vertical separation for wings. The
    # stationary-to-unchanged waist cases are covered by .26 versus 1.175.
    return dict(cells=cells,complete_radial_angular_cover=True,canonical=True,
                actual_shape_displacement_upper=str(largest),whole_motion_diameter_upper=str(D),
                global_required_radius_upper=str(tau),mixed_squared_distance_lower=str(smallest),
                full_mixed_both_signs_both_orders_all_times=bool(smallest>(2*tau)**2 and Q(86,10)*tau<1 and 2*tau<Q(9,10)),
                held_lower=str(held),original_move_gate=bool(held>3*D/10),
                entire_moving_to_moving_verified=False,whole_shell_metric_verified=False)


def main():
    ap=argparse.ArgumentParser();ap.add_argument('original',type=Path);ap.add_argument('parent',type=Path)
    ap.add_argument('output',type=Path);ap.add_argument('--radial',type=int,default=2);ap.add_argument('--angles',type=int,default=48)
    a=ap.parse_args();a.output.mkdir(parents=True,exist_ok=True)
    st,_=read_current(a.original);q,knots,modes,_,_=recover(a.parent)
    t=table(st,q,knots,modes,a.radial,a.angles);cells=t.pop('cells')
    src=a.output/'all-spatial-cells.json';src.write_text(json.dumps(cells,separators=(',',':'))+'\n')
    t.update(source_cartesian_15_accepts='46321831598',source_contact_scale_1_over_32='46326928039',
             cell_count=len(cells),cells_sha256=hashlib.sha256(src.read_bytes()).hexdigest())
    s=json.dumps(t,separators=(',',':'));(a.output/'summary.json').write_text(s+'\n');print(s,flush=True)


if __name__=='__main__':main()
