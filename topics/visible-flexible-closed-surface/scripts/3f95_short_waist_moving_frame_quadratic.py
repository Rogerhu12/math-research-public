"""Use an accumulating positive-quadratic upper-branch model in the true nonlinear position step."""
import argparse
import functools
import importlib.util
import sys
from pathlib import Path

import numpy as np

spec=importlib.util.spec_from_file_location('waist_frame',Path(__file__).with_name('3f95_short_waist_moving_frame_positions.py'))
base=importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
L=base.L
N=base.N
W=base.module('3f95_short_waist_true_peak_positions')

def prices(g, obs, keep, affine=None):
    _,res,v,u,peak=obs
    e,f,d=res.T
    plus=e+d+np.hypot(e-d,np.sqrt(2)*f)
    ea,fa,da=(e,f,d) if affine is None else affine
    minus=-ea-da+np.hypot(ea-da,np.sqrt(2)*fa)
    sign=np.where(plus>=minus,1.,-1.)
    peak=np.maximum(plus,minus)
    angle=.5*np.arctan2(np.where(sign>0,np.sqrt(2)*f,-np.sqrt(2)*fa),np.where(sign>0,e-d,da-ea))
    labels=np.array(g.labels)
    radial=np.minimum((labels[:,1]*30).astype(int),29)
    phi=np.arccos(np.clip(np.cos(3*labels[:,2]),-1,1))/np.pi
    b=800*labels[:,0].astype(int)+24*radial+np.minimum(23,(24*phi).astype(int))
    ix=np.argsort(-peak)
    _,ind=np.unique(b[ix],return_index=True)
    ids=ix[np.sort(ind)[:keep]]
    return [(int(i),float(sign[i]),np.cos(angle[i]),np.sin(angle[i])) for i in ids]


def priced_step(c,gs,ob,dirs,include_curvature=True):
    from scipy.optimize import linprog
    gs0=gs[0]
    # Select actual signs and orientations on the parent and on every nonlinear trial.
    cuts=[];old=np.array([v[0]['peak'] for v in ob])
    mat=np.stack(dirs).reshape(len(dirs),gs0.S.nr,gs0.S.nu,3)
    geometry=[]
    for g in gs if include_curvature else []:
        row=W.Data(g,c)
        for jac,intercept in row.walls(12,2.696,0.,scale=1.):
            block=jac.reshape(len(jac),-1)@mat.reshape(len(dirs),-1).T
            geometry.append(np.column_stack([block,intercept]))
    geometry=np.vstack(geometry) if geometry else None
    winner=None
    scaled=None
    for ex in range(13):
        if ex==0:
            selected=[prices(g,z,26) for g,z in zip(gs,ob)]
        else:
            selected=[prices(g,gg,14,rr) for g,gg,rr in zip(gs,proposal,affine)]
        for ig,rows in enumerate(selected):
            g=gs[ig];_,_,V,U,_=ob[ig]
            for i,sg,p,q in rows:
                off=i
                for (r,a),(s,ar),(_,au) in zip(g.B[0].factors,g.B[1].factors,g.B[2].factors):
                    num=r.shape[0]*len(g.u)
                    if off<num:break
                    off-=num
                jj,kk=divmod(off,len(g.u))
                rr=r.getrow(jj).toarray().ravel();rs=s.getrow(jj).toarray().ravel()
                band=(p*g.l[i]*rs[:,None]*a[kk]+q*g.m[i]*rr[:,None]*au[kk])
                vec=p*V[i]+q*U[i]
                cov=np.einsum('nkjc,kj->nc',mat,band,optimize=True)
                delta=(scaled@cov) if sg>0 and scaled is not None else np.zeros_like(vec)
                gr=2*sg*(cov@(vec+delta))
                val=sg*(vec@vec-1)-delta@delta
                cuts.append(np.r_[gr,val]/old[ig])
        J=np.asarray(cuts)
        if ex==0:
            scale=1/np.maximum(np.max(abs(J[:,:-1]),axis=0),.025)
        m=J.shape[1]-1
        A=np.c_[J[:,:-1]*scale,-np.ones(len(J))]
        b=J[:,-1]
        if geometry is not None:
            A=np.vstack([A,np.c_[geometry[:,:-1]*scale,np.zeros(len(geometry))]])
            b=np.r_[b,geometry[:,-1]]
        out=linprog(np.r_[np.zeros(m),1.],A_ub=A,b_ub=-b,
                    bounds=[(-.9,.9)]*m+[(0.,None)],method='highs')
        if not out.success:
            break
        scaled=scale*out.x[:-1]
        dx=np.einsum('n,nij->ij',scaled,np.asarray(dirs))
        paths=[L.curve(g,o,dx) for g,o in zip(gs,ob)]
        order=sorted([(max(L.peak(h,a)/x for h,x in zip(paths,old)),a) for a in (1.,.7,.45,.27,.14,.08,.04,.015)])
        for frac,amount in order:
            if frac>=1-1e-9 or (winner is not None and frac>=winner[2]['actual_ratio']):continue
            y=c+amount*dx
            obs2=[g.evaluate(y,True) for g in gs]
            if max(z[0]['peak']/e for z,e in zip(obs2,old))>=1 or max(z[0]['K'] for z in obs2)>=2.697:continue
            im=gs[1].compare(y)
            if im['held_sample']>.19 and im['D_sample']<3.698:
                winner=(max(z[0]['peak'] for z in obs2),y,dict(rows=[z[0] for z in obs2],phase_images=im,active_directions=m,
                         exchange=ex+1,scale=amount,convex_cut_ratio=out.fun,actual_ratio=frac))
                break
        if winner is not None and winner[2]['actual_ratio']<out.fun+0.004:break
        proposal=[g.evaluate(c+dx,True) for g in gs]
        affine=[base+lin for base,lin,quad in paths]
    return winner



if __name__=='__main__':
    flags=argparse.ArgumentParser(add_help=False)
    flags.add_argument('--metric-cuts-only',action='store_true')
    opts,remaining=flags.parse_known_args()
    sys.argv=[sys.argv[0],*remaining]
    base.prices=prices
    base.priced_step=functools.partial(priced_step,include_curvature=not opts.metric_cuts_only)
    base.main()
