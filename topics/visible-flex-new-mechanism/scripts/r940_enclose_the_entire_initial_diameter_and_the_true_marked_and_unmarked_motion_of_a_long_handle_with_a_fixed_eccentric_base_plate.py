"""Whole-body support widths and exact meridian tests for a stationary eccentric plate and moving elbow."""
import importlib
import json
import math
import sys
from pathlib import Path

import numpy as np
from flint import arb, ctx

base = importlib.import_module('r940_certify_the_whole_hard_diameter_marked_chord_and_every_signed_cross_pair_of_two_long_tilted_polar_handles')
S = base.S


def high(x):
    return math.nextafter(float(x.upper()), math.inf)


def low(x):
    return math.nextafter(float(x.lower()), -math.inf)


def arational(n):
    return arb(n)/1000


def ring(cx,cz,ax,az,ay):
    return (cx,cz,ax,az,ay)


def make(turns,cfg,row):
    b,s,H,l,Rc,Rf,rn,ro=map(arational,row)
    X,Y,G,L=turns[0];U,V,W,Lo=turns[1];n=cfg['stations']
    cs=[q.cos() for q in G];sn=[q.sin() for q in G]; c=Y[-1]
    a=rn*c;hole=a+c*Rf;zf=c*Rf;xe=c*Rc;ze=H-xe
    if not (s+hole<b and ze>zf and H-(a+1)>zf and min(low(Rf),low(rn),low(ro),low(Rc-a))>1 and l>a):
        return None
    rings=[];ar=arb(0);pi=arb.pi()
    # Rings in the convex hull suffice for an upper diameter certificate.
    # The whole planar region with its eccentric hole lies in its outside disk.
    for u,v in zip(U,V):rings.append(ring(s,-ro*v,b+ro*u,ar,b+ro*u))
    # The bottom disk is in the convex hull of its true rim.
    for u,v in zip(X,Y):
        rad=hole-Rf*u
        rings.append(ring(ar,Rf*v,rad,ar,rad))
    rings.extend([ring(ar,w,a,ar,a) for w in (zf,ze)])
    for x,y,ct,st in zip(X,Y,cs,sn):
        rings.append(ring(Rc*y,ze+Rc*x,a*ct,-a*st,a))
    for off,rho in [(ar,a)]+[(l-a+rn*x,a-rn*y) for x,y in zip(X,Y)]:
        rings.append(ring(xe+off,H,ar,-rho,rho))
    # Straight lines, disks, and exact round cylinders attain their support
    # maximum at one of their two ends. Curved station spacing is bounded by
    # the true meridional Cartesian speed; elbow includes the rotating radius.
    ds=max(high(ro*Lo/n),high(Rf*L/n),high((Rc+a)*L/n),high(rn*L/n))
    st=np.array([[base.approx(a) for a in r] for r in rings],dtype=np.int64)
    if np.max(abs(st))>=8*S:raise ArithmeticError('coordinate domain')
    # Outer generators and section points on the initial and final inner cap.
    xf=[xe,xe+l-a]+[xe+l-a+rn*x for x in X[1:]]
    rf=[a,a]+[a-rn*y for y in Y[1:]]
    # Travel from the right side of the static outer opening to each true
    # same-material inner meridian point. Ref arclength includes every inner bend.
    cut=s+b-hole+Rf*L+ze-zf+Rc*L-a*pi/2
    ll=[cut,cut+l-a]+[cut+l-a+rn*L*i/n for i in range(1,n+1)]
    no=len(U)
    innerX=base.itab(xf);innerR=base.itab(rf);iH=base.approx(H)
    mount=base.itab([s+b+ro*u for u in U]);mountZ=base.itab([-ro*v for v in V])
    outerL=base.itab([ro*Lo*j/n for j in range(no)])
    initL=base.itab(ll)
    ck=arb(1)/S
    records=[]
    for phase,cosf,sinf in [('pi',-1,0),('halfpi',0,1),('zero',1,0)]:
        # The candidate routes are ordinary paths on the true INITIAL closed surface.
        # Corresponding final hard location is (-x, -rho sin(alpha), H-rho cos(alpha)).
        d0=base.norm_floor((innerX[:,None]-mount)**2+(iH-innerR[:,None]-mountZ)**2)
        d1=base.norm_floor((-innerX[:,None]-mount)**2+(iH-cosf*innerR[:,None]-mountZ)**2+(sinf*innerR[:,None])**2)
        # Each true endpoint of a distance estimate is within 4*32/S per
        # vector; each arclength has error <=32/S. 512/S covers all sums.
        Z=initL[:,None]+outerL
        amp_idx=np.unravel_index(np.argmax(d1-d0),d0.shape)
        far_idx=np.unravel_index(np.argmax(d1),d1.shape)
        # Entire graph of path vs displacement, two independent sides.
        ratio=((d1-512)/(Z+512))**2
        crit=np.unravel_index(np.argmax(ratio),d0.shape)
        u=(arb(int(Z[crit]+512))/S).upper(); lo_dist=(arb(int(d1[crit]-512))/S).lower()
        erg=(lo_dist**2-u**2)/(lo_dist**2+u**2)
        amp=arb(int((d1-d0)[amp_idx]-512))/(2*S)
        dmax=arb(int(d1[far_idx]-512))/S
        records.append(dict(phase=phase,marked=low(amp),last_chord=low(dmax),required_eps=low(erg),
                            witness=[int(v) for v in crit],initial_path=high(u),final_chord=low(lo_dist)))
    return st,ds,records,dict(a=high(a),edge=low(b-s-hole),vertical=low(ze-zf),
                high_separation=low(H-a-1-zf),min_elbow_radius=low(Rc-a),
                exact_bend_stretch=high(((Rc+a)/(Rc-a))**2))


