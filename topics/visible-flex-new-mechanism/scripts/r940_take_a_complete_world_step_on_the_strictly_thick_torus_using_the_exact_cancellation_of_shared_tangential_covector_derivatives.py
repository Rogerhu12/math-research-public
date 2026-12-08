"""Fit and price one physical shared-covector/independent-normal step on the complete thick torus with free initial surface."""
from pathlib import Path
import json
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import pdist
from covector_world import World,Series,material,structure,vector_jet,array
from density_mob import Family
from class_reserve import interp

def pack(P,Q):
    # P is either a symmetric 2x2 matrix or its three unscaled entries.
    if not (P.ndim>=3 and P.shape[-2:]==(2,2)):
        v=P;P=np.empty((*v.shape[:-1],2,2));P[...,0,0]=v[...,0];P[...,0,1]=P[...,1,0]=v[...,1];P[...,1,1]=v[...,2]
    z=Q@P@Q.swapaxes(-1,-2);return np.stack([z[...,0,0],np.sqrt(2.)*z[...,0,1],z[...,1,1]],axis=-1)

def modes(z,series):
    w=series.wave;pos=(w[:,0]>0)|((w[:,0]==0)&(w[:,1]>0));angle=2*np.pi*z@w[pos].T
    atten=1/np.sqrt(1+(w[pos]**2).sum(1))
    return np.c_[np.ones(len(z)),np.cos(angle)*atten,np.sin(angle)*atten]

def fit(worlds,times,series,shape):
    z=material(shape,series.offset);phi=modes(z,series);nf=phi.shape[1];nt=len(worlds);nz=len(z)
    st=[structure(w.jets(z,False)) for w in worlds];G,B,gamma=(np.array([t[i] for t in st]) for i in range(3))
    metric=G.mean(0);Q=np.linalg.inv(np.linalg.cholesky(metric));E=pack(G-metric,Q);B=2*pack(B,Q)
    gamma-=gamma.mean(0);A=2*np.stack([pack(gamma[...,j],Q) for j in range(2)],axis=-1)
    def apply(v):
        data=v.reshape(nt+2,nf);alpha=phi@data[:2].T;f=data[2:]@phi.T
        b=np.einsum('tpik,pk->tpi',A,alpha)+B*f[:,:,None]
        return (b-b.mean(0)).ravel()
    def pull(v):
        b=v.reshape(nt,nz,3);b=b-b.mean(0)
        u=np.einsum('tpik,tpi->pk',A,b).T@phi
        f=(B*b).sum(-1)@phi
        return np.vstack([u,f]).ravel()
    op=LinearOperator((nt*nz*3,(nt+2)*nf),matvec=apply,rmatvec=pull)
    rng=np.random.default_rng(481093);u=rng.normal(size=op.shape[1]);v=rng.normal(size=op.shape[0])
    adj=abs(v@apply(u)-u@pull(v))/(1+abs(v@apply(u)))
    sol=lsmr(op,E.ravel(),damp=1.8,atol=2e-6,btol=2e-6,maxiter=145)
    coef=sol[0].reshape(nt+2,nf);direct=apply(sol[0]).reshape(E.shape)
    pred=float(-2*(E*direct).sum(-1).mean());assert pred<0 and adj<3e-10
    a=series.fit(phi@coef[:2].T,shape);f=np.stack([series.fit((phi@x)[:,None],shape) for x in coef[2:]])
    return a,f,dict(objective=float((E**2).sum(-1).mean()),predicted_derivative=pred,adjoint=adj,
            residual=float(np.linalg.norm(E-direct)/np.linalg.norm(E)),iterations=int(sol[2]),variables=len(sol[0]))

def prices(W,r,endpoint=False):
    X=W[:,0];T=W[:,1:3];C=np.cross(T[:,0],T[:,1]);N=C/np.linalg.norm(C,axis=1)[:,None]
    G=T@T.swapaxes(1,2);Q=np.linalg.inv(np.linalg.cholesky(G))
    B=np.einsum('pi,pabi->pab',N,W[:,[3,4,4,5]].reshape(-1,2,2,3))
    focal=float(np.abs(np.linalg.eigvalsh(Q@B@Q.swapaxes(1,2))).max()*r)
    tree=cKDTree(X);ball=0.;n=len(X)
    for sg in (-1,1):
        _,jj=tree.query(X+sg*r*N,k=10);ii=np.repeat(np.arange(n),10);jj=jj.ravel();valid=(jj!=ii)
        delta=X[jj[valid]]-X[ii[valid]];d=(delta*delta).sum(1);ratio=2*r*sg*(N[ii[valid]]*delta).sum(1)/d
        ball=max(ball,float(ratio.max()))
    diameter=float(pdist(X[ConvexHull(X).vertices]).max()) if endpoint else 0.
    return [focal,ball,diameter,float(np.linalg.det(G).min())]

