"""Change an entire marked torus by Cartesian Fourier control fields constrained by both signed rolling spheres."""
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,os
import numpy as np
from flint import ctx
from scipy import sparse
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import physical_product_coframe_update as law
import physical_bottleneck as movie
from actual_conformal_crossover import RUN,HASH,REPORT,PARAMETERS
from returned_marked_physical_shears import target
from returned_conformal_control_patches import focus
from certified_complete_conformal_crossover import FULL,PROOF
OUT='joint_nonlocal_normal_ball_focal_and_metric_changes_of_the_complete_conformal_crossover.json'
PAR='accepted_periodic_cartesian_world_with_the_original_conformal_tensor_and_two_ball_constraints.npz'
FREQ=[(i,j) for i in range(5) for j in range(-4,5) if i*i+j*j<=19 and (i>0 or j>0)]
KN=np.array([0,3,12,34,68,104,150,198,240,270,283,298,326,345,376,393,408,430,435])
def temporal(t):
    j=np.clip(np.searchsorted(KN,t,side='right')-1,0,len(KN)-2);u=(t-KN[j])/(KN[j+1]-KN[j])
    return [(j,1-u),(j+1,u)]
def controls():
    q=law.grid(law.SH,0)
    return np.column_stack([v for i,j in FREQ for v in [np.cos(2*np.pi*(i*q[:,0]+j*q[:,1])),np.sin(2*np.pi*(i*q[:,0]+j*q[:,1]))]])
def influence(B,coeff):
    out=[]
    for c in range(0,coeff.shape[1],3):
        take=coeff[:,c:c+3];field=np.zeros((*law.SH,3));field[:,:,:take.shape[1]]=take.reshape(*law.SH,-1)
        out.append(B.jets(field)[:,:,:take.shape[1]])
    return np.concatenate(out,axis=2)
def make_world(K,den,coeff,x):
    form=(coeff@x).reshape(len(x),*law.SH,3)
    Y=K.copy()
    for k,row in enumerate(Y):
        ij=temporal(k);v=sum(w*form[j] for j,w in ij if w)
        Y[k]=row+np.rint(den*v).astype(np.int64)
    return Y
def scalar(t,q,W,B,Y,den):
    k=min(len(Y)-2,int(t));u=t-k;X=B.jets(((1-u)*Y[k]+u*Y[k+1])/den)
    T=X[:,1:3];Z=W@T;ev,V=np.linalg.eigh(Z@Z.swapaxes(1,2));return X,T,ev,V
def signed_pairs(X,N,sign,r):
    sites=X[:,0];count=min(32,len(sites));tree=cKDTree(sites)
    _,ix=tree.query(sites+sign*r*N,k=count)
    d=sites[ix]-sites[:,None,:];d2=np.sum(d*d,axis=2)
    good=d2>(.47*r)**2
    ratios=np.divide(2*sign*r*np.einsum('ij,ikj->ik',N,d),d2,out=np.full(d2.shape,-np.inf),where=good)
    at=np.argmax(ratios,axis=1);rows=np.arange(len(X));v=ratios[rows,at];j=ix[rows,at];return v,j
def records(t,q,W,B,phi,Y,den,r):
    X,T,ev,V=scalar(t,q,W,B,Y,den);N,G,cur,vec=focus(X);rows=[]
    def add(kind,val,d):rows.append((kind,float(val),d.reshape(-1)))
    for sign,side in [(-1,0),(1,1)]:
        err=sign*(ev[:,side]-1)
        for i in np.argsort(-err)[:12]:
            v=V[i,:,side]@W[i];tv=v@T[i];a=v@phi[i,1:3]
            add('gram',err[i],2*sign*a[:,None]*tv)
        fc=sign*r*cur[:,side]
        for i in np.argsort(-fc)[:12]:
            if fc[i]<.72:continue
            v=vec[i,side];c=np.array([v[0]**2,2*v[0]*v[1],v[1]**2]);h=c@X[i,3:6];tv=v@T[i];length=tv@tv
            d1=v@phi[i,1:3];d2=c@phi[i,3:6]-(np.linalg.solve(G[i],T[i]@h)@phi[i,1:3])
            add('focal',fc[i],(sign*r*d2[:,None]*N[i]-2*fc[i]*d1[:,None]*tv)/length)
        score,match=signed_pairs(X,N,sign,r)
        for i in np.argsort(-score)[:12]:
            if score[i]<.70:continue
            j=match[i];d=X[j,0]-X[i,0];dd=d@d;dp=phi[j,0]-phi[i,0]
            tload=np.linalg.solve(G[i],T[i]@d)@phi[i,1:3]
            add('pair',score[i],(2*sign*r*(dp-tload)[:,None]*N[i]-2*score[i]*dp[:,None]*d)/dd)
    return rows
