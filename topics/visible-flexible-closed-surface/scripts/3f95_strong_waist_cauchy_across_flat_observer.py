"""Observe a true cross-seam Cartesian correction on the closed material torus."""
import argparse
from importlib import import_module
from pathlib import Path
import json
import numpy as np
from scipy.optimize import brentq

B=import_module('3f95_strong_waist_cauchy_across_flat_seams')
O,S=B.O,B.S
Single=import_module('3f95_strong_waist_cauchy_single_radius_branch')
keys=('gram','curvature','fixed_branch_margin','exact_curvature_budget_debt')


def bandsites(f,j):
    r=f.design.radius
    lo,hi=(.4,1.) if j==0 else ((0.,.6) if j==5 else (0.,1.))
    y0,y1=r(j,[lo,hi])[0]
    roots=np.unique(f.design.bs.t)
    sites=[]
    for t in np.unique(np.r_[roots,.5*(roots[1:]+roots[:-1])]):
        v=f.design.lo+t*(f.design.hi-f.design.lo)
        if min(y0,y1)<v<max(y0,y1):
            sites.append(brentq(lambda x:r(j,[x])[0][0]-v,lo,hi))
    return sites


def recover(f,j,n,a,record):
    old=json.loads((a.rows/f'chart-{j}-phase-{n:02d}.json').read_text())
    if old['identity'][1]!=f.parent.physical or old['j']!=j or old['phase']!=n:
        raise ValueError('different inner chart position')
    if j not in (2,3):raise ValueError('changed active chart')
    record.update(points=old['points'],both=[old['both'][1],old['both'][1]],interior_source=old['identity'])


def observe(f,a):
    a.out.mkdir(exist_ok=True,parents=True)
    nt=19;nr,nu=a.grid
    us=2*np.pi*(np.arange(nu)+.431)/nu;times=np.linspace(0,np.pi/3,nt)
    identity=[f.parent.physical,f.physical,f.original.metric_id,S.P.C.D.C.sha(__file__),nr,nu,nt]
    records=[]
    for j in range(6):
        if j not in (2,3):
            xx=O.rows(f.parent,j,nr)
            if j in (0,5):
                raw=np.r_[f.parent.v,(f.parent.v[:-1]+f.parent.v[1:])/2,
                          f.parent.end+(f.parent.full-f.parent.end)*np.unique(f.parent.design.bs.t)]
                xx=np.r_[xx,1-raw if j==0 else raw]
            xx=np.unique(np.r_[xx,bandsites(f,j)])
        for n,h in enumerate(times):
            p=a.out/f'chart-{j}-phase-{n:02d}.json'
            if p.exists():
                row=json.loads(p.read_text())
                if row['identity']!=identity:raise ValueError('incompatible saved points')
                records.append(row);continue
            rec=dict(identity=identity,j=j,phase=n)
            if j in (2,3):recover(f,j,n,a,rec)
            else:
                best=[{},{}]
                for i in range(0,len(xx),4):
                    x=xx[i:i+4]
                    for k in range(0,nu,24):
                        u=us[k:k+24]
                        g,_,kg=f.original.geometry(j,x,u)
                        op=f.matrices(j,x,u)
                        def pair(H):
                            z=f.parent.six(j,x,u,float(H))
                            old=O.measure(z,g)
                            c=S.Family.phase_c(f,f.cs[int(j>=4)](H),-H)
                            z+=np.stack([(M@c).reshape(len(x),len(u),3) for M in op])
                            return old,O.measure(z,g)
                        field=pair(h);initial=field if n==0 else pair(0.)
                        for side,((gram,ev),(_,ev0)) in enumerate(zip(field,initial)):
                            sign=np.where(ev0.sum(axis=-1)>=0,1.,-1.)
                            small=np.where(sign>0,ev[...,0],-ev[...,1])
                            table=(gram,abs(ev).max(axis=-1),np.where(kg>1e-10,small,np.inf),
                                   np.where(kg>1e-10,np.maximum(0.,kg/2.7-small),-np.inf))
                            for term,z in enumerate(table):
                                m=term==2
                                idx=np.unravel_index((np.argmin if m else np.argmax)(z),z.shape)
                                val=float(z[idx]);name=keys[term]
                                if np.isfinite(val) and (name not in best[side] or (val<best[side][name][0] if m else val>best[side][name][0])):
                                    best[side][name]=[val,[j,float(x[idx[0]]),float(u[idx[1]]),float(h)]]
                rec.update(points=len(xx)*nu,both=best)
            tmp=p.with_suffix('.tmp');tmp.write_text(json.dumps(rec));tmp.replace(p)
            records.append(rec)
            print(json.dumps(dict(j=j,n=n,gram=[q['gram'][0] for q in rec['both']])),flush=True)
    both=[{k:(min if k==keys[2] else max)((r['both'][s][k] for r in records if k in r['both'][s]),key=lambda t:t[0]) for k in keys} for s in (0,1)]
    result=dict(identity=identity,records=len(records),points=sum(r['points'] for r in records),both=both)
    (a.out/'complete.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(result),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('prior','field','rows','out'):p.add_argument(name,type=Path)
    p.add_argument('inputs',type=Path,nargs=5);p.add_argument('--grid',type=int,nargs=2,default=[24,57]);a=p.parse_args()
    f=S.Family(B.R.build('reaction',a.inputs),a.prior)
    observe(Single.Family(f,a.field),a)
