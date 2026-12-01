"""Test both generalized eigenvalues of the complete physical second form across time."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
p=importlib.util.spec_from_file_location('fit',Path(__file__).with_name('3f95_strong_waist_rich_cauchy_return_continuation.py'))
F=importlib.util.module_from_spec(p);p.loader.exec_module(F)


def observe(field,nr,nu,nh):
    u=2*np.pi*(np.arange(nu)+.327)/nu
    output=[]
    for j in (0,1,2,3,4,5):
        x=np.unique(np.r_[np.linspace(0,1,nr+1),.025,.975])
        g,_,K=field.original.geometry(j,x,u)
        inv=np.linalg.inv(np.linalg.cholesky(g))
        plus=np.full(K.shape,np.inf);minus=plus.copy()
        for h in np.linspace(0,np.pi/3,nh):
            y=field.six(j,x,u,h);n=np.cross(y[1],y[2]);n/=np.linalg.norm(n,axis=-1)[...,None]
            a,b,c=[F.dot(n,y[i]) for i in (3,4,5)]
            II=np.stack([np.stack([a,b],-1),np.stack([b,c],-1)],-2)
            lam=np.linalg.eigvalsh(inv@II@np.swapaxes(inv,-1,-2))
            plus=np.minimum(plus,lam[...,0]);minus=np.minimum(minus,-lam[...,1])
        best=np.maximum(plus,minus)
        curves=np.max(K,axis=1)>.00001
        segments=np.split(np.flatnonzero(curves),np.flatnonzero(np.diff(np.flatnonzero(curves))>1)+1)
        row=[]
        for seg in segments:
            if not len(seg):continue
            eligible=K[seg]>.00001
            ix=np.unravel_index(np.argmin(np.where(eligible,best[seg],np.inf)),eligible.shape)
            idx=(seg[ix[0]],ix[1])
            row.append(dict(x=[float(x[seg[0]]),float(x[seg[-1]])],
                locations=int(eligible.sum()),failed=int(((best[seg]<=0)&eligible).sum()),
                min_at_one_sign=float(max(plus[seg][eligible].min(),minus[seg][eligible].min())),
                worst=dict(x=float(x[idx[0]]),u=float(u[idx[1]]),Kg=float(K[idx]),best=float(best[idx]))))
        output.append(dict(chart=j,segments=row))
    return output


def main():
    p=argparse.ArgumentParser()
    for n in ('position','reference','folder'):p.add_argument(n,type=Path)
    p.add_argument('--overlay',type=Path);p.add_argument('--returns',type=Path)
    p.add_argument('--band-modes',type=int,default=36)
    p.add_argument('--inward',type=float,default=.03);p.add_argument('--outward',type=float,default=.025)
    p.add_argument('--widths',type=float,nargs=2,default=[.15,.36])
    p.add_argument('--grid',type=int,nargs=3,default=[241,61,9])
    o=p.parse_args()
    f=F.P.Family(o.position,o.reference,o.folder,o.band_modes,o.inward,o.outward,*o.widths,o.overlay)
    base=f.physical;co=None
    if o.returns:
        with np.load(o.returns,allow_pickle=False) as d:
            if str(d['parent'])!=base:raise ValueError('different original complete family')
            f=F.Field(f,F.Basis(int(d['spans']),int(d['modes'])),d['c'])
            co=F.hashlib.sha256(f.coef.tobytes()).hexdigest()
    print(json.dumps(dict(base=base,coefficient=co,grid=o.grid,charts=observe(f,*o.grid))),flush=True)

if __name__=='__main__':main()
