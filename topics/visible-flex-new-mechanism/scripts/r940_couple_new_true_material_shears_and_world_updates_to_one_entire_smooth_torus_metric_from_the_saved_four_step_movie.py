"""Joint physical and material tensor updates on the saved, genuine four-step world.

The reference is a single spatial field from the 17 fixed phases of the
unmodified four-step parent. The proposed material perturbations vanish at
both certified macroscopic labels and are globally invertible by a derivative
bound. The two components of each material derivative enter the same finite
minimax problem as all thirty world derivatives and both focal inequalities.
"""
from pathlib import Path
from fractions import Fraction as F
import time,json
import numpy as np
from flint import ctx
import r940_change_the_actual_parallel_torus_in_world_space_under_the_full_harmonic_material_tensor_and_its_two_principal_curvatures as physical
jet=physical.jet
chart=physical.chart
NT=physical.NT
f2=np.array([969,2249]);marks=chart.grid(64,40)[f2]
modes=[(0,0)]+[(i,j) for i,j in [(1,0),(0,1),(1,1),(1,-1),(2,0),(0,2),(2,1),(2,-1),(3,0),(1,2)]]
keys=[(i,j,k) for i,j in modes for k in range(1 if i==j==0 else 2)]
K=2*len(keys)
BETA=16.
def matfunc(a,op):
    w,V=np.linalg.eigh(a)
    if op is np.log and w.min()<=0:raise ArithmeticError('matrix logarithm domain')
    return (V*op(w)[...,None,:])@V.swapaxes(-2,-1)
def regbasis(z):
    w=np.ones(len(z));dw=np.zeros((len(z),2))
    for p in marks:
        a=2*np.pi*(z-p);d=2-np.cos(a).sum(1);f=d/(d+.3);df=2*np.pi*np.sin(a)*(.3/(d+.3)**2)[:,None]
        dw=dw*f[:,None]+w[:,None]*df;w*=f
    v=[];j=[];bounds=[]
    for i,k,f in keys:
        mode=np.array([i,k]);a=2*np.pi*(z@mode)
        phi=np.cos(a) if f==0 else np.sin(a)
        g=(-np.sin(a) if f==0 else np.cos(a))[:,None]*(2*np.pi*mode)
        v.append(phi*w);j.append(phi[:,None]*dw+g*w[:,None]);bounds.append(12+7*(abs(i)+abs(k)))
    return np.stack(v,axis=1),np.stack(j,axis=2),np.repeat(bounds,2)
def expand(B,G):
    n,k=B.shape;eye=np.eye(2)
    vals=np.einsum('pk,ij->pikj',B,eye).reshape(n,2,k*2)
    jacs=np.einsum('pak,ij->paikj',G,eye).reshape(n,2,2,k*2)
    return vals,jacs
def mapping(m,t,z,theta):
    c=physical.linear(theta,t).reshape(len(keys),2)
    B,G,_=regbasis(z)
    v=B@c;J=np.eye(2)[None]+np.einsum('pak,ki->pai',G,c)
    W,mt,p=m.registered(t,(z+v)%1)
    return (W,J@mt,p),(mt,J,B,G)
def full_metric(m,t,data,c):
    g=physical.state(m,t,data,c)['mat'];return g@g.swapaxes(1,2)
def common_metric(m,z,par,tilt=BETA):
    # Reference whitened using a smooth Cholesky congruence. Both sums of
    # matrix exponentials are positive; their logs define a regular field
    # also at repeated eigenvalues. This construction does not assume that
    # the exponentials of different positive matrices commute.
    ts=[F(j,16) for j in range(17)]
    gs=[full_metric(m,t,m.registered(t,z),par) for t in ts]
    L=np.linalg.cholesky(gs[0]);W=np.linalg.inv(L)
    log=matfunc(W[None]@np.asarray(gs)@W.swapaxes(1,2)[None],np.log)
    hi=matfunc(matfunc(tilt*log,np.exp).mean(0),np.log)
    low=matfunc(matfunc(-tilt*log,np.exp).mean(0),np.log)
    H=L@matfunc((hi-low)/(2*tilt),np.exp)@L.swapaxes(1,2)
    return np.linalg.inv(np.linalg.cholesky(H))
def material_load(m,t,data,meta,co,L):
    W,mt,p=data;inv,J,B,G=meta
    cur=physical.state(m,t,data,co)['W'];d=cur[:,1:3];Treg=inv@d
    q=physical.linear(m.co,t);b=jet.spline_all(p,chart.NX,chart.NY)
    h=np.stack([b[j]@q for j in (3,4,4,5)],axis=1).reshape(-1,2,2,2)
    subj=cur[:,[3,4,4,5]].reshape(-1,2,2,3)-np.einsum('pijc,pcd->pijd',h,Treg,optimize=True)
    H=np.einsum('pai,pbj,pijd->pabd',inv,inv,subj,optimize=True)
    v,dv=expand(B,G)
    dT=np.einsum('paik,pid->padk',dv,Treg,optimize=True)+np.einsum('pai,pijd,pjk->padk',J,H,v,optimize=True)
    return np.einsum('pab,pbdk->padk',L,dT)