def build(times,q,W,B,phi,Y,den,r,x):
    nvar=x.size;width=x.shape[1]*3;columns=[];values=[];ind=[0];rhs=[]
    for t in times:
        weights=temporal(t);base=sum(w*x[k].ravel() for k,w in weights if w)
        for kind,old,d in records(t,q,W,B,phi,Y,den,r):
            for k,w in weights:
                if w:
                    columns.extend(range(k*width,(k+1)*width));values.extend(w*d)
            limit=0. if kind=='gram' else 1.
            if kind=='gram':columns.append(nvar);values.append(-1.)
            ind.append(len(columns));rhs.append(limit-old+d@base)
    return sparse.csr_matrix((values,columns,ind),shape=(len(rhs),nvar+1)),np.asarray(rhs)
def initial(K,den,ref,rd,w,c,f,fd,raw,row,cap,clock,proof,prod):
    o=Path('world');rr=dict(finished=False,source=RUN,archive=HASH,directed_parent=proof['total_positive'],knots=KN.tolist(),frequencies=FREQ,trials=[],selected=None)
    def save():(o/OUT).write_text(json.dumps(rr))
    # Both directed ray locations and both original grid peaks remain in every proposal fit.
    fine=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)])
    extra=[np.array([.07113659381866455,.0384242981672287]),np.array([.5542705804109573,.3491900861263275])]
    for k,u,i in row['independent']['arg']:extra.append(fine[i])
    hot=np.vstack([[(p+[dx,dy])%1 for dx in (-.003,0,.003) for dy in (-.003,0,.003)] for p in extra])
    fine=np.vstack([fine,hot]);q=np.vstack([law.grid((39,41),.33),law.grid((43,47),.78),hot])
    B=law.Basis(q,*law.SH,2);W=target(q,ref,rd,w,c,f,fd);C=controls();phi=influence(B,C)
    Bf=law.Basis(fine,*law.SH,1);Wf=target(fine,ref,rd,w,c,f,fd);r=float(cap/10)
    frames=np.unique(np.r_[KN,np.arange(0,436,7),[.5,282.5,283.5,392.5,393.5]])
    H=np.zeros((len(KN),C.shape[1],3));law.DEN=den;cert=law.parent.certified;cert.DEN=den;cover=law.parent.cover;cover.DEN=den
    rr['baseline']=law.prices(K,Bf,Wf);save()
    # Check a whole spatial column in the three true row types. Freeze the actually chosen material feet and direction.
    t=int(KN[len(KN)//2]);col=min(5,C.shape[1]-1);axis=1
    X,T,ev,V=scalar(t,q,W,B,K,den);N,G,cur,vec=focus(X);i=int(np.argmax(ev[:,1]));v=V[i,:,1]@W[i];v1=vec[i,1]
    score,pairs=signed_pairs(X,N,1,r);idx=int(np.argmax(score));j=pairs[idx];d=X[j,0]-X[idx,0];ds=d@d
    tc=np.array([v1[0]**2,2*v1[0]*v1[1],v1[1]**2]);th=tc@X[i,3:6];a=v1@T[i];na=a@a
    ph=phi[:,:,col];dev=np.zeros_like(X);dev[:,:,axis]=ph
    nlt=(v@ph[i,1:3])*2*(v@T[i])[axis]
    fct=r*(tc@ph[i,3:6]-np.linalg.solve(G[i],T[i]@th)@ph[i,1:3])*N[i,axis]/na-2*r*cur[i,1]*(v1@ph[i,1:3])*a[axis]/na
    dp=ph[j,0]-ph[idx,0];pct=2*r*(dp-np.linalg.solve(G[idx],T[idx]@d)@ph[idx,1:3])*N[idx,axis]/ds-2*score[idx]*dp*d[axis]/ds
    def probe(z):
        Y=X+z*dev;nn=np.cross(Y[:,1],Y[:,2]);nn/=np.linalg.norm(nn,axis=1)[:,None]
        av=v1@Y[i,1:3];ch=Y[j,0]-Y[idx,0];return np.array([np.linalg.norm(v@Y[i,1:3])**2,r*(tc@Y[i,3:6])@nn[i]/(av@av),2*r*(ch@nn[idx])/(ch@ch)])
    step=2.e-7;err=np.abs((probe(step)-probe(-step))/(2*step)-[nlt,fct,pct])/(1+np.abs([nlt,fct,pct]))
    if not np.all(np.isfinite(err)) or max(err)>2.e-6:raise ArithmeticError(('finite-difference checks',err))
    rr['derivative_checks']=err.tolist();save()
    A,b=build(frames,q,W,B,phi,K,den,r,H)
    penalty=np.repeat([1./(1.+i*i+j*j) for i,j in FREQ],2);penalty=np.tile(np.repeat(penalty,3),len(KN))
    trials=[];seen=set()
    for trust in (.00025,.001,.004):
        sol=linprog(np.r_[np.zeros(H.size),1.],A_ub=A,b_ub=b,bounds=list(zip(-trust*penalty,trust*penalty))+[(0,2)],method='highs')
        if not sol.success:continue
        coeff=sol.x[:-1].reshape(H.shape)
        for gain in (1.,.5,.25):
            x=np.rint(coeff*gain*2**32)/2**32;key=x.tobytes()
            if key in seen or not np.any(x):continue
            seen.add(key);Y=make_world(K,den,C,x);D=cert.diameter(Y[0]) if not np.array_equal(Y[0],K[0]) else cap
            ep=law.endpoints(Y,raw,D);p=law.prices(Y,Bf,Wf);row=dict(trust=trust,gain=gain,model=float(sol.fun),independent=p,endpoint=ep,coeff_sha256=hashlib.sha256(key).hexdigest())
            index=len(rr['trials']);rr['trials'].append(row);save();print('true Fourier world with both sphere signs',index,p,D,ep['signed'],flush=True)
            # Save every actual fitted physical control field before a long geometric enclosure.
            np.savez_compressed(o/('conformal-both-spheres-fit-'+str(index)+'.npz'),coefficients=x,frequencies=np.asarray(FREQ),knots=KN,source=RUN,denominator=den)
            if ep['valid'] and p['peak']<rr['baseline']['peak']-1.e-9:trials.append((p['peak'],index,x,D))
    stop=int(os.environ['BOUR_SCIENCE_START'])+307*60
    for _,idx,x,D in sorted(trials,key=lambda q:q[0]):
        rec=rr['trials'][idx];Y=make_world(K,den,C,x);reuse={i:0 for i in range(435) if D<=cap and np.array_equal(Y[i:i+2],K[i:i+2])};first=[int(c[0]) for c in rec['independent']['arg']]
        bad=None
        for k in dict.fromkeys(first+list(range(435))):
            if k in reuse:continue
            for u in (0.,.5,1.):
                X=B.jets(((1-u)*Y[k]+u*Y[k+1])/den);_,_,ev,V=focus(X);i,j=np.unravel_index(np.abs(ev).argmax(),ev.shape)
                if float(D/10)*abs(ev[i,j])>1 and cert.certify_overload(Y[k],Y[k+1],F(u),q[i],V[i,j],D/10):bad=[k,u,q[i].tolist(),V[i,j].tolist()];break
            if bad is not None:break
        if bad is not None:rec['directed_focal_failure']=bad;save();continue
        tube=dict(inherited=sorted(reuse));rec['tube']=tube;save()
        if not movie.geometry(cover,Y,rec['endpoint'],reuse,first,stop,tube,save,'functional-fourier-'+str(idx)):continue
        rr['selected']=idx;np.savez_compressed(o/PAR,controls=Y,coefficients=x,clock=clock,reference_controls=ref,spatial_denominator=den,reference_spatial_denominator=rd,log_metric=f,log_metric_denominator=fd,initial_product=prod,world_sha256=hashlib.sha256(Y.tobytes(order='C')).hexdigest(),choice=idx);save();break
    rr['finished']=True;save();print('accepted entire Cartesian Fourier world',rr['selected'],flush=True)
def main():
    ctx.prec=190;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    receipt=json.loads((p/REPORT).read_text());j=receipt['selected'];row=receipt['trials'][j];geo=row['tube'];ep=row['ep']
    if not receipt['finished'] or not ep['valid'] or set(geo['certified_slabs'])!=set(range(435)) or geo['remaining_box_counts']!=[0,0]:raise ValueError('original physical torus not certified')
    raw=json.loads((p/law.parent.OUT).read_text())
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:ref=z['controls'][[0,-1]];clock=z['clock']
    with np.load(p/PARAMETERS,allow_pickle=False) as z:
        K=z['controls'];den=int(z['spatial_denominator']);rd=int(z['reference_spatial_denominator']);f=z['log_metric'];fd=int(z['log_metric_denominator']);prod=tuple(map(int,z['initial_product']))
        if not np.array_equal(ref,z['reference_controls']) or not np.array_equal(clock,z['clock']) or int(z['choice'])!=j or not np.array_equal(f.ravel(),row['f']) or hashlib.sha256(K.tobytes(order='C')).hexdigest()!=str(z['world_sha256'].item()):raise ValueError('held metric or physical coefficients changed')
    w=prod[0]/8;c=prod[1]/prod[2];cap=F(*ep['D_rational'])
    proof=json.loads((p/PROOF).read_text())
    if not proof['finished'] or not proof['strict_vs_both'] or proof['remaining'] or proof['total_positive']!=271120266 or proof['choice']!=j:raise ValueError('expected the certified full conformal crossover and two directed donors')
    law.parent.certified.prepare()
    initial(K,den,ref,rd,w,c,f,fd,raw,row,cap,clock,proof,prod)
if __name__=='__main__':main()
