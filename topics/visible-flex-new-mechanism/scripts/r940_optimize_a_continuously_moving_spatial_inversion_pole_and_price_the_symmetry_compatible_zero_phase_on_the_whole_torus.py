"""Screen and move equal-area Möbius images of nine complete, marked conformal tori."""
import json
import time
from pathlib import Path

import numpy as np
from scipy.ndimage import map_coordinates
from scipy.optimize import minimize
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist,pdist

import mobius as M
from restore_charts import load_states

DSAFE=9.94942736
RSPACE=6.0
FREQ=np.array([[0,1],[0,2],[0,3],[0,4],[1,1],[1,2],[2,0],[2,1],[2,2]],int)


def shifted(A,d):
    n,m=A.shape[:2];shift=d*m
    nearest=int(np.rint(shift))
    if abs(shift-nearest)<1e-11:return np.roll(A,-nearest,axis=1)
    i,j=np.indices((n,m),dtype=float);coords=np.stack([i,j+shift])
    a=A.reshape(n,m,-1)
    result=np.stack([map_coordinates(a[:,:,k],coords,order=3,mode='grid-wrap') for k in range(a.shape[-1])],axis=-1)
    return result.reshape(A.shape)


def knots(par):
    p=np.asarray(par).reshape(3,2)
    return np.stack([p[:,0],np.zeros(3),p[:,1]],axis=1)


def pole_at(t,par):
    p=knots(par)
    # Quadratic Bezier gives a single continuous pole path on all phases.
    return (1-t)**2*p[0]+2*t*(1-t)*p[1]+t*t*p[2]


def make_design(states,phase,kind):
    nx,ny=states[0]['density'].shape
    area0=np.mean(states[0]['density'])
    ids=np.linspace(0,nx*ny-1,143,dtype=int)
    rng=np.random.default_rng(1862)
    many=rng.choice(nx*ny,min(nx*ny,280),replace=False)
    i,j=np.triu_indices(len(many),1);i=many[i];j=many[j]
    X0=states[0]['X'].reshape(-1,3)
    Xe=shifted(states[-1]['X'],phase).reshape(-1,3)
    before=np.linalg.norm(X0[i]-X0[j],axis=1)
    after=np.linalg.norm(Xe[i]-Xe[j],axis=1)
    subset=np.unique(np.r_[np.argsort(-(abs(after-before)))[:450],np.argsort(-before)[:180],
                             np.argsort(-after)[:180],rng.choice(len(i),350,replace=False)])
    i,j,before,after=i[subset],j[subset],before[subset],after[subset]
    chosen=[]
    for row in states:
        t=row['t'];move=phase*t
        X=shifted(row['X'],move).reshape(-1,3)
        m=shifted(row['density'],move).ravel()
        if m.min()<=0:raise ArithmeticError('interpolated mass failed')
        chosen.append(dict(t=t,X=X,m=m,x2=(X*X).sum(axis=1),Y=row['X'].reshape(-1,3),
                           N=row['N'].reshape(-1,3),K=row['k'].reshape(-1,2),raw_r=row['raw_r']))
    def lift(X,mass):
        x=X/5.
        return np.column_stack([np.ones(len(x)),x,(x*x).sum(axis=1)])/np.sqrt(mass/np.mean(mass))[:,None]
    V0=lift(X0,chosen[0]['m'])
    V1=lift(Xe,chosen[-1]['m'])
    Afinal=np.column_stack([V0,-V1])/np.sqrt(len(V0))
    sv=np.linalg.svd(Afinal,compute_uv=False)
    spectral_lower=float(sv[-1]/np.max(np.linalg.norm(V0,axis=1)))
    def eval(par,all_fields=False):
        b0=pole_at(0,par)
        D=DSAFE/(1.-(DSAFE*np.linalg.norm(b0)/2)**2)
        required=D/10
        mu0=None;A0=None
        rows=[];price=0.;focal=1.;rolled=1.;global_r=np.inf
        for idx,row in enumerate(chosen):
            t,X,mu=row['t'],row['X'],row['m']
            RBASE=row['raw_r']
            b=pole_at(t,par);bb=b@b
            d=1-2*X@b+bb*row['x2']
            mass=mu/d**2
            area=np.mean(mass)
            if idx==0:
                A0=area
                mu0=mass
                d0=d.copy()
            scale=np.sqrt(A0/area)
            r=scale**2*mass/mu0
            log=np.log(r)
            price+=(np.mean(log**2)+.075*np.mean(log**4))/len(chosen)
            raw=row['Y'];dn=1-2*raw@b+bb*(raw*raw).sum(axis=1)
            gN=2*np.sum((bb*raw-b)*row['N'],axis=1)
            K=(dn[:,None]*row['K']-gN[:,None])/scale
            mm=1.-required*np.max(abs(K))
            focal=min(focal,mm)
            denom=dn+RBASE*abs(gN)
            safe=np.min(scale*RBASE/denom)
            rolled=min(rolled,safe/required-1.)
            pole_bound=np.linalg.norm(b)
            major=(1+RSPACE*pole_bound)**2+2*RBASE*pole_bound*(1+RSPACE*pole_bound)
            global_r=min(global_r,scale*RBASE/major)
            if all_fields:
                yy=scale*(X-row['x2'][:,None]*b)/d[:,None]
                prox=M.covariance_residual((X0-dummy0[:,None]*b0)/d0[:,None],yy) if idx else (0.,0.,None)
                rows.append(dict(t=t,b=b.tolist(),scale=scale,raw_area=area,desired_area=A0,
                         normalized_mass_range=[float(r.min()),float(r.max())],logrms=float(np.mean(log**2)**.5),
                         logmax=float(np.max(abs(log))),sampled_kmax=float(np.max(abs(K))),
                         supplied_ball_radius=float(safe),uniform_ball_lower_bound=scale*RBASE/major,
                         potential_pole_clearance=1/pole_bound-RSPACE-2*RBASE if pole_bound else None,
                         sampled_fit_rms=prox[0],sampled_fit_max=prox[1]))
        delta_before=before/np.sqrt(d0[i]*d0[j])
        delta_after=scale*after/np.sqrt(d[i]*d[j])
        gap=abs(delta_after-delta_before)/2
        hit=np.argmax(gap)
        amp=gap[hit]
        return dict(cost=price,focal=focal,rolled=rolled,macro=amp,diam_bound=D,
             linear_lift_lower=spectral_lower,linear_lift_spectrum=sv.tolist(),uniform_ball_lower_bound=global_r,margin=amp-.3*D,ids=[int(i[hit]),int(j[hit])],rows=rows)
    dummy0=np.sum(X0*X0,axis=1)
    return eval