def retest(m,times,z,co,th,wh):
    rows=[]
    for t in times:
        data,_=mapping(m,t,z,th)
        rows.append(physical.costs(m,t,data,co,wh,True))
    return physical.summary(rows)
def choose(m,times,z,co,th,wh):
    rows=[]
    for t in times:
        data,_=mapping(m,t,z,th)
        rows.append(physical.costs(m,t,data,co,wh,False))
    return physical.summary(rows)
def macro(m,co):
    # The material map fixes these labels identically. The separate two exact
    # initial macro labels and the endpoint test therefore have a common map.
    end=[]
    for t in (F(0),F(1)):
        X,_=m.registered(t,marks,True);a=physical.state(m,t,m.ends[int(t)],co)['scale'];Y=X.copy()
        for k,f in physical.neighboring(t):
            if f and np.any(co[k]):
                q=np.exp(-.5*np.sum((X[:,None]-m.anchor[k])**2,axis=-1)/physical.WIDTH**2)
                Y+=f*(q*co[k])@m.direction[k]
        end.append(float(a*np.linalg.norm(Y[0]-Y[1])))
    return abs(end[1]-end[0])/2
def main():
    tic=time.monotonic();ctx.prec=120;m=physical.Movie()
    old=np.load(next(Path('four-world').rglob('true-harmonic-material-world-torus-with-its-actual-nine-time-shape-coefficients.npz')))
    par=old['coef'];m.anchor=old['world_centers'];m.direction=old['world_directions']
    if not np.any(par):raise ArithmeticError('missing accepted four-step source')
    co=par.copy();th=np.zeros((NT,K))
    z=chart.grid(61,33,(.177,.627));ts=[F(i,8) for i in range(9)]
    for i in (0,1):
        if not hasattr(m,'ends'):m.ends={}
        m.ends[i]=m.registered(F(i),marks)
    wh=common_metric(m,z,par)
    zz=chart.grid(69,37,(.491,.787));tt=[F(j,12) for j in range(13)];ww=common_metric(m,zz,par)
    finest=chart.grid(97,53,(.529,.713));ft=[F(j,32) for j in range(33)];fw=common_metric(m,finest,par)
    parent=base=retest(m,tt,zz,co,th,ww);history=[];steps=0;bnd=regbasis(z)[2]
    for it in range(3):
        dc=np.zeros_like(co);dt=np.zeros_like(th)
        for k,t in enumerate(ts[1:],start=1):
            data,meta=mapping(m,t,z,th)
            d=physical.phase_update(m,t,data,co,wh,material_load(m,t,data,meta,co,wh),material_trust=.0008)
            dc[k]=d[:co.shape[1]];dt[k]=d[co.shape[1]:]
        tests=[];accepted=False
        for a in (1.,.5,.25,.125,.0625):
            ct=co+a*dc;vt=th+a*dt
            lip=float((abs(vt)*bnd).sum(1).max())
            if lip>=.89:continue
            worldlip=float(np.exp(-.5)/physical.WIDTH*np.sum(abs(ct),axis=1).max())
            if worldlip>.9:continue
            val=retest(m,tt,zz,ct,vt,ww);mk=macro(m,ct)
            tests.append(dict(step=a,cost=val,macro=mk,material_lip=lip,world_lip=worldlip))
            if val[0]<base[0]-1e-5 and val[3]>min(physical.R,parent[3]-.00004) and mk>.3*physical.DMAX+.001:
                co,th,base=ct,vt,val;accepted=True;steps+=1;break
        history.append(tests);print('WORLD AND REAL MATERIAL UPDATE',it,accepted,base,flush=True)
        if not accepted:break
    oldf=retest(m,ft,finest,par,np.zeros_like(th),fw);new=retest(m,ft,finest,co,th,fw)
    mk=macro(m,co);use=bool(new[0]<oldf[0] and new[3]>min(physical.R,oldf[3]-.00004) and mk>.3*physical.DMAX+.001)
    cv=co if use else par;tv=th if use else np.zeros_like(th)
    out=dict(parent_smooth_target=oldf,candidate=new,accepted=use,actual_steps=steps,macro=mk,
        material_lip=float((abs(tv)*bnd).sum(1).max()),world_lip=float(np.exp(-.5)/physical.WIDTH*np.sum(abs(cv),axis=1).max()),
        sites=len(finest),time_samples=len(ft),target_phases=17,beta=BETA,seconds=time.monotonic()-tic)
    np.savez_compressed('new-physical-torus-and-its-full-positive-material-shears-with-a-single-smooth-metric.npz',
        coef=cv,material=tv,proposed_world=co,proposed_material=th,world_centers=m.anchor,world_directions=m.direction,
        target_parent=48138277001,target_phases=17,sharpness=BETA,reference_weights=m.weights)
    Path('physical_and_material_common_torus_metric_continuation.json').write_text(json.dumps(dict(summary=out,history=history)))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
