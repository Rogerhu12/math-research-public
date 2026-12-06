"""Select new complete hard pieces with a horizontal characteristic interface.

The quantitative gates are simultaneous signed-hard-component distances, the
convex hull containing all prescribed inner balls, and true marked displacement.
The remaining free annulus is outside this computation.
"""
import json
import math
from pathlib import Path
from decimal import Decimal
from fractions import Fraction as F
import sys

import numpy as np
from flint import arb,ctx


def fields(q,r,n,m):
    p=q*np.linspace(0,1,n)[:,None]
    v=np.linspace(-1,1,m)[None,:]
    result={}
    for i in (-1,0,1):
        a=p+p**3/3
        x=p-p**3/3
        h=-i*r*2*p/(1+p**2)
        rho=np.sqrt((h+x*v)**2+a*a*(1-v*v))
        yy=(p-h+p**3*(1+2*v)/3)*np.sqrt((1-v)/2)
        z=p*p*v+i*r*(1-p*p)/(1+p*p)
        result[i]=rho.ravel(),yy.ravel(),z.ravel()
    return result


def first_pass(cfg):
    ranked=[]
    ideal=[]
    margin=.012
    for q in cfg['q']:
        for r in cfg['r']:
            rr=r+.006; ramp=.008; cylinder=.045
            if r>=.5:continue
            f=fields(q,r,9,65)
            top=np.max([2*(np.max(np.hypot(f[i][0],f[i][2]))+abs(i)*r) for i in (-1,0)])
            for H in cfg['H']:
                hole=max(cfg['minimum_hole'],0.)
                obstruction=0.
                for i,j,k in [(0,1,1),(0,-1,1),(1,0,1),(-1,0,1),(-1,1,2),(1,-1,2)]:
                    rho,yy,z=f[i]
                    gap=np.maximum(0.,z+H-j*r)
                    use=gap<k*r+margin
                    if np.any(use):
                        hole=max(hole,float(np.max(rho[use]+np.sqrt(np.maximum(0.,(k*r+margin)**2-gap[use]**2)))))
                    obstruction=max(obstruction,k*r-np.min(z+H+2*rr+cylinder+j*r))
                if obstruction>0:continue
                hole=math.ceil(hole*200)/200
                for c in cfg['eccentricity']:
                    ell=hole+c+.017
                    D=max(top,math.hypot(2*(ell+ramp),cylinder+2*ramp)+2*rr)
                    for i in (-1,0):
                        rho,yy,z=f[i]
                        shifted=np.sqrt(rho*rho+c*c+2*c*np.abs(yy))
                        cross=rr+abs(i)*r+np.hypot(shifted+ell+ramp,z+H+rr+cylinder+2*ramp)
                        D=max(D,float(cross.max()))
                    A=q*q
                    marked=2*A*np.sqrt(max(0.,1-(A/(H+2*rr+cylinder))**2))
                    score=min(10*r-D,marked/.3-D)
                    item=(score,dict(q=q,r=r,H=H,eccentricity=c,hole=hole,
                        top_radius=ell,roll=rr,ramp=ramp,cylinder=cylinder,
                        D_upper_sample=D,marked_lower_sample=marked))
                    ranked.append(item)
            # Unsloped flat-ring necessary comparison for unrestricted circular-hole hardware.
    ranked.sort(key=lambda row:-row[0])
    return ranked


def rat(value):
    t=F(str(value))
    return arb(t.numerator)/t.denominator


def iv(lo,hi):
    x,y=rat(lo),rat(hi)
    return x.union(y)


def ppos(t):
    return t.max(arb(0))


def posroot(t):
    return ppos(t).sqrt()


