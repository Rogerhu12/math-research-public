"""Optimize one global height law using both recovered fitted PDEs and whole-surface focal/diameter/support inequalities."""
import json
import sys
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import minimize

from arclength_eighteenth import geometry_only
from curved_material_quadratic import make_rows
from curved_green_stress import new_price
from fitted_both_edges import Fitted, build_model
from full_height_law import height_columns, changed_world, Replay, WIDTHS
from polar_width_sweep import material_feet
from joined_material import member
import strong_polar_source as polar

BLOCKS=('waist','strip','side','rim_to_clip','actual_clip','clip_to_core','turn_angle','pole','polar_extra')
A=np.array([1.,.116,4.])


def invariants(W):
    X=W[:,0]
    U=W[:,1:3]
    N=-np.cross(U[:,0],U[:,1])
    area=np.linalg.norm(N,axis=1)
    if np.min(area)<=0:raise ArithmeticError('singular world frame')
    N/=area[:,None]
    G=U@U.transpose(0,2,1)
    h=np.einsum('nki,ni->nk',W[:,3:],N)
    V=np.linalg.solve(G,U[:,:,1,None])[:,:,0]
    T=(h[:,0]*G[:,1,1]+h[:,2]*G[:,0,0]-2*h[:,1]*G[:,0,1])/area**2
    K=(h[:,0]*h[:,2]-h[:,1]**2)/area**2
    Sv=h[:,0]*V[:,0]**2+2*h[:,1]*V[:,0]*V[:,1]+h[:,2]*V[:,1]**2
    return np.stack((X[:,1],X[:,0]**2+X[:,2]**2,N[:,1],
                     A[0]*X[:,0]*N[:,0]+A[2]*X[:,2]*N[:,2],
                     A[0]*N[:,0]**2+A[2]*N[:,2]**2,T,K,Sv),axis=1)


def residual(data,ctrl,d):
    y,horizontal,ny,support,nAn,T,K,V=data.T
    yh,vc,ac=(col@ctrl for col in height_columns(y))
    p=1+vc
    m=np.maximum(0.,1-ny*ny)
    beta=1+(p*p-1)*m
    if np.min(p)<=0 or np.min(beta)<=0:raise ArithmeticError('nonpositive height speed')
    ell=np.sqrt(beta)/p
    trace=(T-(p*p-1)*V/beta+(ac/p)*ny*m/beta)/ell
    det=(K+(ac/p)*ny*(T*m-V))/(ell*ell*beta)
    principal=.5*abs(trace)+np.sqrt(np.maximum(0.,.25*trace*trace-det))
    radii=2*np.sqrt(horizontal+(y+yh)**2)
    first=(support+A[1]*ny*(y+yh)/p)/ell
    second=(nAn+A[1]*(ny/p)**2)/ell**2
    return np.column_stack((10/d-principal,first-d/10*second-.005,d-radii))


class Capture:
    def __init__(self):
        self.data=[]
        self.coords=[]
        self.world=[]
        self.audit=0.
        self.grid=0
    def add(self,kind,q,t,W,unused=None):
        this=invariants(W)
        self.data.append(this)
        self.world.append(W.copy())
        self.coords.append(np.column_stack((np.full(len(q),self.grid),np.full(len(q),BLOCKS.index(kind)),q,np.broadcast_to(t,q.shape))))
        from curved_pressure_exchange import margins,sample_metrics
        ii=np.unique(np.linspace(0,len(q)-1,3,dtype=int))
        ctrl=np.array([-.0002,.0003,.00001,-.0001,.00002,-.0003,.00015])
        real=margins(sample_metrics(changed_world(W[ii],ctrl)),9.285)
        self.audit=max(self.audit,float(np.max(abs(real-residual(this[ii],ctrl,9.285)))))


