"""Low-memory nonlinear refinement of the complete R435 rotating family, fixed 53d.

Localize six actual accepted directions in the native radial control lattice.
A sequential epigraph LP prices both Rayleigh signs on five material grids.
Recompute all five nonlinear spectral peaks and geometric gates before accepting.
"""
import argparse
import hashlib
import importlib
import json
import os
import resource
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

D=importlib.import_module('3f95_strong_waist_r410_modal_gauss_newton')
A=D.A


def contacts(grid,c,pool,old):
    H,U=grid.harm[:2]
    rays=[]
    before=0.
    for j,t,rb,base,E,G in grid.records:
        v=base[...,1,:]+np.einsum('rk,ukd->rud',rb[1]@c,H,optimize=True)
        w=base[...,2,:]+np.einsum('rk,ukd->rud',rb[0]@c,U,optimize=True)
        v=v/np.sqrt(E)[...,None];w=w/np.sqrt(G)[...,None]
        e=A.dd(v,v)-1;f=A.dd(v,w);g=A.dd(w,w)-1
        mid=(e+g)/2;radius=np.hypot((e-g)/2,f)
        angle=np.arctan2(2*f,e-g)/2
        for sig in (1,-1):
            values=sig*mid+radius
            before=max(before,float(values.max()))
            for i in range(0,len(t),4):
                for k in range(0,len(grid.u),7):
                    bb=values[i:i+4,k:k+7];ii,kk=np.unravel_index(np.argmax(bb),bb.shape)
                    val=bb[ii,kk]
                    if val<.70*old:continue
                    ii+=i;kk+=k
                    direction=angle[ii,kk]+(np.pi/2 if sig<0 else 0.)
                    p,q=np.cos(direction),np.sin(direction)
                    tangent=2*sig*(p*v[ii,kk]+q*w[ii,kk])
                    a=p*(H[kk]@tangent)/np.sqrt(E[ii,0])
                    b=q*(U[kk]@tangent)/np.sqrt(G[ii,0])
                    coeff=np.outer(rb[1][ii],a)+np.outer(rb[0][ii],b)
                    # Only six local radial control rows can contribute.
                    idx=np.flatnonzero((rb[0][ii]!=0)|(rb[1][ii]!=0))
                    jac=np.einsum('kij,ij->k',pool[:,idx],coeff[idx])
                    rays.append((val/old,jac/old))
    return before,rays


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('parent',type=Path);p.add_argument('reference',type=Path)
    p.add_argument('prefix',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--steps',type=int,default=12)
    p.add_argument('--trust',type=float,default=1.0)
    a=p.parse_args()
    F=A.W.Waist(a.parent,a.reference)
    if F.metric_id!='53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d':
        raise ValueError('requires original 53d')
    a.out.mkdir(parents=True,exist_ok=True)
    s=A.N.Eq.space(A.N.A,F.m,256,np.arange(1,92),3);phy=A.N.Physical(s)
    def read(path):
        raw=A.N.Eq.load(path,s)
        f=A.unpack(phy,raw)
        if not np.array_equal(phy.pack(f),raw):raise ValueError('non-D3 source')
        return f
    def write(path,x):
        tmp=path.with_suffix('.tmp.npz')
        np.savez(tmp,c=phy.pack(x),spans=s.spans,ks=s.ks,eps=F.m.eps,
                 roots=F.m.bs,equator_multiplicity=3)
        os.replace(tmp,path)
    path0=a.prefix/'step-6.npz';c=read(path0)
    if hashlib.sha256(phy.pack(c).tobytes()).hexdigest()!='707d7b491b947f2e9b62bd5058b78718b06fbf4a40e5f5223625f5bfabd2a8e6':
        raise ValueError('requires the actual sixth accepted 53d descendant')
    path=a.out/'field.npz';write(path,c)
    paths=[a.parent]+[a.prefix/f'step-{i}.npz' for i in range(1,7)]
    delta=np.diff(np.array([read(path) for path in paths]),axis=0)
    u=np.array([np.mean(s.bs.t[i+4:i+9]) for i in range(s.nr)])
    # Partition of unity in the radial control index, not material relabelling.
    knots=np.array([0,.028,.14,.38,.5,.62,.86,.972,1])
    hats=np.stack([np.interp(u,knots,row) for row in np.eye(len(knots))])
    pool=(delta[:,None,:,:]*hats[None,:,:,None]).reshape(-1,*c.shape)
    # Release both signs in each local history direction.
    grids=[A.Grid(F,s,phy,r,k,shift) for r,k,shift in
           [(256,103,0.),(256,106,.5),(268,109,.217),(521,129,.7291),(601,143,.3511)]]
    A.emit('localized-start',metric=F.metric_id,parent=hashlib.sha256(phy.pack(c).tobytes()).hexdigest(),
           directions=len(pool),rows=[g.score(c)[0] for g in grids])
    for it in range(a.steps):
        initial=[g.score(c)[0] for g in grids]
        peaks=[r['peak'] for r in initial]
        cuts=[]
        for grid,old in zip(grids,peaks,strict=True):
            before,items=contacts(grid,c,pool,old)
            if abs(before-old)>3e-14:raise ArithmeticError(('contact grid mismatch',before,old))
            cuts+=items
        vals=np.array([x[0] for x in cuts]);J=np.stack([x[1] for x in cuts])
        L=np.column_stack((J,-np.ones(len(vals))))
        cost=np.r_[np.zeros(len(pool)),1.]
        best=None
        for trust in (.125*a.trust,.5*a.trust,1.5*a.trust,4*a.trust):
            result=linprog(cost,A_ub=L,b_ub=-vals,bounds=[(-trust,trust)]*len(pool)+[(0,None)],
                           method='highs',options={'presolve':True,'threads':1})
            if not result.success:continue
            dc=np.einsum('k,kij->ij',result.x[:-1],pool)
            for scale in (1.,.6,.25,.08,.025):
                y=c+scale*dc;rows=[]
                for grid,old in zip(grids,peaks,strict=True):
                    row=grid.score(y)[0]
                    if (row['peak']>=old or row['K']>=2.700 or row['support']<=.370 or
                            row['rho']<=.4 or row['offset']>=1.8 or row['D']>=3.70):break
                    rows.append(row)
                if len(rows)!=len(grids):continue
                ratio=max(r['peak']/old for r,old in zip(rows,peaks,strict=True))
                if best is not None and ratio>=best[0]:continue
                trial=a.out/'trial.npz';write(trial,y);mat=A.Witness.compute(trial)['decimal_lower_down']
                if mat>.1852:best=(ratio,y,rows,mat,trust,scale,result.fun)
        if best is None:
            A.emit('localized-stop',step=it+1,peaks=peaks,retained_rays=len(vals));break
        ratio,c,rows,mat,trust,alpha,pred=best
        write(path,c);write(a.out/f'step-{it+1}.npz',c)
        A.emit('localized-accept',step=it+1,rows=rows,material=mat,ratio=ratio,
               trust=trust,scale=alpha,predicted_ratio=pred,retained_rays=len(vals),
               peak_RSS_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
               field=hashlib.sha256(phy.pack(c).tobytes()).hexdigest(),
               archive=hashlib.sha256(path.read_bytes()).hexdigest())


if __name__=='__main__':main()
