"""Enclose the periodic negative shoulder, including angular propagation and world support."""
import json
import math
import sys
from pathlib import Path

import numpy as np
from flint import arb, ctx

ctx.prec = 160
P = arb.pi()
Z = arb(0)
O = arb(1)
Q = lambda a, b: arb(a) / b
cut0 = P / 2 - 1 - Q(1,100)
cut1 = P - 1 + Q(1,100)
gap = P - cut1 + cut0
join = 3 * P / (8 * (Q(14,5) - Q(1,4)))


def interval(a, b):
    return arb(a).union(arb(b))


def clamp(v):
    return v.max(Z).min(O)


def one_arc(u, side, branch):
    x = P - u if side else u
    v = (x - join + Q(1,50)) * 25
    t = clamp(v)
    step = t*t*t*(10-15*t+6*t*t)
    kg = Q(14,5) - Q(51,20)*step
    ang = Q(14,5)*x-Q(51,500)*(t*t*t*t*(Q(5,2)-3*t+t*t)+(v-1).max(Z))
    if v >= 1:
        ang = x/4+Q(51,20)*join
    if side:
        ang = P - ang
    e = clamp((u-Q(1,20))/Q(3,10))
    y = e*(1-e)
    ang += Q(32,5)*y*y*y*y
    kg += Q(256,3)*y*y*y*(1-2*e)
    if branch != 1:
        t = clamp((u+(P if branch==0 else Z)-cut1)/gap)
        y = t*(1-t)
        ang += Q(1,16)*y*y*y*y*y
        kg += Q(5,16)*y*y*y*y*(1-2*t)/gap
    kg = kg.intersection(interval(Q(249,1000),Q(3135,1000)))
    return -ang.sin(), ang.cos(), kg


def data(u, side):
    parts = []
    for i, (a, b) in enumerate(((Z,cut0),(cut0,cut1),(cut1,P))):
        box = interval(a,b)
        if u.overlaps(box):
            parts.append(one_arc(u.intersection(box),side,i))
    return tuple(merge(c) for c in zip(*parts))


def merge(values):
    out = values[0]
    for v in values[1:]:
        out = out.union(v)
    return out


def lower(v):
    return math.nextafter(float(v.lower()), -math.inf)


def upper(v):
    return math.nextafter(float(v.upper()), math.inf)


