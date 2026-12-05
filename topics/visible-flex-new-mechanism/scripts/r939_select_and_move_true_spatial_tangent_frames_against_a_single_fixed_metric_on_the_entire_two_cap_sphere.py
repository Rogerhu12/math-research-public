"""Disjoint spatial tangent-frame changes on a genuine two-cap sphere, with a frozen common reference."""
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree, ConvexHull
from scipy.spatial.distance import pdist
from scipy.special import logsumexp

import r939_install_a_full_target_metric_with_compact_spatial_affine_maps_and_transfer_the_true_surface_two_jets as affine
import r939_register_the_true_two_spindle_world_by_one_fixed_polar_arclength_gauge_before_spatial_metric_installation as native

TAU=2*np.pi


def metrics(j):
    p=np.stack([j[:,1],j[:,2]],axis=-1)
    return p.swapaxes(-1,-2)@p


def reference(j):
    g=metrics(j)
    h=g.mean(axis=0)
    inv=np.linalg.inv(np.linalg.cholesky(h))
    e=np.log(np.linalg.eigvalsh(inv@g@inv.swapaxes(-1,-2)))
    n=np.log(2*len(g))
    hi=(logsumexp(1400*e,axis=(0,-1))-n)/1400
    lo=-(logsumexp(-1400*e,axis=(0,-1))-n)/1400
    return (.5*(np.exp(hi)+np.exp(lo)))[...,None,None]*h


