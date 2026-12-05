"""Recover the four accepted ambient maps, dense two-jets, sparse response columns and marked endpoint bounds."""
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist

import r939_select_and_move_true_spatial_tangent_frames_against_a_single_fixed_metric_on_the_entire_two_cap_sphere as mod

TAU=2*np.pi


def family():
    cfg=json.loads((Path(__file__).parents[1]/'computations'/'registered-disjoint-spatial-tangent-frame-installations-on-the-complete-two-spindle-sphere-20261205.json').read_text())
    M=mod.native.NativeMovie('previous',cfg)
    F=mod.Family(M,np.linspace(0.,1.,9),cfg['differential_limit'],cfg['hessian_limit'])
    root=Path('corrected');row=np.load(root/'recover.npz')
    record=json.loads((root/'summary.json').read_text())
    for i,L in enumerate(record['layers']):
        F.layers.append(dict(sites=row[f'layer{i}_sites'],G=row[f'layer{i}_G'],coef=row[f'layer{i}_coef'],
                             reach=L['width'],depth=i,frames={}))
    return F


def recovered(F,iz,directory,columns):
    name=f'held-{iz}.npz'
    z=np.load(Path('corrected')/name);s=z['s'];u=z['u'];ts=z['times'];target=z['one_reference']
    su=np.unique(s);au=np.unique(u)
    if not np.array_equal(np.tile(au,len(su)),u):raise ValueError('Archived material grid ordering')
    saved=np.array(z['positions']);metric=np.array(z['tensors']);jets=[];poles=[];error=[0.,0.]
    for it,t in enumerate(ts):
        src={}
        j=F.movie.jets(t,su,au).reshape(6,-1,3)
        poles.append(F.movie.poles(t))
        for i,L in enumerate(F.layers):
            C,w,As,ex,lim=F.site_frame(L,t);key=f'l{i}_'
            src[key+'centers']=C;src[key+'radii']=w;src[key+'matrices']=As;src[key+'coefficients']=L['coef']
            if columns:
                for b,(center,rad,A) in enumerate(zip(C,w,As)):
                    ix=np.flatnonzero(np.linalg.norm(j[0]-center,axis=-1)<rad)
                    src[key+f's{b}_indices']=ix.astype(np.int32)
                    src[key+f's{b}_columns']=np.stack([mod.affine.installation(j[:,ix],center,rad,v) for v in A],axis=-1)
            j=F.apply(L,t,j)
        jets.append(j)
        error[0]=max(error[0],float(abs(j[0]-saved[it]).max()))
        error[1]=max(error[1],float(abs(mod.metrics(j[None])[0]-metric[it]).max()))
        np.savez_compressed(directory/f'restored-response-{iz}-{it}.npz',**src)
    if max(error)>2e-7:raise ValueError(('Different archived world',error))
    j=np.stack(jets)
    np.savez_compressed(directory/f'restored-six-{iz}.npz',world=j,one_reference=target,s=s,u=u,times=ts,
                        pole_positions=np.array([a[0] for a in poles]),pole_normals=np.array([a[1] for a in poles]))
    return j,target,s,u,ts,poles,error


