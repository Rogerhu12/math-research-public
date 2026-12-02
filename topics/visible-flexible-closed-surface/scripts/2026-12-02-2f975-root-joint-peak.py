"""Continue e743 against the joint maximum over all six retained complete grids."""
import argparse
import hashlib
import importlib
import os
from pathlib import Path
import resource

import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import cho_solve_banded
from scipy.optimize import linprog

L=importlib.import_module('2026-12-02-2f975-fixed-localized-minimax')
A=L.A


def enlarged_space_directions(s,grids,c,metrics,factors):
    live=[]
    for g,old in zip(grids,metrics,strict=True):
        _,rows=g.score(c,True)
        rows.sort(key=lambda item:-item[0])
        group=[]
        for r in rows:
            if r[0]<.85*old or len(group)>=24:break
            if all(r[1]!=p[1] or r[4]!=p[4] or abs(r[2]-p[2])>.014 or abs(r[3]-p[3])>.07 for p in group):
                group.append(r)
        live.extend((r[0]/old,old,r) for r in group)
    live.sort(key=lambda item:-item[0])
    selected=[]
    for _,old,r in live:
        if all(r[1]!=p[1] or r[4]!=p[4] or abs(r[2]-p[2])>.012 or abs(r[3]-p[3])>.05 for _,p in selected):
            selected.append((old,r))
            if len(selected)>=26:break
    directions=[]
    for old,r in selected:
        cov=np.outer(r[5],r[7])+np.outer(r[6],r[8])
        for fac in factors:
            z=np.stack([cho_solve_banded(f,cov[:,k],check_finite=False) for k,f in enumerate(fac)],axis=1)
            self_cost=np.sum(z*cov)
            if self_cost>0:directions.append(z*(old*.16/self_cost))
    return directions,len(selected)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mother',type=Path);p.add_argument('reference',type=Path)
    p.add_argument('split',type=Path);p.add_argument('localized',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--steps',type=int,default=6)
    p.add_argument('--warm',type=Path)
    a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    parent=a.localized/'step-8.npz'
    F=A.W.Waist(parent,a.reference)
    if F.metric_id!='53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d' or F.field_id!='03cc8e40819619d9406a0e121b3d82c0af795d5f4d3e5eeec3ba905df2d9cefd':
        raise ValueError('requires the original complete 53d and the eighth price step')
    s=A.N.Eq.space(A.N.A,F.m,512,np.arange(1,98),3);phy=A.N.Physical(s)
    def read(path):
        raw=A.N.Eq.load(path,s);f=A.unpack(phy,raw)
        if not np.array_equal(raw,phy.pack(f)):raise ValueError('foreign D3 field')
        return f
    def write(path,y):
        tmp=path.with_suffix('.tmp.npz')
        np.savez(tmp,c=phy.pack(y),spans=s.spans,ks=s.ks,eps=F.m.eps,roots=F.m.bs,equator_multiplicity=3)
        os.replace(tmp,path)
    # Exact knot insertion supplies the coarse spline subspace for diagnostics.
    old=A.N.Eq.knots(256,3)
    b=BSpline(old,np.eye(len(old)-6)[:,3:-3],5)
    # The inserted odd half-coarse-span knots are j/512, j odd.
    for x in np.arange(1,512,2)/512:
        if x not in b.t:b=b.insert_knot(x)
    if not np.array_equal(b.t,s.bs.t):raise ValueError('wrong high-space transfer')
    qr=np.linalg.qr(b.c[3:-3],mode='reduced')[0]
    base=read(parent);c=read(a.warm) if a.warm else base.copy()
    warm_id=hashlib.sha256(phy.pack(c).tobytes()).hexdigest()
    if not a.warm or warm_id!='e7439399692cfd0c1e889647db0764c3d881a7010143736f385fc18682000165':
        raise ValueError('joint run must begin at the actual sixth enriched field')
    paths=[a.mother,a.split/'step-2.npz',a.split/'step-4.npz',a.split/'step-6.npz',
           a.localized/'step-2.npz',a.localized/'step-5.npz',parent]
    delta=np.diff([read(x) for x in paths],axis=0)
    centers=np.array([np.mean(s.bs.t[i+4:i+9]) for i in range(s.nr)])
    knots=np.array([0.,.032,.18,.5,.82,.968,1.])
    hats=np.stack([np.interp(centers,knots,row) for row in np.eye(len(knots))])
    hist=(delta[:,None,:,:]*hats[None,:,:,None]).reshape(-1,*c.shape)
    factors=[A.inverse(s,ell) for ell in (.044,.095)]
    grids=[A.Grid(F,s,phy,r,k,off) for r,k,off in
           [(256,103,0.),(256,106,.5),(268,109,.217),(521,129,.7291),(601,143,.3511),(757,157,.417)]]
    save=a.out/'field.npz';write(save,c)
    A.emit('joint-start',metric=F.metric_id,parent=warm_id,transfer_base=F.field_id,start=hashlib.sha256(phy.pack(c).tobytes()).hexdigest(),
           native=c.size,rows=[g.score(c)[0] for g in grids])
    for step in range(a.steps):
        peaks=[g.score(c)[0]['peak'] for g in grids]
        dirs,sites=enlarged_space_directions(s,grids,c,peaks,factors)
        pool=np.empty((len(hist)+len(dirs),*c.shape))
        pool[:len(hist)]=hist
        for i,z in enumerate(dirs,start=len(hist)):pool[i]=z
        del dirs,z
        rays=[]
        previous_peak=max(peaks)
        for g in grids:
            _,r=L.contacts(g,c,pool,previous_peak);rays.extend(r)
        v=np.array([r[0] for r in rays]);J=np.stack([r[1] for r in rays]);del rays
        cost=np.r_[np.zeros(len(pool)),1.]
        best=None
        for trust in (.25,1.,3.):
            # Separate the worst omitted signed sites after each small LP; all
            # rows are still checked on every round and all nonlinear grids
            # remain hard. Finite exchange reports its actual remaining gap.
            active=set(np.argsort(-v)[:160].tolist())
            for sweep in range(10):
                ii=np.array(sorted(active))
                M=np.column_stack([J[ii],-np.ones(len(ii))])
                res=linprog(cost,A_ub=M,b_ub=-v[ii],bounds=[(-trust,trust)]*len(pool)+[(0,None)],
                            method='highs',options={'threads':1})
                if not res.success:break
                model=v+J@res.x[:-1]
                predicted=float(model.max())
                if predicted<=res.fun+1.e-7:break
                active.update(np.argsort(-model)[:32].tolist())
            if not res.success:continue
            dc=np.einsum('k,kij->ij',res.x[:-1],pool)
            for scale in (1.,.5,.20,.07,.025,.008):
                y=c+scale*dc;obs=[]
                for g,orig in zip(grids,peaks,strict=True):
                    r=g.score(y)[0]
                    if (r['peak']>=previous_peak or r['K']>=2.700 or r['support']<=.370 or
                            r['rho']<=.4 or r['offset']>=1.8 or r['D']>=3.70):break
                    obs.append(r)
                if len(obs)!=len(grids):continue
                ratio=max(r['peak'] for r in obs)/previous_peak
                if best is not None and ratio>=best[0]:continue
                trial=a.out/'trial.npz';write(trial,y);mat=A.Witness.compute(trial)['decimal_lower_down']
                if mat>.1852:
                    best=(ratio,y,obs,mat,trust,scale,predicted)
                    break
            if best is not None:break
        if best is None:A.emit('joint-stop',step=step+1,old=peaks);break
        ratio,c,obs,mat,trust,scale,pred=best
        write(save,c);write(a.out/f'step-{step+1}.npz',c)
        change=c-base
        A.emit('joint-accepted',step=step+1,rows=obs,material=mat,ratio=ratio,trust=trust,scale=scale,
               predicted=pred,green_sites=sites,priced_directions=len(pool),rows_in_lp=len(v),
               max_new_angular=float(np.max(abs(change[:,92:]))),
               max_outside_old_radial=float(np.max(abs(change-qr@(qr.T@change)))),
               peak_RSS_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
               field=hashlib.sha256(phy.pack(c).tobytes()).hexdigest(),
               archive=hashlib.sha256(save.read_bytes()).hexdigest())
        del pool,J,M,model,res


if __name__=='__main__':main()