def directions(m):
    pi=arb.pi()
    v=[]
    # Width is unchanged under w->-w. The closed body is y-reflection
    # symmetric, so theta in [0,pi/2], azimuth in [0,pi] cover all widths.
    for j in range(m+1):
        theta=pi*j/(2*m);sn=theta.sin();cs=theta.cos()
        for k in range(m+1):
            w=pi*k/m
            v.append([base.approx(q,2) for q in [sn*w.cos(),sn*w.sin(),cs]])
    gamma=3*pi/(4*m)
    return np.array(v,dtype=np.int64),gamma.cos()


def diameter(st,ds,direc):
    vec,cosmin=direc;largest=0;idx=None
    cx,cz,ax,az,ay=np.asarray(st).T
    for i in range(0,len(vec),80):
        xx,yy,zz=vec[i:i+80].T[:,:,None]
        center=(xx*cx+zz*cz)//S
        p=(xx*ax+zz*az)//S;q=(yy*ay)//S
        radius=base.norm_floor(p*p+q*q)
        widths=(center+radius).max(1)-(center-radius).min(1)
        j=int(np.argmax(widths))
        if int(widths[j])>largest:
            largest=int(widths[j]);idx=i+j
    # Per direction/projection each rounded ring component differs by 32/S,
    # direction entries by 2/S, coordinate magnitudes <8. The center dot
    # error is <99/S; the two radius components have errors <99/S and
    # <50/S, and the integer sqrt contributes <1/S. 512/S covers both ends.
    return high((arb(largest+512)/S+base.binary(ds))/cosmin),idx


def run(cfg,out):
    ctx.prec=120;out.mkdir(exist_ok=True,parents=True)
    n=cfg['stations'];q=cfg['quadrature']
    turns=[base.turn(arb.pi()/2,n,q),base.turn(arb.pi(),n,q)]
    dir0=directions(cfg['directions']);res=[]
    for j,row in enumerate(cfg['cases']):
        v=make(turns,cfg,row)
        if v is None:continue
        st,ds,rec,marg=v;D,idx=diameter(st,ds,dir0)
        ans=dict(parameters_milli=row,diameter_upper=D,diameter_direction=idx,meridian_spacing=ds,
                 signed_margins=marg,hard=rec,hausdorff_lower=min(x['last_chord'] for x in rec)/2-D/2)
        res.append(ans)
        print('TRUE_ECCENTRIC_SOLID',json.dumps(ans),flush=True)
        np.savez_compressed(out/f'actual-eccentric-stations-{j}.npz',rings=st,
                        parameters_milli=np.asarray(row),directional_nodes=dir0[0],scale=S)
        (out/'continuation.json').write_text(json.dumps(res,indent=1)+'\n')
    if not res:raise ArithmeticError('no actual compact solid under construction inequalities')


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