def registration(X,Y):
    """Exchange labeled sites and maximize the weighted orthogonal Procrustes lower bound in each parity."""
    result=[]
    for parity in [-1.,1.]:
        ids=list(np.unique(np.r_[0,len(X)-1,np.arange(0,len(X),max(1,len(X)//30))]))
        p=np.ones(len(ids))/len(ids);lower=0.;upper=np.inf
        for _ in range(28):
            A=X[ids];B=Y[ids]
            def ev(q,with_pose=False):
                mx=q@A;my=q@B;U,ss,Vh=np.linalg.svd((q[:,None]*(B-my)).T@(A-mx))
                U[:,-1]*=parity*np.linalg.det(U@Vh)
                Q=U@Vh;b=my-Q@mx
                e=np.sum(((A-mx)@Q.T-(B-my))**2,axis=-1)
                return (Q,b) if with_pose else (-q@e,-e)
            fit=minimize(ev,p,method='SLSQP',jac=True,bounds=[(0.,1.)]*len(ids),
                         constraints=[dict(type='eq',fun=lambda q:q.sum()-1,jac=lambda q:np.ones_like(q))],
                         options=dict(maxiter=80,ftol=5e-12,disp=False))
            p=np.maximum(0.,fit.x);p/=p.sum();Q,b=ev(p,True);dist=np.linalg.norm(X@Q.T+b-Y,axis=1)
            lo=float(np.sqrt(np.sum(p*dist[ids]**2)))
            if lo>=lower:
                chosen=ids.copy();weights=p.copy();lower=lo
            if dist.max()<upper:
                upper=float(dist.max());bestQ=Q.copy();bestb=b.copy()
            new=[int(i) for i in np.argsort(dist)[-12:][::-1] if i not in ids][:4]
            if not new or upper-lower<5e-6:break
            keep=p>1e-7;ids=list(np.asarray(ids)[keep])+new;p=np.r_[p[keep],np.zeros(len(new))];p/=p.sum()
        result.append(dict(parity=int(parity),weighted_lower=lower,grid_upper=upper,sites=[int(i) for i in chosen],
                           weights=weights.tolist(),Q=bestQ.tolist(),b=bestb.tolist()))
    return dict(lower=min(q['weighted_lower'] for q in result),upper=min(q['grid_upper'] for q in result),parities=result)


def anchor_diameter(X,s,u,pole,delta=.001):
    """Conditional initial diameter transfer, using a retained spherical-metric cap for the degree anchor."""
    rr=np.unique(s);aa=np.unique(u);na=len(aa);ns=len(rr);idx=np.arange(len(s)).reshape(ns,na)
    S=mod.native.b.A/mod.native.b.el.CAP_RAD
    theta=(rr+mod.native.b.POLE)/S
    i=int(np.argmin(abs(theta-.34)));nxt=np.roll(idx,-1,axis=1)
    r=idx[i:-1];a=nxt[i:-1];t=idx[i+1:];b=nxt[i+1:]
    triangles=np.concatenate([np.stack([r,a,t],axis=-1).reshape(-1,3),np.stack([a,t,b],axis=-1).reshape(-1,3),
                              np.stack([idx[-1],nxt[-1],np.full(na,len(X))],axis=-1)])
    verts=np.vstack([X,pole[1],pole[0]]);faces=verts[triangles]
    diffs=np.stack([np.linalg.norm(faces[:,(l+1)%3]-faces[:,l],axis=-1) for l in range(3)])
    de=diffs.max(axis=0);arc=S*np.sin(theta[i])*TAU/na;d=max(float(de.max()),arc)+2*delta
    dv=float(pdist(verts[ConvexHull(verts).vertices]).max());R=(dv-2*delta)/10
    sep=float(np.min(np.linalg.norm(faces-pole[0],axis=2).max(axis=1)-de))-2*delta
    rim_sep=float(np.linalg.norm(X.reshape(ns,na,3)[i]-pole[0],axis=1).min()-arc-2*delta)
    sep=min(sep,rim_sep)
    if d>=R or sep<=d:return dict(conditional=False,d=d,r=R,sep=sep)
    e=R-np.sqrt(R*R-d*d/3)
    cap_cover=.5*np.diff(np.r_[-mod.native.b.POLE,rr[:i+1]]).max()+np.pi*S*np.sin(theta[i])/na
    # Between each boundary arc and its chord are segments with endpoints on the same known cap;
    # equivalently use the cone from an arc endpoint onto that full arc, in the preceding criterion.
    return dict(conditional=True,upper=float(dv+2*max(e,e+arc/2,cap_cover)+2*delta),
                d=d,r=R,sep=sep,face_height=float(e),cap_cover=float(cap_cover),vertex_diameter=dv,vertex_window=delta)