def signed(X,Y,records):
    ans=[]
    for rec in records:
        ix=rec['labels'];w=np.array(rec['weights']);w=w/w.sum();x=X[ix];y=Y[ix]
        x=x-w@x;y=y-w@y;M=(x.T*w)@y;U,d,V=np.linalg.svd(M)
        signed_sum=d[:2].sum()+rec['sign']*np.linalg.det(U@V)*d[2]
        rms=np.sqrt(max(0.,float(w@((x*x+y*y).sum(1))-2*signed_sum)));ans.append(float(rms))
    return ans

def main():
    prev=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    fam=Family(prev);base=np.load(prev/'geometry-reserved-canonical-conformal-controls.npz')
    ct,cc,cap=base['times'],base['coeff'],float(base['diameter_cap']);radius=cap/10
    labs=np.load(prev/'retained-canonical-witness-labels.npz')['labels']
    rec=json.loads((prev/'independent-canonical-reserve-tube-and-physical-marks.json').read_text())[-1]
    T=np.linspace(0,1,25);series=Series(5);cache={};H=None;area=None
    def world(t):
        nonlocal H,area
        if float(t) not in cache:
            w=World(fam,t,interp(t,ct,cc),H,area);H=w.ref_H;area=w.ref_area;cache[float(t)]=w
        return cache[float(t)]
    a,f,fitdata=fit([world(t) for t in T],T,series,(43,51));print('exact common-covector tensor differential',fitdata,flush=True)
    def velocity(t,z):
        W=world(t).jets(z);pos=np.clip(np.searchsorted(T,t,side='right')-1,0,len(T)-2);g=(t-T[pos])/(T[pos+1]-T[pos])
        A=series.evaluate(a,z);N=series.evaluate((1-g)*f[pos]+g*f[pos+1],z)
        return array(W),array(vector_jet(W,A,N))
    train=material((43,51),series.offset);der=[];G=[];dG=[]
    for t in T:
        W,D=velocity(t,train);V=W[:,1:3];d=D[:,1:3]
        G.append(V@V.swapaxes(1,2));dG.append(V@d.swapaxes(1,2)+d@V.swapaxes(1,2))
    G=np.array(G);dG=np.array(dG);Q=np.linalg.inv(np.linalg.cholesky(G.mean(0)))
    E=pack(G-G.mean(0),Q);dp=pack(dG-dG.mean(0),Q);real=float(2*(E*dp).sum(-1).mean())
    assert abs(real-fitdata['predicted_derivative'])<2e-8*(1+abs(real))
    print('independent Cartesian tangents in the common-covector cancellation',real,flush=True)
    steps=np.array([0.,.0005,.002,.006,.014,.032,.07,.15,.30,.60])
    levels={};motions={}
    for t in (0.,1.):levels[t]=velocity(t,labs)
    for s in steps:motions[float(s)]=signed(*[y+s*v for y,v in [tuple(z[:,0] for z in levels[t]) for t in (0.,1.)]],rec)
    ht=np.unique(np.r_[T,(np.arange(43)+.31)/43]);z=material((61,71),.317);zg=material((111,121),.283)
    arr=[[] for _ in steps];geometry=[[] for _ in steps];ends=[[] for _ in steps]
    for k,t in enumerate(ht):
        X,D=velocity(t,z);Y,V=velocity(t,zg)
        for j,s in enumerate(steps):
            dt=X[:,1:3]+s*D[:,1:3];arr[j].append(dt@dt.swapaxes(1,2))
            geo=prices(Y+s*V,radius,endpoint=t in (0.,1.));geometry[j].append(geo)
            if t in (0.,1.):ends[j].append(geo[2])
    raw=np.array(arr[0]);target=raw.mean(0);Q=np.linalg.inv(np.linalg.cholesky(target));rows=[]
    for j,s in enumerate(steps):
        G=np.array(arr[j]);res=pack(G-G.mean(0),Q);q=np.array(geometry[j]);dg=ends[j]
        # The full tensor common at every material is the arithmetic mean at this trial.
        Qg=np.linalg.inv(np.linalg.cholesky(G.mean(0)));e=np.linalg.eigvalsh(Qg@G@Qg.swapaxes(-1,-2))
        row=dict(step=float(s),true_quadratic_variance=float((res**2).sum(-1).mean()),relative_spectrum=[float(e.min()),float(e.max())],
            focal=float(q[:,0].max()),ball=float(q[:,1].max()),D0=dg[0],D1=dg[1],macro_over_cap=(np.array(motions[float(s)])/cap).tolist())
        rows.append(row);print('shared-form actual whole-surface step',row,flush=True)
    np.savez_compressed(out/'one-common-covector-and-independent-time-normal-physical-controls.npz',node_times=T,alpha=a,normals=f,modes=series.wave,
                        sample_times=ht,comparison_steps=steps,physical_geometry=geometry)
    (out/'full-common-covector-physical-torus-step.json').write_text(json.dumps(dict(fit=fitdata,actual_derivative=real,rows=rows)))
if __name__=='__main__':main()