def candidate(states,phase,kind):
    fun=make_design(states,phase,kind)
    zero=np.zeros(6);cache={}
    def get(p):
        key=tuple(p)
        if key not in cache:cache[key]=fun(p)
        return cache[key]
    def con(p):
        z=get(p)
        geometry=z['rolled'] if kind=='ball' else z['focal']
        return np.r_[geometry,z['margin']/3,.125**2-np.sum(knots(p)**2,axis=1)]
    base=get(zero)
    # End positions are free apart from the geometric two-mark objective.
    start=zero if base['margin']>=0 else np.array([.035,.015,0.,0.,-.035,-.015])
    solve=minimize(lambda p:get(p)['cost'],start,method='SLSQP',bounds=[(-.125,.125)]*6,
                  constraints=[dict(type='ineq',fun=con)],options=dict(maxiter=38,ftol=2e-8,disp=False))
    z=fun(solve.x,True)
    z.update(phase=phase,start_cost=base['cost'],base_macro=base['macro'],params=solve.x.tolist(),
             constraint=kind,status=str(solve.message),success=bool(solve.success),nfev=len(cache))
    return z


def arrays(raw,n,m):
    v=(np.arange(n)+.319)/n;u=(np.arange(m)+.217)/m
    labels=np.stack(np.meshgrid(v,u,indexing='ij'),axis=-1).reshape(-1,2)
    states=[]
    for x in raw:
        W,N,G,II=x['world'](labels)
        inv=np.linalg.inv(np.linalg.cholesky(G))
        k=np.linalg.eigvalsh(inv@II@inv.swapaxes(-1,-2))
        states.append(dict(t=x['t'],raw_r=x['raw_r'],density=np.sqrt(np.linalg.det(G)).reshape(n,m),
                          X=W[:,0].reshape(n,m,3),N=N.reshape(n,m,3),k=k.reshape(n,m,2)))
    return states


