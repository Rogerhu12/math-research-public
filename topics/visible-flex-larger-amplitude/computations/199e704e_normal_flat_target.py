"""Full-tensor spatial least squares with physical curvature walls at the extended-collar metric."""
import argparse
import hashlib
import importlib
import json
import os
from pathlib import Path

import clarabel
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline

v=importlib.import_module('199e704e_normal_vector')
rim=importlib.import_module('199e704e_normal_rim')
extended=importlib.import_module('199e704e_construction_collar')
from c9e73f4a_normal_schur import Carrier,apply_q

TARGET='8bb6da01458089261021c35f78fbfdc18a8f4dc8ad5a19db40aa565eb49a356a'
FIRST='5a0b3460266142847bbe9c305cf4dfffd52483106a28aff718c24a4e292646ff'


class ShoulderBasis(v.VectorSplines):
    def __init__(self,harmonics,broad=False):
        self.harmonics=np.asarray(harmonics,int)
        if len(harmonics)<1 or np.any(self.harmonics%2) or np.any(np.diff(self.harmonics)<=0):
            raise ValueError('strictly increasing even material harmonics expected')
        super().__init__(len(harmonics))
        # The high angular frequencies were observed in the core shoulder. Keep
        # them only on radial functions overlapping the region at issue.
        knots=self.spline.t;support=(knots[3:-7]<.32)&(knots[7:-3]>.08)
        lo,hi=(.0018,.89) if broad else (.04,.49)
        columns=((self.harmonics[None,:]<14)|support[:,None])&((knots[3:-7]>=lo)&(knots[7:-3]<=hi))[:,None]
        self.active_min=float(np.min(knots[3:-7][np.any(columns,axis=1)]));self.active_max=float(np.max(knots[7:-3][np.any(columns,axis=1)]))
        self.indices=np.flatnonzero(np.broadcast_to(columns,(3,*columns.shape)).ravel())

    def tables(self,t,u):
        ok=(t>=self.cuts[0])&(t<=self.cuts[-1]);r=[]
        for d in range(3):
            b=np.zeros((len(t),self.radials));b[ok]=self.spline(t[ok],d);r.append(b)
        a=[]
        for axis in range(3):
            k=self.harmonics+(axis!=0);trig=np.sin if axis==1 else np.cos
            a.append([trig(u[:,None]*k+d*np.pi/2)*k**d for d in range(3)])
        return r,a


