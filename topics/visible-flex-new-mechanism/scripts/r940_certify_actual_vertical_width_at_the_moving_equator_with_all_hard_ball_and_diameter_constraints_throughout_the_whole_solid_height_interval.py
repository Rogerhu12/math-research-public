"""Locate and rigorously price a radially separated complete equator for the reflected disk."""
from pathlib import Path
import json
import math
import numpy as np
from flint import arb

S=10_000_000
r=4_100_000
h=-8_214_752
GATES=((0,0,2),(-1,0,1),(1,0,1),(0,-1,1),(0,1,1),(-1,1,2),(1,-1,2))


def ceildiv(x,y): return -((-x)//y)


def iroot(x):
    n=np.sqrt(x.astype(float)).astype(np.int64)
    n-=(n*n>x)
    n+=((n+1)*(n+1)<=x)
    assert ((n*n<=x)&((n+1)**2>x)).all()
    return n


def freeze(x):
    m=int(round(float(x.mid())*10**8))
    assert abs(x-m/arb(10**8))<1/arb(10**8)
    return m


def data():
    fields={k:[] for k in (-1,0,1)}; errors={k:[] for k in fields}
    index=[]
    for f in sorted(Path('input').glob('*/source.npz')):
        with np.load(f) as d:
            v=d['scaled_local_xyz_n'].astype(np.int64); e=d['scaled_radius_errors'].astype(np.int64)
            pr=d['price_radius'].astype(np.int64); ids=d['polar_index']
        X,N=v[...,:3],v[...,3:]
        ex=e[...,0]+ceildiv(pr*2046,10**6)
        en=e[...,1]+ceildiv(pr*2046*2415662,10**12)
        ct=np.array([freeze(((2*int(i)+1)*arb.pi()/1536).cos()) for i in ids],dtype=np.int64)[:,None]
        st=np.array([freeze(((2*int(i)+1)*arb.pi()/1536).sin()) for i in ids],dtype=np.int64)[:,None]
        for k in fields:
            # On the upper disk the OUTWARD normal is minus the native sign.
            c=(100*X-k*41*N+50)//100
            assert (np.abs(c)<30000000).all()
            cw=np.stack(((ct*c[...,0]-st*c[...,1]+5*10**7)//10**8,
                         (st*c[...,0]+ct*c[...,1]+5*10**7)//10**8,c[...,2]),axis=-1)
            fields[k].append(cw)
            errors[k].append(ex+ceildiv(abs(k)*41*en,100)+6)
        index.extend(ids.tolist())
    take=np.argsort(index)
    assert np.array_equal(np.asarray(index)[take],np.arange(384))
    return ({k:np.concatenate(f)[take] for k,f in fields.items()},
            {k:np.concatenate(f)[take] for k,f in errors.items()})


def main():
    fs,es=data()
    rows=[]
    for d in (1.40,1.45,1.50,1.55,1.60,1.65,1.70):
        dy=round(S*d)
        for a in (.50,.55,.60):
            A=round(a*S)
            if a==.60 and d<1.45:continue
            # Extra .006 per center reserves the new positive-to-zero shoulder,
            # .0002 per hard center reserves the already proven nonradial ring.
            extra=60_000
            upper=2000
            budget=10*r-10000  # keep 0.001 diameter unallocated
            limits=[]
            for k,b,n in GATES:
                V=fs[k];E=es[k]
                cap=5*S
                price=E+upper+ceildiv(3*(A+abs(b)*r),100)+extra+n*r
                for sy in (1,-1):
                    rho=iroot(V[...,0]**2+(sy*V[...,1]-dy)**2)
                    dist=np.maximum(0,np.maximum(rho-(A+b*r),A+b*r-rho-1))
                    sq=price*price-dist*dist
                    mask=sq>0
                    if mask.any():
                        lim=np.abs(V[...,2]-h)[mask]-iroot(sq[mask])-1
                        cap=min(cap,int(lim.min()))
                limits.append(cap)
            # F+rN is inward, i.e. the minus outward sign in this data.
            V=fs[-1];E=es[-1]
            allowed=budget-2*r-E-upper-ceildiv(3*(A+r),100)-extra
            hard_limit=5*S
            for sy in (1,-1):
                rho=iroot(V[...,0]**2+(sy*V[...,1]-dy)**2)+1
                square=allowed**2-(rho+A-r)**2
                if square.min()<0:hard_limit=-5*S;break
                hard_limit=min(hard_limit,int((iroot(square)-np.abs(V[...,2]-h)).min()))
            # For the two free strip centers use the horizontal convex-body bound and charge
            # the noncylindrical strip error again in full Euclidean length outside the root.
            horizontal=A-r+ceildiv(3*(A+r),100)
            allowance=(budget-2*r)//2-extra
            self_limit=math.isqrt(allowance**2-horizontal**2)
            L=min(limits+[hard_limit,self_limit])
            row=dict(a=A,d_y=dy,h=h,half_width=L,cross_limits=limits,hard_diameter_limit=hard_limit,
                     receiver_diameter_limit=self_limit,D_budget=budget,full_extra_receiver=extra,full_extra_hard=upper)
            rows.append(row)
            print('EXACT_CYLINDER',a,d,round(L/S,7),limits,hard_limit,self_limit,flush=True)
    out=Path('result');out.mkdir(exist_ok=True)
    (out/'complete-cylinder-height-windows.json').write_text(json.dumps(rows,indent=1)+'\n')
if __name__=='__main__':main()