def waist(count):
    h = P/count
    rows = [data(interval(i*h,(i+1)*h),i>=count//2) for i in range(count)]
    positions = [(Z,Z)]
    for tx,ty,k in rows:
        x,y = positions[-1]
        positions.append((x+h*tx,y+h*ty))
    center = tuple(v/2 for v in positions[-1])
    bounds = []
    for (x,y), (tx,ty,k) in zip(positions,rows):
        x=x-center[0]+interval(Z,h)*tx
        y=y-center[1]+interval(Z,h)*ty
        su=ty*x-tx*y
        b=tx*x+ty*y
        bounds.append([lower(k),upper(k),lower(su),upper(su),upper(abs(b)),
                       upper(x*x+y*y+Q(1,40)**2)])
    def radius(i):
        x,y = (a-b for a,b in zip(positions[i],center))
        return (x*x+y*y).sqrt()
    return np.array(bounds).T, lower(radius(0)-radius(count//2))


def evolve(j,p,k,h):
    if k==0:
        return j+h*p,p
    co=(k*h).cosh()
    si=(k*h).sinh()
    return co*j+(si/k)*p,k*si*j+co*p


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    dst=Path(sys.argv[2])
    dst.mkdir(parents=True,exist_ok=True)
    N,M=cfg["angles_per_half"],cfg["meridian_steps"]
    final=Q(*cfg["depth"])
    rate=Q(*cfg["plateau"])
    eta=Q(*cfg["birth"])
    ea=Q(*cfg.get("angle_radius",[0,1]))
    ek=Q(*cfg.get("curvature_radius",[0,1]))
    dr=Q(*cfg.get("relative_birth_profile_envelope",[0,1]))
    greatest_rate=rate*(1+dr)
    least_curvature=Q(249,1000)-ek
    greatest_curvature=Q(3135,1000)+ek
    h=final/M
    hh=upper(h)
    ring0,marked=waist(N)
    kl,kh,sl,su,bl,diam=ring0
    assert np.sqrt(diam.max())<1.42
    # A centered primitive is minus half the integral of its tangent over a half-period.
    displacement=P*ea/2
    scalar_change=upper(displacement+Q(142,100)*ea)
    if ea!=0 or ek!=0:
        kl=np.nextafter(kl-upper(ek),-np.inf)
        kh=np.nextafter(kh+upper(ek),np.inf)
        sl=np.nextafter(sl-scalar_change,-np.inf)
        su=np.nextafter(su+scalar_change,np.inf)
        bl=np.nextafter(bl+scalar_change,np.inf)
        radius=np.nextafter(np.nextafter(np.sqrt(diam),np.inf)+upper(displacement),np.inf)
        diam=np.nextafter(radius*radius,np.inf)
        marked=math.nextafter(marked-upper(2*displacement),-math.inf)
    assert np.sqrt(diam.max())+upper(final)<1.99
    lo,hi=kl.copy(),kh.copy()
    b=bl.copy(); af=np.full(N,upper(Q(1,40)))
    hs=sl.copy(); hu=su.copy(); hb=bl.copy()
    ha=np.zeros(N); nv=np.zeros(N); tz=np.zeros(N)
    lowJ=upJ=O; lowP=upP=Z; travel=weak=Z
    ring=0; sample=[]; nmax=0.
    def up(x):
        return np.nextafter(x,np.inf)
    def down(x):
        return np.nextafter(x,-np.inf)
    def times(a,b):
        return up(a*b)
    def plus(a,b):
        return up(a+b)
    def add(t,rhs):
        return plus(t,times(hh,rhs))
    for i in range(M):
        ka=rate*(1-dr)*(1-(-i*h/eta).exp())
        kb=greatest_rate*(1-(-(i+1)*h/eta).exp())
        oldP=lowP; oldJ=lowJ
        lowJ,lowP=evolve(lowJ,lowP,ka,h)
        upJ,upP=evolve(upJ,upP,kb,h)
        assert upP<least_curvature
        pp=upP*upP
        travel+=h*kb/((least_curvature**2-pp).sqrt())
        weak+=h*ka/((Q(1,4)**2-oldP*oldP).sqrt())
        new_ring=int(math.ceil(upper(travel*N/P)))+1
        while ring<new_ring:
            ring+=1
            lo=np.minimum(lo,np.minimum(np.roll(kl,ring),np.roll(kl,-ring)))
            hi=np.maximum(hi,np.maximum(np.roll(kh,ring),np.roll(kh,-ring)))
        d=upper(kb)
        lower_den=down(np.sqrt(down(down(lo*lo)-upper(pp))))
        maxp=up(upper(upJ)/lower_den)
        upper_den=up(np.sqrt(up(up(hi*hi)-lower(oldP*oldP))))
        minp=down(lower(oldJ)/upper_den)
        n=times(times(d,d),maxp)
        m=up(times(d,up(maxp-minp))/down(maxp+minp))
        nmax=max(nmax,float(n.max()))
        # All X have |X|<2 by the initial enclosure and the unit meridian speed.
        # These whole-step derivative enlargements hold before updating the end values.
        bstar=add(b,3.); sstar=add(su,4.)
        b=add(b,times(m,sstar))
        su=add(su,times(m,bstar))
        anew=add(af,plus(1.,times(n,sstar)))
        diam=add(diam,times(2.,anew)); af=anew
        nv=add(nv,n);tz=add(tz,times(m,nv))
        bs=add(hb,3.);ss=add(hu,4.)
        ha=add(ha,plus(times(nv,nv),times(n,ss)))
        hb=add(hb,plus(times(m,ss),tz))
        hu=add(hu,plus(nv,times(m,bs)))
        hs=down(hs-times(hh,plus(times(m,bs),times(n,ha))))
        if (i+1)%(M//8)==0:
            sample.append([i+1,lower(weak),upper(travel),float(up(2*up(np.sqrt(diam.max())))),
                           float(hs.min()),nmax])
    # Fixed single positive diagonal matrix, vertical weight one hundredth.
    support=down(down(hs.min()-upper((Q(1,40)+final)/100))-upper(Q(71,250)))
    kout=greatest_curvature
    # N_vertical' <= m |T_vertical| - n_min V_vertical throughout.
    pmax=upJ/(least_curvature**2-upP*upP).sqrt()
    turn=greatest_rate*greatest_rate*pmax*final
    sign=turn.cos()/kout-pmax*greatest_rate*greatest_rate*final*final/2
    assert sign>0 and turn<1
    assert max(np.max(kh),nmax)<4 and marked>.85
    assert hs.min()>upper(Q(1,40)+final)
    report=dict(angles=N,steps=M,weak_travel_lower=lower(weak),weak_half=upper((cut1-cut0)/2),
       max_initial_cone_travel=upper(travel),max_meridian_negative_abs=nmax,whole_positive_max=upper(kout),
       J_bounds=[lower(lowJ),upper(upJ)],Jprime=[lower(lowP),upper(upP)],
       inward_vertical_sign_margin=lower(sign),diam=sample[-1][3],inner_support=support,
       signed_quarter_marker=marked,history=sample)
    (dst/"whole-periodic-geometric-enclosure.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report),flush=True)
    assert weak>(cut1-cut0)/2 and support>0 and report["diam"]<2.84
    assert max(upper(kout),nmax)*.284<1 and 3*2.84/10<marked


if __name__=="__main__":
    main()