def directed(row,n,m):
    ctx.prec=90
    q,r,H,c,a,ell,rs,tau,e=[rat(row[k]) for k in
        ('q','r','H','eccentricity','hole','top_radius','roll','ramp','cylinder')]
    # All decimal parameters denote their printed rational values. Make the
    # geometric relations explicit instead of inferring exactness from the search.
    if not ell-c>a or not rs>r or not q<=1 or not r<rat(.5):raise ValueError('piece parameters')
    Ds=posroot((2*(ell+tau))**2+(e+2*tau)**2)+2*rs
    worst=float(Ds.upper())
    clearance=math.inf
    upper_rad=0.
    low_z=H-q*q-r
    if not low_z>0:return None
    targets=((0,1,1),(0,-1,1),(1,0,1),(-1,0,1),(-1,1,2),(1,-1,2))
    for g in range(n):
        p=q*iv(F(g,n),F(g+1,n))
        p2=p*p;den=1+p2;C=p*p2/3;x=p-C;A=p+C
        for l in range(m):
            v=iv(F(2*l,m)-1,F(2*l+2,m)-1)
            sin=posroot((1-v)/2)
            z0=p2*v
            values={}
            for i in (-1,0,1):
                h=-i*r*2*p/den
                rho=posroot((h+x*v)**2+A*A*ppos(1-v*v))
                yy=(p-h+C*(1+2*v))*sin
                z=z0+i*r*(1-p2)/den
                values[i]=(rho,yy,H+z)
                if i<=0:
                    # All original upper points and interior balls lie in this sphere about the upper pole.
                    upper_rad=max(upper_rad,float((posroot(rho*rho+z*z)+abs(i)*r).upper()))
                    sh=posroot(rho*rho+c*c+2*c*abs(yy))
                    cross=rs+abs(i)*r+posroot((ell+tau+sh)**2+(H+z+rs+e+2*tau)**2)
                    worst=max(worst,float(cross.upper()))
            for i,j,k in targets:
                rho,_,z=values[i]
                gap=posroot(ppos(a-rho)**2+ppos(z-j*r)**2)-k*r
                floor_gap=z+2*rs+e+j*r-k*r
                clearance=min(clearance,float(gap.lower()),float(floor_gap.lower()))
    D=max(worst,2*upper_rad)
    # Directed comparisons below round diagnostic floats in the unfavorable direction.
    D=np.nextafter(D,np.inf)
    clearance=np.nextafter(clearance,-np.inf)
    marked=2*q*q*posroot(1-(q*q/(H+2*rs+e))**2)
    marked_lo=np.nextafter(float(marked.lower()),-np.inf)
    return dict(cells=n*m,hard_D_upper=float(D),hard_clearance_lower=float(clearance),
                marked_lower=float(marked_lo),r=float(r.lower()),roll=float(rs.lower()),
                tube_budget=bool(rat(str(D))<10*r),motion_budget=bool(3*rat(str(D))/10<rat(str(marked_lo))),
                clearance_budget=bool(clearance>0))


def main(config,out):
    out.mkdir(exist_ok=True,parents=True)
    rows=first_pass(config)
    chosen=rows[:4]
    for c in config['eccentricity']:
        row=next(x for x in rows if x[1]['eccentricity']==c)
        if row not in chosen:chosen.append(row)
    np.savez_compressed(out/'all-spatial-hard-shape-budgets.npz',
        parameters=np.asarray([[score,*list(d.values())] for score,d in rows]),
        names=np.asarray(['merit',*rows[0][1].keys()]))
    result={'screen_count':len(rows),'selected':[]}
    for score,d in chosen:
        print('INITIAL_HARD_SAMPLE',json.dumps(d),score,flush=True)
        checks=[]
        for n,m in config['covers']:
            ch=directed(d,n,m)
            if ch is None:break
            checks.append(ch)
            print('HARD_CERT',n,m,json.dumps(ch),flush=True)
            if all(ch[k] for k in ('clearance_budget','tube_budget','motion_budget')):break
        result['selected'].append(dict(parameters=d,score=score,checks=checks))
        (out/'continuation.json').write_text(json.dumps(result,indent=2))


if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