def selection(data,coordinates,z):
    # Keep angular/radial diversity by block and sampled error source before the full exchange.
    out=[]
    for grid in np.unique(coordinates[:,0]):
        for block in np.unique(coordinates[coordinates[:,0]==grid,1]):
            ids=np.flatnonzero((coordinates[:,0]==grid)&(coordinates[:,1]==block))
            for k in range(3):
                ix=ids[np.argsort(z[ids,k])[:12]]
                out.extend(ix.tolist())
    return np.unique(out)


def evaluate_full(data,c,d):
    return np.concatenate([residual(data[i:i+18000],c,d) for i in range(0,len(data),18000)])


def constraints(data,c,d):
    return residual(data,c,d).ravel()


def fit(data,coordinates,slopes,parent_d,out):
    c=np.zeros(7)
    base=evaluate_full(data,c,parent_d)
    # The diameter epigraph is free. Determine its exact interval for this whole bank.
    y,h,ny,sp,nan,T,K,V=data.T
    lo=float(np.max(2*np.sqrt(h+y*y)))
    hi=float(np.min(10/(.5*abs(T)+np.sqrt(np.maximum(0,.25*T*T-K))+1.e-100)))
    hi=min(hi,float(np.min(10*(sp+A[1]*ny*y-.005)/(nan+A[1]*ny*ny))))
    print('GEOMETRY_FIELDS_WITHOUT_ANY_FORWARD_PDE_RECOMPUTE',len(data),lo,hi,base.min(0).tolist(),flush=True)
    ids=selection(data,coordinates,base)
    d0=np.clip(parent_d,min(lo,hi),max(lo,hi))
    hist=[]
    feasible=[]
    for stage,trust in enumerate([.003,.01,.025,.05]):
        # If this particular height coordinate cannot repair the whole input, return its exact deficit.
        z=np.r_[c,d0,max(0.,-residual(data[ids],c,d0).min()),max(slopes@c)]
        step=.004 if stage==0 else trust
        c0=z[:7].copy()
        bounds=[(max(-.035,v-step),min(.035,v+step)) for v in c0]+[(9.05,9.48),(0.,2.),(-.05,.05)]
        for exchange in range(10):
            sel=data[ids]
            def cons(v):
                return np.r_[constraints(sel,v[:7],v[7])+v[8],
                             v[9]-slopes@v[:7],
                             .82-(35/32)*np.sum(np.abs(v[:7])/WIDTHS)]
            f=lambda v:200*v[8]+v[9]+.02*np.dot(v[:7],v[:7])
            ans=minimize(f,z,method='SLSQP',bounds=bounds,constraints=[dict(type='ineq',fun=cons)],
                         options=dict(maxiter=140,ftol=2.e-13))
            trial=ans.x
            if not np.all(np.isfinite(trial)):break
            allz=evaluate_full(data,trial[:7],trial[7])
            worst=allz.min(0);hit=np.argmin(allz,axis=0)
            hrec=dict(stage=stage,exchange=exchange,nactive=len(ids),c=trial[:7].tolist(),
                      d=float(trial[7]),e=float(trial[8]),slopes=(slopes@trial[:7]).tolist(),
                      worst=worst.tolist(),material=coordinates[hit].tolist(),actual=[float(x) for x in allz[hit,np.arange(3)]],
                      status=str(ans.message))
            hist.append(hrec)
            (out/'all-geometry-exchanges-and-actual-rank-one-height-directions.json').write_text(json.dumps(hist,indent=2))
            print('REAL_HEIGHT_FULL_GEOMETRY_EXCHANGE',json.dumps(hrec),flush=True)
            if worst.min()>=-3.e-10 and max(slopes@trial[:7])<-1.e-8:
                feasible.append(trial.copy())
            # The fitted primal is only accepted after an independent finite field repricing.
            if worst.min()>=-trial[8]-3.e-9:
                c=trial[:7];d0=float(trial[7]);break
            add=[]
            for k in range(3):
                mask=np.flatnonzero(allz[:,k]<-trial[8]-1.e-9)
                if len(mask):
                    idx=mask[np.argsort(allz[mask,k])[:30]]
                    add.extend(idx.tolist())
            newids=np.union1d(ids,np.asarray(add,dtype=int))
            if len(newids)==len(ids):break
            ids=newids;z=trial
    return feasible,hist


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    art=root/str(cfg['fitted_archive'])
    hist=json.loads(member(art,'whole-prices-under-a-pole-rigid-and-waist-fixed-height-contraction.json').read_text())
    print('PRIOR_REGISTERED_HEIGHT_TABLE_RESTORED',json.dumps(hist),flush=True)
    model,d=build_model(cfg,root);polar.DEL=float(hist['width'])
    capture=Capture();levels=[]
    for j in range(2):
        with np.load(member(art,f'whole-height-exact-material-metric-and-pressure-{j}.npz')) as f:
            source={k:f[k] for k in ('J','relative_Myy','E','y','A','area')}
            angles=f['angles'];radial=[(k,f[k]) for k in BLOCKS[:8]]
        levels.append((source,angles,radial))
        for order in [3,4]:
            atlas=Fitted(model,cfg['speed_coefficients'])
            atlas.window=capture
            capture.grid=2*j+order-3
            geometry_only(atlas,angles,radial,order)
    capture.grid=4
    phi=2*np.pi*np.arange(384)/384
    for v in np.linspace(-polar.DEL,polar.DEL,69):
        xz=material_feet(phi,np.full_like(phi,v))
        W=model.move(model.base.polar_patch(xz[:,0],xz[:,1]))
        capture.add('polar_extra',phi,v,W)
    data=np.concatenate(capture.data);coords=np.concatenate(capture.coords)
    if capture.audit>1.e-7:raise ArithmeticError(('arbitrary eight-scalar world check',capture.audit))
    np.savez_compressed(out/'registered-full-fitted-height-geometry-invariants.npz',
                        invariants=data,materials=coords,audit=capture.audit,polar_width=polar.DEL)
    print('DIRECT_WORLD_HEIGHT_AND_REDUCED_FOCUS_AGREEMENT',capture.audit,flush=True)
    slopes=np.stack([x[0]['relative_Myy'] for x in levels])
    feasible,history=fit(data,coords,slopes,d,out)
    oldJ=np.array([x[0]['J'] for x in levels])
    if not len(feasible):
        print('NO_SAMPLED_FEASIBLE_TWO_PRESSURE_HEIGHT_PROPOSAL',flush=True);return
    ranked=sorted(feasible,key=lambda x:max(slopes@x[:7]))
    seen=set()
    for x in ranked:
        for a in [1.,.75,.5,.25]:
            c=a*x[:7];diam=d+a*(x[7]-d)
            q=tuple(np.round(c,12))
            if q in seen:continue
            seen.add(q)
            margins=evaluate_full(data,c,diam).min(0)
            if min(margins)<-3.e-10:continue
            values=[]
            for source,angles,radial in levels:
                atlas=Replay(source,c)
                rows,n,waist,tail,summary=make_rows(atlas,angles,radial,3)
                if atlas.pos!=len(source['y']):raise ArithmeticError('incomplete fixed source replay')
                values.append(float(new_price(rows,n,waist,tail)))
            print('REAL_GEOMETRY_CONSTRAINED_HEIGHT_AT_BOTH_FITTED_PRICES',diam,c.tolist(),margins.tolist(),values,flush=True)
            if np.all(np.asarray(values)<(1-1.e-8)*oldJ):
                from curved_pressure_exchange import sample_metrics,margins as direct_margins
                direct=np.min(np.stack([direct_margins(sample_metrics(changed_world(W,c)),diam).min(0) for W in capture.world]),axis=0)
                print('FULL_INDEPENDENT_RAW_SIX_JET_REPLAY_OF_PROPOSED_HEIGHT',direct.tolist(),flush=True)
                if np.min(direct)<-3.e-10:continue
                np.savez_compressed(out/'accepted-whole-sphere-fitted-height-and-two-actual-new-prices.npz',
                                    coefficients=c,d=diam,oldJ=oldJ,J=values,margins=margins,independent_raw_margins=direct)
                return


if __name__=='__main__':
    main()
