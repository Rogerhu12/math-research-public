"""Price true signed spectral contacts in the complete intermodal normal metric."""
import argparse
import hashlib
import importlib.util
from pathlib import Path

import numpy as np
from scipy.linalg import cho_solve_banded

spec=importlib.util.spec_from_file_location('direct',Path(__file__).with_name(
    '3f95_strong_waist_r410_modal_gauss_newton.py'))
D=importlib.util.module_from_spec(spec)
spec.loader.exec_module(D)
A=D.A


def choose(grids,c,limit):
    pool=[]
    old=[]
    for grid in grids:
        row,contacts=grid.score(c,True)
        p=row['peak']
        old.append(p)
        pool.extend((r[0]/p,p,r) for r in contacts)
    pool.sort(key=lambda item:-item[0])
    use=[]
    seen=set()
    for ratio,p,row in pool:
        key=(row[1],round(row[2]*512),round(row[3]*150),row[4])
        if key in seen:
            continue
        seen.add(key)
        use.append((ratio,p,row))
        if len(use)>=limit:
            break
    return old,use


def price(op,cases,trusts):
    dc,checks,sc,fac=op.solve_banded(return_factor=True)
    nr,nm=op.shape
    b=np.array([item[0] for item in cases])
    Arow=np.stack([(np.outer(r[5],r[7])+np.outer(r[6],r[8])).ravel()/p
                   for _,p,r in cases])
    Q=cho_solve_banded((fac,True),sc[:,None]*Arow.T,check_finite=False)
    Q*=sc[:,None]
    K=Arow@Q
    symmetry=np.max(abs(K-K.T))/max(np.max(abs(K)),1.)
    if symmetry>1e-7:
        raise ArithmeticError(('spectral contact inverse symmetry',symmetry))
    K=(K+K.T)/2
    unit=max(np.median(np.diag(K)),1e-30)
    for off in (0.,.125,.5):
        baseline=dc.ravel()*off
        intercept=b+Arow@baseline
        for trust in trusts:
            weights,info=A.G.pairwise_simplex(K/unit,intercept,trust)
            direction=baseline-trust/unit*(Q@weights)
            yield direction.reshape(nr,nm),dict(trust=trust,newton_offset=off,
                 predicted_max=float(np.max(b+Arow@direction)),symmetry=symmetry,**checks,**info)


def main():
    parser=argparse.ArgumentParser()
    for name in ('parent','reference','out'):
        parser.add_argument(name,type=Path)
    parser.add_argument('--spans',type=int,default=256)
    parser.add_argument('--degree',type=int,default=85)
    parser.add_argument('--angles-sector',type=int,default=89)
    parser.add_argument('--sites',type=int,default=72)
    parser.add_argument('--steps',type=int,default=12)
    parser.add_argument('--damping',type=float,default=2e-7)
    o=parser.parse_args()
    o.out.mkdir(parents=True,exist_ok=True)
    F=A.W.Waist(o.parent,o.reference)
    s=A.N.Eq.space(A.N.A,F.m,o.spans,np.arange(1,o.degree+1),3)
    phy=A.N.Physical(s)
    raw=A.N.Eq.load(o.parent,s)
    c=A.unpack(phy,raw)
    if not np.array_equal(phy.pack(c),raw):
        raise ValueError('foreign native parent on transfer')
    grids=[A.Grid(F,s,phy,o.spans+(12 if i==2 else 0),o.angles_sector+3*i,off)
           for i,off in enumerate((0.,.5,.217))]
    def save(path,y):
        np.savez(path,c=phy.pack(y),spans=s.spans,ks=s.ks,eps=F.m.eps,roots=F.m.bs,equator_multiplicity=3)
    save(o.out/'field.npz',c)
    A.emit('coupled-price-start',metric=F.metric_id,parent=F.field_id,
           parent_archive=hashlib.sha256(o.parent.read_bytes()).hexdigest(),unknowns=c.size,
           rows=[g.score(c)[0] for g in grids])
    for step in range(o.steps):
        old,cases=choose(grids,c,o.sites)
        op=D.System(grids,c,4.,o.damping)
        best=None
        minratio=np.inf
        for dc,stats in price(op,cases,(.4,1.6,6.4,25.6)):
            for scale in (1.,.5,.25,.125,.05,.015625):
                y=c+scale*dc
                obs=[]
                for g,p in zip(grids,old):
                    row=g.score(y)[0]
                    if row['peak']>=p or row['K']>=2.700 or row['rho']<=.40 or row['D']>=3.70 or row['support']<=.370 or row['offset']>=1.8:
                        break
                    obs.append(row)
                if len(obs)<len(grids):
                    continue
                ratio=max(z['peak']/p for z,p in zip(obs,old))
                minratio=min(ratio,minratio)
                if best is not None and ratio>=best[0]:
                    continue
                save(o.out/'candidate.npz',y)
                mat=A.Witness.compute(o.out/'candidate.npz')['decimal_lower_down']
                if mat>.1852:
                    best=ratio,y,obs,mat,scale,stats
        if best is None:
            A.emit('coupled-price-stop',step=step+1,old=old)
            break
        _,c,rows,mat,scale,stats=best
        save(o.out/'field.npz',c)
        A.emit('coupled-price-physical-step',step=step+1,rows=rows,material=mat,
               scale=scale,solver=stats,field=hashlib.sha256(phy.pack(c).tobytes()).hexdigest())
    A.emit('coupled-price-terminal',rows=[g.score(c)[0] for g in grids],
           field=hashlib.sha256(phy.pack(c).tobytes()).hexdigest())


if __name__=='__main__':
    main()

