"""Directed comparisons of every primary four-ball/bisector test on a new cropped roll."""
from functools import lru_cache
from pathlib import Path
import json
import sys

import numpy as np
from flint import arb, ctx
from r940_build_an_asymmetric_flat_u_disk_with_a_true_open_center_and_two_signed_mark_certificates import Directed, ar
from r940_evaluate_a_genuinely_nonround_moving_material_rim_and_its_common_straight_side import Boundary,BourStrip,prove
from r940_enclose_the_finite_mixed_bour_finger_on_a_complete_thick_moving_surface import exact_rectangle,transfer


def convex_shadow(pg):
    P=[list(map(ar,p)) for p in pg['material_vertices_ccw']]
    lo=ar('-4.112');hi=ar('3.89')
    for x,y in P:
        assert x*x+y*y<lo**2
        if x>0:assert x*x+y*y<hi**2
        elif y<0:assert -y<hi
    return lo,hi


def small_separations():
    # sin^2(min(t,pi/2))-1/4 <= t^2/2 for every t>=0.
    for i in range(512):
        t=arb.pi()*(ar(2*i+1)/2048+arb(0,ar(1)/2048))
        assert abs(t.sin()).upper()**2-ar('.25')<t.lower()**2/2
    z=ar('1.24')
    assert (z.sin()/z-ar('.03'))**2>(1+ar('.03'))**2/2
    g=8*ar('.0024')/ar('.16')*(ar(1)/7).sqrt()*(ar(6)/7)**3
    assert g+ar('.00019')<ar('.03') and g<ar('.029')
    d=ar('.0024')+ar('.0000011');E=2*ar('4.112')*ar(2).sqrt()
    assert 2*d+2*ar('.873')*ar('.029')<ar('.060')
    assert 8*d*E+4*d*d<ar('.225')


def all_radii(d,lo,hi,radius='.873',near='2.48',square='.225',normal='.060'):
    rmax=ar(radius)
    @lru_cache(None)
    def data(n,i):
        h=(hi-lo)/(2**(n+1));x=lo+(2*i+1)*h
        X,t=d.at(x);t+=arb(0,2*ar('.00001'))
        return x,h,X,[t.sin(),-t.cos()]
    stack=[(0,0,0,0,0,0)];counter=[0,0,0];depth=0
    while stack:
        m,i,n,j,k,l=stack.pop()
        x,h,X,N=data(m,i);z,q,Z,M=data(n,j)
        hsum=h+q
        E=z-x+hsum
        if E<ar(near):
            counter[0]+=1;continue
        rw=rmax/(2**(k+1));r=rw*(2*l+1);rlo=2*l*rw;rhi=2*(l+1)*rw
        D=[v-u for v,u in zip(Z,X)]
        chord=(sum(max(ar(0),abs(u).lower())**2 for u in D)).sqrt()
        cmin=max(ar(0),(chord-hsum).lower())
        if l==0:sn=ar(1)
        else:
            t=E.upper()/(4*rlo)
            sn=t.sin().upper() if t<arb.pi()/2 else ar(1)
        area=16*rhi**2*sn**2-4*rlo**2
        if cmin**2>area+ar(square):
            counter[1]+=1;continue
        success=False
        for a in (-1,1):
            for b in (-1,1):
                v=[D[t]+r*(a*N[t]+b*M[t]) for t in (0,1)]
                target=4*r+ar(normal)+2*hsum+6*rw
                if sum(max(ar(0),abs(t).lower())**2 for t in v)>target**2:
                    success=True;break
            if success:break
        if success:
            counter[2]+=1;continue
        depth=max(depth,m,n,k)
        if depth>20:raise ArithmeticError((m,i,n,j,k,l))
        if m==n and i==j:
            for a,b in [(0,0),(0,1),(1,1)]:
                stack.append((m+1,2*i+a,n+1,2*j+b,k,l))
        elif h>=q and h>=3*rw:
            for a in (0,1):stack.append((m+1,2*i+a,n,j,k,l))
        elif q>=3*rw:
            for b in (0,1):stack.append((m,i,n+1,2*j+b,k,l))
        else:
            for b in (0,1):stack.append((m,i,n,j,k+1,2*l+b))
    return dict(small=counter[0],bisector=counter[1],four_centers=counter[2],max_depth=depth)


def nonlocal_chords(d,lo,hi,near='2.48',floor='1.80'):
    stack=[(0,0,0,0)];count=0
    @lru_cache(None)
    def at(n,i):
        h=(hi-lo)/2**(n+1);x=lo+(2*i+1)*h
        return x,h,d.at(x)[0]
    while stack:
        m,i,n,j=stack.pop()
        x,h,X=at(m,i);z,q,Z=at(n,j)
        if z-x+h+q<ar(near):
            count+=1;continue
        diff=[v-u for v,u in zip(Z,X)]
        if sum(max(ar(0),abs(v).lower())**2 for v in diff)>(ar(floor)+h+q)**2:
            count+=1;continue
        if max(m,n)>20:raise ArithmeticError((m,i,n,j))
        if m==n and i==j:
            for a,b in [(0,0),(0,1),(1,1)]:stack.append((m+1,2*i+a,n+1,2*j+b))
        elif m<=n:
            for a in (0,1):stack.append((m+1,2*i+a,n,j))
        else:
            for b in (0,1):stack.append((m,i,n+1,2*j+b))
    return count


def main():
    ctx.prec=160
    base=json.loads(Path(sys.argv[1]).read_text())['waists']
    pg=json.loads(Path(sys.argv[2]).read_text())['polygons']['cropped_moving_waist']
    one=dict(pg);del one['bour_side_index']
    report=prove(base[pg['waist']],one)
    ctx.prec=160
    c=Boundary(base[pg['waist']],pg)
    length,radius=exact_rectangle(c.waist,pg)
    report['closed_mixed_finger']=transfer(length,ar(pg['core_ball_radius']))
    lo,hi=convex_shadow(pg);small_separations()
    directed=Directed(c.waist)
    report['four_ball_primary_test']=all_radii(directed,lo,hi)
    report['nonlocal_chords_above_1_80']=nonlocal_chords(directed,lo,hi)
    print(json.dumps(report),flush=True)
    out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    (out/'cropped-roll-bounds.json').write_text(json.dumps(report))
    for i,t in enumerate([0.,c.phase/2,c.phase]):
        phi=np.arange(8192)/8192
        m=BourStrip(c,pg,mixed=True).rim(phi,t)
        np.savez_compressed(out/('cropped-world-rim-%d.npz'%i),**m)


if __name__=='__main__':main()
