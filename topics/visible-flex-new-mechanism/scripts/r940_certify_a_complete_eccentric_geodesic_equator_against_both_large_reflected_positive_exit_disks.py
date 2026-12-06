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


def screen(fs):
    # Sparse subset for ranking only. Feasibility is recomputed on every true cell below.
    step=16
    w={k:np.concatenate((v[::step,::32],v[::step,-1:]),axis=1).reshape(-1,3)/S
       for k,v in fs.items()}
    best=[]
    max_hard_center=(4.0869516-2*.41)/2
    for dx in (0.,.25,.5,.75,1.):
      for dy in np.arange(.30,1.61,.05):
        radial={}
        for sign,coord in w.items():
            radial[sign]=[np.hypot(sx*coord[:,0]-dx,sy*coord[:,1]-dy)
                          for sx in ((1,) if dx==0 else (1,-1)) for sy in (1,-1)]
        for rad in [ .435,.45,.475,.5,.525,.55,.58,.61,.65,.70,.75,.80,.9,1.0 ]:
            # All these are deliberate noncentral receivers. Their discs avoid the hard pole axis.
            if math.hypot(dx,dy)<rad+.02:continue
            Hmax=math.hypot(dx,dy)+rad-.41
            hull=2*.41+max(2*max_hard_center,2*(rad-.41),max_hard_center+Hmax)
            span=4.10-hull
            if span<-.005:continue
            gaps=[]
            for k,b,n in GATES:
                yy=w[k][:,2]-h/S
                gaps.append(min(float(np.hypot(rho-(rad+b*.41),yy).min()) for rho in radial[k])-n*.41)
            score=min(gaps+[rad-.41,.06 if span>0 else span])
            best.append((score,rad-.41,min(gaps),dx,round(float(dy),3),rad,hull))
    best.sort(reverse=True)
    # One per radius range so the second pass is a real geometry choice.
    rows=[]
    for x in best:
        if all(abs(x[5]-v[5])>.035 for v in rows):rows.append(x)
        if len(rows)==6:break
    print('NEW_EQUATOR_PILOT',rows,flush=True)
    return rows


def prove(fs,es,row):
    _,_,_,cx,cy,a,_=row
    dx,dy,A=(round(x*S) for x in (cx,cy,a))
    result=[]
    for k,b,n in GATES:
        numer=10**14
        data=fs[k]; cost=es[k]
        for sx in ((1,) if dx==0 else (1,-1)):
          for sy in (1,-1):
            rho=iroot((sx*data[...,0]-dx)**2+(sy*data[...,1]-dy)**2)
            target=A+b*r
            assert target>0
            d=np.maximum(0,np.maximum(rho-target,target-rho-1))
            length=iroot(d*d+(data[...,2]-h)**2)-cost-n*r
            numer=min(numer,int(length.min()))
        result.append(numer)
    root=math.isqrt(dx*dx+dy*dy)+1
    hard_center=16_334_758
    outer=2*r+max(2*hard_center,2*(A-r),hard_center+root+A-r)
    return dict(cx=dx,cy=dy,a=A,h=h,inside_hull_upper=outer,all_cross_lower=result,
                pole_axis_clearance=math.isqrt(dx*dx+dy*dy)-A,radius=r)


def main():
    fs,es=data(); rows=screen(fs)
    exact=[prove(fs,es,entry) for entry in rows]
    for row in exact:print('DIRECTED_EQUATOR',json.dumps(row,sort_keys=True),flush=True)
    out=Path('result');out.mkdir(exist_ok=True)
    (out/'actual-equator-windows.json').write_text(json.dumps(exact,indent=1)+'\n')

if __name__=='__main__':main()