def transferred(inputs,seed):
    target=hashlib.sha256(json.dumps(extended.PARAMS,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    if target!=TARGET or v.digest(seed)!=FIRST:raise ValueError('wrong extended metric or physical seed')
    model=extended.Collar(inputs);norm=inputs/'normal'/'model'/'direction.npz'
    if v.digest(norm)!=v.NORMAL:raise ValueError('wrong physical normal coefficients')
    with np.load(norm,allow_pickle=False) as n:
        Y=Carrier(n['carrier_knots'],n['carrier_coefficients']);sp=BSpline(n['scalar_knots'],n['scalar_coefficients'],3,extrapolate=False)
    k=2*np.arange(sp.c.shape[1])
    def exact_displacement(t,u):
        add=np.zeros((6,len(t),len(u),3));inside=(t>=sp.t[3])&(t<=sp.t[-4]);q=[]
        if np.any(inside):
            y=np.stack([Y.on_tensor_grid(t[inside],u,*d) for d in v.ORDER])
            for a,b in v.ORDER:q.append(sp(t[inside],a)@(np.cos(u[:,None]*k+b*np.pi/2)*k**b).T)
            add[:,inside]=apply_q(add[:,inside],y,q,.25)
        return add,None
    all_add=rim.append_state(exact_displacement,seed)
    def extended_seed(t,u):
        _,X,_,W,P=model.evaluate(t,u);D,_=all_add(t,u);inside=P[...,0].max(axis=1)>extended.START
        if np.any(inside):
            latitude,_=model.endpoint_chart(t[inside],u)
            h=extended.compose(latitude,*extended.gate(latitude[0]));h=-h;h[0]+=1
            D[:,inside]=extended.multiply(h[...,None],D[:,inside])
        return X+D,W
    return model,extended_seed


def rms_step(t,u,X,W,basis,trust,power,waves):
    ee,K,R=v.Frame.values(X,W);metric=np.max(abs(ee),axis=0);peak=float(metric.max());shape=K.shape
    # Oversample broad support and keep the real peaks of each sign in every sector.
    coarse=np.ix_(np.arange(0,len(t),5),np.arange(0,len(u),5));grid=np.arange(K.size).reshape(shape);mutable=np.broadcast_to(((t>=basis.active_min)&(t<=basis.active_max))[:,None],shape)
    metric_idx=np.unique(np.r_[grid[coarse].ravel(),v.select(abs(ee[0]),110),v.select(abs(ee[1]),110)])
    active=np.unique(np.r_[v.select(abs(ee[0]),160,(24,8)),v.select(abs(ee[1]),160,(24,8))])
    active=active[metric.ravel()[active]>.78*peak]
    active=active[mutable.ravel()[active]]
    metric_idx=np.union1d(metric_idx,active);metric_idx=metric_idx[mutable.ravel()[metric_idx]]
    near=K>3.84
    guards=np.unique(np.r_[v.select(K,350,(45,12)),grid[coarse][near[coarse]],v.select(R,150,(25,9))]);guards=guards[mutable.ravel()[guards]];obs=np.union1d(metric_idx,guards)
    i,j=np.unravel_index(obs,shape);pieces=[]
    for q in range(0,len(i),180):
        s=i[q:q+180];h=j[q:q+180]
        pieces.append(v.jacobian(X[:,s,h],W[s,h],basis.cardinal(t,u,s,h)))
    I=np.concatenate([z[0] for z in pieces]);B=np.concatenate([z[1] for z in pieces])
    JI=[sparse.vstack([z[2][k] for z in pieces],format='csr')[:,basis.indices]*trust for k in range(3)]
    JB=[sparse.vstack([z[3][k] for z in pieces],format='csr')[:,basis.indices]*trust for k in range(3)]
    JR=sparse.vstack([z[4] for z in pieces],format='csr')[:,basis.indices]*trust
    del pieces
    g=np.searchsorted(obs,metric_idx);c=np.searchsorted(obs,guards)
    weights=np.sqrt(.012+(metric.ravel()[metric_idx]/peak)**power);weights/=peak*np.sqrt(np.sum(weights**2))
    matrices=[];values=[]
    for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
        w=weights*(np.sqrt(2.) if a!=b else 1.)
        matrices.append(JI[k][g].multiply(w[:,None]));values.append((I[g,a,b]-(a==b))*w)
    M=sparse.vstack(matrices,format='csr');res=np.concatenate(values);n=len(basis.indices)
    P=(M.T@M+sparse.eye(n)*4e-6).tocsc();objective=M.T@res
    rows=[sparse.eye(n),-sparse.eye(n)];rhs=[np.ones(n),np.ones(n)];cones=[clarabel.NonnegativeConeT(n)]*2
    for sign in (-1.,1.):
        A,b=v.psd(v.KWALL*I[c]+sign*B[c],[v.KWALL*x[c]+sign*y[c] for x,y in zip(JI,JB)])
        rows.append(A[:,:n]);rhs.append(b);cones.extend(clarabel.SecondOrderConeT(3) for _ in c)
    rows.append(JR[c]);rhs.append(v.RWALL**2-R.ravel()[guards]**2);cones.append(clarabel.NonnegativeConeT(len(c)))
    # The quotient rows at actual extrema provide a minimax term. They keep an L2
    # tradeoff between different angular stations from worsening the highest branch.
    rows=[sparse.hstack([a,sparse.csr_matrix((a.shape[0],1))]) for a in rows]
    E=I[np.searchsorted(obs,active)]-np.eye(2);h=np.searchsorted(obs,active)
    for sign in (-1.,1.):
        A,b=v.psd(sign*E/peak,[sign*x[h]/peak for x in JI],True)
        rows.append(A);rhs.append(b);cones.extend(clarabel.SecondOrderConeT(3) for _ in h)
    floor=float(np.max(metric[~mutable]));rows.append(sparse.csr_matrix(([-1.],([0],[n])),shape=(1,n+1)));rhs.append(np.array([-floor/peak]));cones.append(clarabel.NonnegativeConeT(1))
    P=sparse.block_diag((P,sparse.csc_matrix((1,1))),format='csc');objective=np.r_[objective,4.]
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_threads=1;settings.max_iter=120
    settings.tol_feas=settings.tol_gap_abs=settings.tol_gap_rel=3e-8
    current_active=set(active.tolist()); curvature_active=set(guards.tolist()); radius_active=set(guards.tolist())
    for wave in range(waves):
        sol=clarabel.DefaultSolver(P,objective,sparse.vstack(rows,format='csc'),np.concatenate(rhs),cones,settings).solve()
        if str(sol.status) not in ('Solved','AlmostSolved'):raise ArithmeticError(str(sol.status))
        step=np.zeros(basis.size);step[basis.indices]=np.array(sol.x[:n])*trust
        trial,Kt,Rt=v.Frame.values(X+basis.jets(t,u,step),W);eet=np.max(abs(trial),axis=0);pred=sol.x[n]*peak
        add=[]
        for field,limit,existing in ((eet,pred,current_active),(Kt,v.KWALL,curvature_active),(Rt,v.RWALL,radius_active)):
            new=np.array([i for i in v.select(field,75,(22,6)) if mutable.ravel()[i] and i not in existing and field.ravel()[i]>limit+2e-7],int)
            existing.update(new.tolist());add.append(new)
        v.report('weighted_tensor_model',wave=wave,metric_sites=len(g),physical_guards=len(c),columns=n,peak=peak,
            model_peak=pred,true_peak=float(eet.max()),true_curvature=float(Kt.max()),added=[len(a) for a in add],
            weighted_rms_before=float(np.linalg.norm(res)),weighted_rms_model=float(np.linalg.norm(M@sol.x[:n]+res)),trust=trust,power=power)
        if wave+1==waves or not any(len(a) for a in add):break
        extra=np.unique(np.concatenate(add));ii,jj=np.unravel_index(extra,shape)
        he,hb,di,db,dr=v.jacobian(X[:,ii,jj],W[ii,jj],basis.cardinal(t,u,ii,jj));di=[d[:,basis.indices]*trust for d in di];db=[d[:,basis.indices]*trust for d in db]
        ge,ce,re=[np.searchsorted(extra,a) for a in add]
        for sign in (-1.,1.):
            if len(ge):
                A,b=v.psd(sign*(he[ge]-np.eye(2))/peak,[sign*d[ge]/peak for d in di],True)
                rows.append(A);rhs.append(b);cones.extend(clarabel.SecondOrderConeT(3) for _ in ge)
            if len(ce):
                A,b=v.psd(v.KWALL*he[ce]+sign*hb[ce],[v.KWALL*x[ce]+sign*y[ce] for x,y in zip(di,db)])
                rows.append(A);rhs.append(b);cones.extend(clarabel.SecondOrderConeT(3) for _ in ce)
        if len(re):
            rows.append(sparse.hstack([dr[re][:,basis.indices]*trust,sparse.csr_matrix((len(re),1))]));rhs.append(v.RWALL**2-R.ravel()[add[2]]**2);cones.append(clarabel.NonnegativeConeT(len(re)))
    return step


def save_state(path,**fields):
    temporary=path.with_suffix('.tmp')
    with temporary.open('wb') as stream:
        np.savez_compressed(stream,**fields)
        stream.flush()
        os.fsync(stream.fileno())
    temporary.replace(path)


def main(step_solver=rms_step):
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('inputs',type=Path);p.add_argument('seed',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--modes',type=int,default=8);p.add_argument('--trust',type=float,default=.0003);p.add_argument('--power',type=float,default=5.)
    p.add_argument('--harmonics',default=None);p.add_argument('--waves',type=int,default=8)
    p.add_argument('--broad-shoulder',action='store_true');p.add_argument('--dense-latitudes',action='store_true');p.add_argument('--start',type=Path);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
    model,base=transferred(a.inputs,a.seed);b=ShoulderBasis([int(z) for z in a.harmonics.split(',')] if a.harmonics else 2*np.arange(a.modes),a.broad_shoulder);t0,u0=v.mesh(model.g)
    if a.start:
        with np.load(a.start,allow_pickle=False) as s:
            if tuple(str(s[k]) for k in ('metric','transfer','normal','material'))!=(TARGET,FIRST,v.NORMAL,v.AXIAL):raise ValueError('wrong continuation')
            if str(s['transfer_recipe'])!='blend_complete_5a0b' or s['normal_step'].item()!=.25:raise ValueError('wrong physical start')
            if not np.array_equal(s['knots'],b.spline.t) or not np.array_equal(s['harmonics'],b.harmonics) or s['coordinates'].shape!=(b.size,):raise ValueError('unsupported starting vector basis')
            z=s['coordinates'].copy()
    else:z=np.zeros(b.size)
    t=np.unique(np.r_[t0 if a.dense_latitudes else t0[::2],b.cuts,(b.cuts[:-1]+b.cuts[1:])/2,model.g.base.ends,model.g.sp.t,model.g.conformal_breaks,.1351712121212121,.13534090909090907]);u=np.unique(np.r_[np.linspace(0,np.pi/2,90),u0,.07427681551965723,.07662421106316569]);X,W=v.fetch(base,t,u)
    step=step_solver(t,u,X+b.jets(t,u,z),W,b,a.trust,a.power,a.waves);steps=(0.,1.,.5,.25,.125,.0625,.025,.01,.004,.001)
    save_state(a.output/'proposal.npz',metric=TARGET,transfer=FIRST,material=v.AXIAL,
               solver=step_solver.__module__,harmonics=b.harmonics,coordinates=z,direction=step,trust=a.trust)
    candidates=[z+alpha*step for alpha in steps];rows=v.audit(base,b,t0,u0,candidates)
    ok=[i for i in range(1,len(steps)) if v.guard(rows[i],rows[0])]
    if not ok:v.report('no_work_grid_acceptance',metric=TARGET);return
    keep=[0]+sorted(ok,key=lambda i:rows[i]['peak'])[:2];tt,uu=v.original_grid(model.g,model.ch)
    grid2=(np.unique(np.r_[t0,t0[:-1]+.213*np.diff(t0)]),np.unique(np.r_[u0,u0[:-1]+.213*np.diff(u0)]))
    holdouts=[v.audit(base,b,lat,lon,[candidates[i] for i in keep]) for lat,lon in ((tt,uu),grid2)]
    valid=[k for k in range(1,len(keep)) if all(v.guard(r[k],r[0]) for r in holdouts)]
    if not valid:v.report('no_independent_acceptance',metric=TARGET);return
    best=min(valid,key=lambda k:max(r[k]['peak'] for r in holdouts));index=keep[best]
    out=a.output/'physical.npz';save_state(out,metric=TARGET,transfer=FIRST,transfer_recipe="blend_complete_5a0b",normal=v.NORMAL,normal_step=.25,material=v.AXIAL,
        knots=b.spline.t,modes=b.modes,harmonics=b.harmonics,coordinates=candidates[index],physical_coefficients=(candidates[index].reshape(3,-1)*b.scale).reshape(3,b.radials,b.modes))
    v.report('accepted_extended_target',metric=TARGET,transfer=FIRST,material=v.AXIAL,state=v.digest(out),alpha=steps[index],
             holdout_peaks=[r[best]['peak'] for r in holdouts],parent_peaks=[r[0]['peak'] for r in holdouts],kD=[r[best]['kD'] for r in holdouts])


if __name__=='__main__':main()