def read(j,g):
    inv=np.linalg.inv(np.linalg.cholesky(g))
    eig,q=np.linalg.eigh(inv@metrics(j)@inv.swapaxes(-1,-2))
    norm=abs(eig-1)
    flat=norm.ravel()
    count=max(1,len(flat)//90)
    return dict(max=float(flat.max()),top=float(np.partition(flat,-count)[-count:].mean()),
                rms=float(np.sqrt(np.mean(flat**2))),small=float(eig.min()),large=float(eig.max())),eig,inv.swapaxes(-1,-2)@q


def pick(jets,g,radii,angles,movie,ts,count,separation,prior):
    _,values,_=read(jets,g)
    penalty=np.max(abs(values-1),axis=(0,2))
    ranked=np.argsort(penalty)[::-1];selected=[];pos=jets[:,0]
    poles=np.array([movie.poles(t)[0] for t in ts])
    for v in ranked:
        sites=pos[:,v]
        cap=np.linalg.norm(sites[:,None]-poles,axis=-1).min(axis=1)-.7*movie.S
        if cap.min()<.18:continue
        if any(np.min(np.linalg.norm(sites-pos[:,k],axis=-1))<separation for k in selected):continue
        actual=np.array([radii[v],angles[v]])
        if any(abs(actual[0]-s)<.075 and abs(np.angle(np.exp(1j*(actual[1]-u))))<.15
               for s,u in prior):continue
        selected.append(v)
        if len(selected)==count:break
    return np.asarray(selected,dtype=int)


class Family:
    def __init__(self,movie,times,diff_bound,hess_bound):
        self.movie=movie;self.times=times;self.layers=[]
        self.diff_bound=diff_bound;self.hess_bound=hess_bound

    def site_frame(self,layer,t):
        """Derive the spatial centers and the correcting tensor at the true time t."""
        if t in layer['frames']:return layer['frames'][t]
        s,u=layer['sites'].T
        j=self.movie.jets(t,s,u[:,None])[:,:,0]
        for prior in self.layers[:layer['depth']]:
            j=self.apply(prior,t,j)
        C=j[0].copy()
        w=affine.support_radius(C,self.movie.poles(t)[0],.70*self.movie.S,layer['reach'])
        p=np.stack([j[1],j[2]],axis=-1)
        A,err,lim=affine.limited_matrices(p,layer['G'],w,self.diff_bound,self.hess_bound)
        # Decompose the desired physical affine map into its two tangent stretches and shear.
        e=p[...,0]/np.linalg.norm(p[...,0],axis=1)[:,None]
        f=p[...,1]-np.sum(p[...,1]*e,axis=1)[:,None]*e
        f=f/np.linalg.norm(f,axis=1)[:,None]
        a=np.einsum('ic,icd,id->i',e,A,e)
        b=np.einsum('ic,icd,id->i',f,A,f)
        c=np.einsum('ic,icd,id->i',e,A,f)
        def outer(x,y):return x[:,:,None]*y[:,None,:]
        modes=np.stack([a[:,None,None]*outer(e,e), b[:,None,None]*outer(f,f),
                        c[:,None,None]*(outer(e,f)+outer(f,e))],axis=1)
        frame=C,w,modes,err,lim
        layer['frames'][t]=frame
        return frame

    def apply(self,layer,t,j,coef=None):
        C,w,As,_,_=self.site_frame(layer,t)
        weights=layer['coef'] if coef is None else coef
        out=j.copy()
        for center,radius,blocks,alpha in zip(C,w,As,weights):
            A=np.einsum('k,kcd->cd',alpha,blocks)
            out+=affine.installation(j,center,radius,A)
        return out

    def at(self,layer,t,j,idx):
        C,w,As,_,_=self.site_frame(layer,t)
        local=j[:,idx]
        cols=[]
        for center,radius,blocks in zip(C,w,As):
            for A in blocks:
                d=affine.installation(local,center,radius,A)
                cols.append(np.stack([d[1],d[2]],axis=-1))
        return np.stack(cols,axis=-1)

    def make(self,j,g,s,a,ids,radius):
        layer=dict(sites=np.stack([s[ids],a[ids]],axis=-1),G=g[ids],reach=radius,
                   depth=len(self.layers),coef=np.zeros((len(ids),3)),frames={})
        return layer


def fit_layer(F,layer,fields,targets,ts):
    n=layer['coef'].size
    rows=[];rhs=[];weights=[]
    for j,g in zip(fields,targets):
        _,e,V=read(j,g)
        errors=abs(e-1)
        for ti,t in enumerate(ts):
            score=errors[ti].max(axis=-1)
            near=np.zeros(len(score),bool)
            frame=F.site_frame(layer,t)
            for c,w in zip(frame[0],frame[1]):
                near |= np.linalg.norm(j[ti,0]-c,axis=1)<w
            affected=np.flatnonzero(near)
            high=np.argsort(score)[-50:]
            local=affected[np.argsort(score[affected])[-130:]]
            # Keep a distributed sample of each spatial patch as well as the current global peaks.
            ids=np.unique(np.r_[high,local,affected[::max(1,len(affected)//120)]])
            v=V[ti,ids]
            p=np.stack([j[ti,1,ids],j[ti,2,ids]],axis=-1)
            K=F.at(layer,t,j[ti],ids)
            wr=p@v
            kv=np.einsum('ndic,nib->ndbc',K,v,optimize=True)
            de=2*np.einsum('ndb,ndbc->nbc',wr,kv,optimize=True)
            vals=e[ti,ids]-1
            rows.append(de.reshape(-1,n));rhs.append(vals.ravel())
            weights.append(np.repeat(near[ids]*(.03+score[ids])**5,2))
    D=np.concatenate(rows);dif=np.concatenate(rhs);a=np.concatenate(weights)
    # Full maximum plus a secondary smooth residual prevents untouched equal peaks from forcing a null step.
    base=max(abs(dif))
    obj_y=(a*dif)@D/(max(1e-20,a.sum())*max(base,.02))
    objective=np.r_[1.6*obj_y,1.]
    mat=np.vstack([np.c_[D,-np.ones(len(D))],np.c_[-D,-np.ones(len(D))]])
    solution=linprog(objective,A_ub=mat,b_ub=np.r_[-dif,dif],
                     bounds=[(-.92,1.)]*n+[(0,1.012*base)],method='highs')
    if not solution.success:raise RuntimeError(solution.message)
    return solution.x[:-1].reshape(-1,3),dict(rows=len(dif),linear_peak=float(solution.x[-1]),
            average_derivative=float(obj_y@solution.x[:-1]),parent_peak=float(base))


def geometry(j,poles):
    vmax=0.;balls=[-np.inf,-np.inf];Ds=[];points=[];norms=[]
    for ti,f in enumerate(j):
        n=np.cross(f[2],f[1]);n/=np.linalg.norm(n,axis=1)[:,None]
        g=metrics(f[None])[0];inv=np.linalg.inv(np.linalg.cholesky(g))
        z=np.einsum('nd,knd->nk',n,f[3:])
        II=np.stack([np.stack([z[:,0],z[:,1]],axis=-1),np.stack([z[:,1],z[:,2]],axis=-1)],axis=-1)
        vmax=max(vmax,float(np.max(abs(np.linalg.eigvalsh(inv@II@inv.swapaxes(-1,-2))))))
        x=np.vstack([f[0],poles[ti][0]]);N=np.vstack([n,poles[ti][1]])
        if ti==0 or ti==len(j)-1:
            hull=ConvexHull(x);Ds.append(float(pdist(x[hull.vertices]).max()))
        points.append(x);norms.append(N)
    r=max(.72,Ds[0]/10)
    for x,n in zip(points,norms):
        tree=cKDTree(x)
        for k,sg in enumerate([-1.,1.]):
            d,ix=tree.query(x+sg*r*n,k=2)
            d=np.where(ix[:,0]==np.arange(len(x)),d[:,1],d[:,0])
            balls[k]=max(balls[k],float(r-d.min()))
    indices=np.unique(np.r_[np.arange(0,len(points[0])-2,max(1,len(points[0])//600)),
                            len(points[0])-2,len(points[0])-1])
    A=points[0][indices];B=points[-1][indices]
    delta=abs(pdist(A)-pdist(B)).max()/2
    return dict(k=vmax,ball=balls,r=r,diameters=Ds,marked_chord=float(delta),
                pole_chord=float(abs(np.linalg.norm(A[-1]-A[-2])-np.linalg.norm(B[-1]-B[-2]))/2))
