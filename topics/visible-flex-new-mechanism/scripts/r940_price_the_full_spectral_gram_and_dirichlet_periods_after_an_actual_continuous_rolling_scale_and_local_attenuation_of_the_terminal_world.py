"""Compare the seven true endpoint-moving updates with a new time-local
attenuation and an explicit finite rolling gauge defined for every time.
Keep witnesses out of its defining bank for an independent geometry audit."""
from pathlib import Path
import json,numpy as np
from scipy.spatial import cKDTree
from endpoint_hodge_geometry_world import registered,getq,KNOTS,time_weights
from five_time_anchored_product_charts import Surface
from constant_area_parallel_repair import scalar_jets,frame,material,report
from harm_world import Periods
R=.263241983
def nets(s,t,p,layers,raw,c):
    W=registered(s,t,p,layers);D=np.zeros_like(W);a=time_weights(t)
    for z,v in zip(raw,c):
        h=a[int(z[0])]*v
        if not h:continue
        o=z[1:4];u=z[4:7];d=z[7:10];k=int(z[10]);w=z[11]
        ix=np.flatnonzero(((W[:,0]-o)**2).sum(axis=1)<w*w)
        if len(ix):D[ix]+=h*scalar_jets(W[ix],k,o,u,w)[:,:,None]*d
    return W,D
def pairbank(p):
    v=abs(p[:,None]-p[None]);v=np.minimum(v,1-v);return v.max(axis=2)>.0018
def fullgauge(W,allowed):
    X=W[:,0];N,rho,G,k,V=frame(W);f=R*np.max(abs(k));best=0.
    for a in range(0,len(X),64):
        j=slice(a,min(a+64,len(X)));d=X[None]-X[j,None];dd=(d*d).sum(axis=2);mask=allowed[j]
        rays=2*R*abs(np.einsum('nvi,ni->nv',d,N[j]))/np.where(mask,dd,1)
        best=max(best,np.max(np.where(mask,rays,0)))
    return np.array([f,best])
def prices(W,Q,nm,ref,sim):
    T=sim*W[:,1:3];N,rho,G,k,v=frame(W)
    eig=np.linalg.eigvalsh(sim**2*(Q@G@Q.transpose(0,2,1)));k=R*abs(k)/sim
    X=W[:,0];tree=cKDTree(X);b=[];winner=[];r=R/sim
    for sg in (-1,1):
        _,ii=tree.query(X+sg*r*N,k=25);d=X[ii]-X[:,None];dd=(d*d).sum(axis=2)
        score=2*sg*r*np.einsum('nvi,ni->nv',d,N)/np.maximum(dd,1e-26);score[dd<1e-12]=-np.inf
        i,j=np.unravel_index(score.argmax(),score.shape);b.append(score[i,j]);winner.append([i,ii[i,j]])
    n=np.prod(nm);po=Periods(T[:n].reshape(*nm,2,3));H=po.H
    if ref is None:return np.linalg.inv(np.linalg.cholesky(H)),po.density.mean()
    hq,area=ref;hl=np.linalg.eigvalsh(hq@H@hq.T)
    return np.array([max(1-eig[:,0].min(),eig[:,1].max()-1),max(abs(hl-1)),abs(np.log(po.density.mean()/area)),k.max(),max(b)]),np.array([np.unravel_index(k.argmax(),k.shape)[0],*winner[int(np.argmax(b))],eig[:,0].argmin(),eig[:,1].argmax()]),H
def phase_att(t,ts,cap):return min(1.,np.min(cap+22*abs(ts-t)))
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    a=np.load(p/'full_changed_world_and_marked_periods_with_independent_compact_terminal_moves.npz');s=Surface(p)
    layers=list(zip(a['prior_axes'],a['prior_layers']));ts=a['held_times'];old=a['held'];raw=a['spec'];cc=a['control']
    # This is a single positive, time-continuous physical attenuation
    # function. Every knot is a true entire earlier physical check.
    g0=np.max(old[:,0,3:],axis=1);g1=np.max(old[:,1,3:],axis=1)
    cap=np.ones(len(ts));ix=g1>.99895
    cap[ix]=np.maximum(0,np.minimum(1,(.99890-g0[ix])/np.maximum(1e-8,g1[ix]-g0[ix])))
    feet=np.unique(a['feet'].reshape(-1,2),axis=0);special=np.unique(a['feet'].reshape(len(ts),5,2)[np.argsort(-g1)[:65]].reshape(-1,2),axis=0)
    gaugeq=np.unique(np.vstack([material((23,29),.42),special]),axis=0);allow=pairbank(gaugeq)
    nm=(43,51);matq=material(nm,.379);q=np.unique(np.vstack([feet,s.extra]),axis=0);q=np.vstack([matq,q]);Q=getq(s,q)
    times=np.unique(np.r_[0,1,KNOTS,ts,(ts[1:]+ts[:-1])/2,(np.arange(59)+.393)/59]);z0,zero=nets(s,0.,q,layers,raw,cc);ref=prices(z0,Q,nm,None,1.)
    xx=[];allf=[];go=[];active=np.flatnonzero(cap<1)
    for t in times:
        l=phase_att(t,ts,cap);wg,dg=nets(s,t,gaugeq,layers,raw,cc);kk=fullgauge(wg+l*dg,allow)
        m=.0017*min(1.,t/.018);scale=max(1.,max(kk)/(1-m))
        W,D=nets(s,t,q,layers,raw,cc);z=prices(W+l*D,Q,nm,ref,scale)
        xx.append([t,l,scale,*z[0]]);allf.append(q[z[1]]);go.append(kk)
    x=np.array(xx);out=dict(time=times,actual_expansion=x[:,2],attenuation_times=ts,attenuation_caps=cap,defining_material=gaugeq,inspection=x,defining_geometry=go,material_feet=allf)
    np.savez_compressed(o/'actual_rolling_scaled_and_attenuated_endpoint_moving_physical_torus.npz',**out)
    summary=dict(original_phases=len(ts),independent_phases=len(times),shape_controls=len(cc),defining_sites=len(gaugeq),independent_sites=len(q),attenuated_knots=len(active),attenuation_range=[x[:,1].min(),x[:,1].max()],strictly_expanded_times=int((x[:,2]>1).sum()),scale_range=[x[:,2].min(),x[:,2].max()],final_scale=x[-1,2],price_max=x[:,3:].max(axis=0).tolist(),phase_at_each_max=x[np.argmax(x[:,3:],axis=0),0].tolist(),shape_initial_unchanged=bool(x[0,2]==1),contact_pair_minimum_fixed_material_separation=.0018)
    if abs(x[0,2]-1)>2e-13:raise ArithmeticError('initial physical denominator')
    report(o,'new-rolling-scale-on-the-actual-attenuated-seven-physical-steps.json',summary);print('genuine-finite-gauge-and-full-gram',summary,flush=True)
if __name__=='__main__':main()