def exact_held(raw,phase,params):
    n,m=51,141;v=(np.arange(n)+.3217)/n;u=(np.arange(m)+.2293)/m
    h=np.stack(np.meshgrid(v,u,indexing='ij'),axis=-1).reshape(-1,2)
    sent={};rows=[]
    for j,x in enumerate(raw):
        t=x['t'];b=pole_at(t,params);W,N,G,II=x['world'](h+np.array([0.,t*phase]))
        Y,nn=M.image_normal(W[:,0],N,b);_,d,_=M.factors(W[:,0],b)
        density=np.sqrt(np.linalg.det(G));ar=np.mean(density/d**2)
        if not j:A0=ar
        scale=np.sqrt(A0/ar)
        yy=scale*Y;jet=M.image_six(W,b,scale)
        err=float(np.max(abs(jet[:,0]-yy)))
        newG=G*(scale/d)[:,None,None]**2
        if not j:
            ref=yy.copy();refG=newG.copy();refN=nn.copy()
            A=np.linalg.inv(np.linalg.cholesky(refG))
        spectrum=np.linalg.eigvalsh(A@newG@A.swapaxes(-1,-2))
        kg=np.linalg.inv(np.linalg.cholesky(G));k=np.linalg.eigvalsh(kg@II@kg.swapaxes(-1,-2))
        knew=M.principal(W[:,0],N,k,b,scale)
        ri=0.
        for off in range(0,len(yy),240):ri=max(ri,float(np.max(cdist(yy[off:off+240],yy))))
        if not j:Dheld=ri
        radius=Dheld/10
        missing=[]
        tree=cKDTree(yy)
        for sign in (-1,1):
            distances,indices=tree.query(yy+sign*radius*nn,k=6)
            distances=np.where(indices==np.arange(len(yy))[:,None],np.inf,distances)
            missing.append(float(distances.min()-radius))
        ds,ind=cKDTree(yy-radius*nn).query(yy+radius*nn,k=6)
        ds=np.where(ind==np.arange(len(yy))[:,None],np.inf,ds)
        approx,upper,_=M.covariance_residual(ref,yy)
        half=0.;hit=None
        for off in range(0,len(yy),170):
            dr=abs(cdist(ref[off:off+170],ref)-cdist(yy[off:off+170],yy))/2
            ix=np.unravel_index(np.argmax(dr),dr.shape)
            if dr[ix]>half:half=float(dr[ix]);hit=[int(off+ix[0]),int(ix[1])]
        density=newG[:,0,0]*0+np.sqrt(np.linalg.det(newG));F=np.exp(2j*np.pi*(h@FREQ.T))
        weights=density/density.sum()
        moment=weights@F
        if not j:mzero=moment.copy()
        rows.append(dict(t=t,finite_D=ri,finite_r=radius,all_O3_rms=approx,selected_rigid_max=upper,
                         best_two_mark_half=half,witness=hit,area=ar*scale**2,scale=scale,
                         G_range=[float(spectrum.min()),float(spectrum.max())],
                         max_abs_k=float(np.max(abs(knew))),ordinary_margins=missing,
                         opposite_margin=float(ds.min()-2*radius),exact_position_error=err,
                         normalized_moment_change=list(abs(moment-mzero))))
        sent['native_six_'+str(j)]=jet;sent['normal_'+str(j)]=nn;sent['G_'+str(j)]=newG
    return rows,sent


def main():
    out=Path('result');out.mkdir(exist_ok=True);fd=M.test_jets();start=time.monotonic()
    raw,finer=load_states()
    small=arrays(raw[::2],16,64)
    zeros=make_design(small,0.,'ball')(np.zeros(6),True)
    print('ZERO_NORMALIZED_PHASE',json.dumps(zeros['rows']),flush=True)
    attempts=[]
    for phase in (0.,.09375,-.09375,.1875,-.1875,.25,-.25,.375,-.375,.5):
        for kind in ('focal','ball'):
            z=candidate(small,phase,kind);attempts.append(z)
            log={k:v for k,v in z.items() if k!='rows'}
            print('ACTUAL_AMBIENT_MOBIUS',json.dumps(log),flush=True)
        (out/'physical-moving-poles-and-phases.json').write_text(json.dumps(dict(finite_difference=fd,zero_phase=zeros,attempts=attempts),indent=2)+'\n')
    def sortkey(z):
        violation=max(0.,-z['margin']/3,-z['focal'])
        return (violation>1e-4,violation if violation>1e-4 else 0.,z['cost'])
    best=min(attempts,key=sortkey)
    held,new=exact_held(raw,best['phase'],best['params'])
    indep,unused=exact_held(finer,best['phase'],best['params']) if finer else ([],{})
    zeroheld,_=exact_held(finer or raw,0.,np.zeros(6))
    rec=dict(phase=best['phase'],parameters=best['params'],held=held,finer=indep,zero_phase_held=zeroheld)
    (out/'true-nine-phase-conformal-ambient-family.json').write_text(json.dumps(rec,indent=2)+'\n')
    np.savez_compressed(out/'actual-nine-phase-Mobius-spatial-two-jets.npz',**new)
    print('ACTUAL_MOVING_POLES_FINAL',json.dumps(rec),time.monotonic()-start,flush=True)


if __name__=='__main__':main()
