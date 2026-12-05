"""Roll the pole chord without changing its length; fit all Cartesian jets and both material labels."""
import numpy as np
from scipy.spatial.transform import Rotation
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import cdist
from scipy.optimize import linprog
from scipy import sparse
import r939_repair_ordered_ball_contacts_by_independent_finite_polar_rotations_and_all_three_cartesian_bridge_displacements as old
import r939_define_one_periodic_positive_material_tensor_and_compose_two_capped_positive_labels_on_the_moving_sphere as charts
mod=old.mod


class ChordMoves(old.Moves):
    def __init__(self,S,s,u,nrad,degree):
        super().__init__(S,s,u,nrad,degree)
        self.small=self.m;self.m+=3
        x=(s/(.54*self.bound)+1)/2;w,d=charts.gate(x);a=np.clip(x,0,1)
        rate=1/(1.08*self.bound)
        self.Z=np.stack([2*w-1,2*d*rate,0*s,120*a*(1-a)*(1-2*a)*rate**2,0*s,0*s])
        self.params=s

    def pieces(self,j,poles):
        super().pieces(j,poles);self.ax=(poles[1]-poles[0])/2

    def columns(self,ids):
        orig=self.m;self.m=self.small
        try:out=super().columns(ids)
        finally:self.m=orig
        k=self.Z[:,ids,None,None]*np.cross(np.eye(3),self.ax)[None,None,:,:]
        return np.concatenate([out,k],axis=2)

    def move(self,j,poles,nn,t,c):
        vel=self.time(t)@c[:,-3:];ax=(poles[1]-poles[0])/2
        shift=Rotation.from_rotvec(vel).apply(ax)-ax
        J,N=super().apply(j,poles,nn,t,c[:,:-3])
        return J+self.Z[:,:,None]*shift, poles+np.array([-1.,1.])[:,None]*shift,N


def select(v,n):return old.top(v,n)


def remote(j,pp,nn,model,t,r,lim):
    j=old.augment(j,pp,nn);model.pieces(j,pp)
    x=j[0];P=j[1:3].transpose(1,2,0);N=np.cross(P[:,:,1],P[:,:,0]);N/=np.linalg.norm(N,axis=1)[:,None]
    k=np.linalg.inv(P.swapaxes(-1,-2)@P)
    left=np.flatnonzero(model.params<-.55);right=np.flatnonzero(model.params>.55)
    groups=[(left,right),(right,left)]
    rows=[];vals=[]
    for src,dest in groups:
        tree=cKDTree(x[dest])
        for sg in [-1.,1.]:
            _,ids=tree.query(x[src]+sg*r*N[src],k=3);jj=dest[ids]
            d=x[jj]-x[src,None];l2=(d*d).sum(axis=-1)
            mm=2*sg*(d*N[src,None]).sum(axis=-1)/np.maximum(l2,1e-10)
            mm[l2<.28**2]=-1e3
            choice=np.argmax(mm,axis=1)
            q=mm[np.arange(len(src)),choice];b=jj[np.arange(len(src)),choice]
            ix=select(q,lim);i=src[ix];a=b[ix];D=x[a]-x[i];ds=(D*D).sum(axis=1)
            Z=model.columns(i);W=model.columns(a)
            T=np.einsum('nij,naj,na->ni',k[i],P[i],D)
            dN=-np.einsum('nma,na->nm',T[:,0,None,None]*Z[1]+T[:,1,None,None]*Z[2],N[i])
            coeff=(2*sg*dN+2*np.einsum('nma,na->nm',W[0]-Z[0],sg*N[i]-q[ix,None]*D))/ds[:,None]
            rows.append((model.time(t)[None,:,None]*coeff[:,None,:]).reshape(len(i),-1));vals.append(q[ix])
    return np.vstack(rows),np.concatenate(vals)


def diameter_rows(j,pp,nn,model,t,num):
    j=old.augment(j,pp,nn);model.pieces(j,pp);x=j[0]
    verts=ConvexHull(x).vertices;D=cdist(x[verts],x[verts]);np.fill_diagonal(D,0.)
    i0,k0=np.unravel_index(select(D.ravel(),num*6),D.shape)
    seen=set();pairs=[]
    for a,b in zip(i0[::-1],k0[::-1]):
        v=tuple(sorted((int(verts[a]),int(verts[b]))))
        if v not in seen:
            pairs.append(v);seen.add(v)
        if len(pairs)>=num:break
    i,b=np.array(pairs).T;D=x[b]-x[i];q=np.linalg.norm(D,axis=1)
    A=np.einsum('nma,na->nm',model.columns(b)[0]-model.columns(i)[0],D/q[:,None])
    return (model.time(t)[None,:,None]*A[:,None,:]).reshape(len(i),-1),q


def sphere_fixed_radius(J,pp,nn,r):
    signed=[-1e10,-1e10]
    for j,p,n in zip(J,pp,nn):
        N=np.cross(j[2],j[1]);N/=np.linalg.norm(N,axis=1)[:,None]
        X=np.vstack([j[0],p]);N=np.vstack([N,n]);tree=cKDTree(X)
        for k,sg in enumerate([-1,1]):
            d,ix=tree.query(X+sg*r*N,k=2)
            first=np.where(ix[:,0]==np.arange(len(X)),1,0)
            signed[k]=max(signed[k],r-float(d[np.arange(len(X)),first].min()))
    return signed


class Block:
    def __init__(self,z,ref,lbl,S,pc,cfg,skip):
        self.z=z;self.ref=ref;self.lbl=lbl;self.layers=[]
        self.s=z['s'];self.u=z['u'];self.ts=z['times'][::skip]
        self.j=z['world'][::skip].copy();self.p=z['poles'][::skip].copy();self.n=z['pole_normals'][::skip].copy()
        args=(cfg['radial_pieces'],cfg['angular_degree'])
        self.aug=ChordMoves(S,np.r_[self.s,-pc,pc],np.r_[self.u,0.,0.],*args)
        self.body=ChordMoves(S,self.s,self.u,*args);self.r=cfg['target_reach'];self.counts=cfg['cuts']

    def rows(self):
        allrows=[];bases=[];kinds=[]
        for t,j,p,n in zip(self.ts,self.j,self.p,self.n):
            s,u,M,G,Gs,Gu,g=self.lbl.all(self.ref,t,self.s,self.u,self.layers)
            A,b,k,_=old.frame_rows(j,g,self.aug,p,n,t,self.r,self.counts)
            # Exactly the same two eigenline orderings as in frame_rows.
            _,l,v=mod.read(j[None],g);l=l[0];v=v[0]
            cut=[]
            for a in (0,1):
                sign=2*a-1;i=select(sign*(l[:,a]-1),self.counts[0])
                cut.append(self.lbl.variation(t,i,v[i,:,a],l[i,a],sign,s,u,M,G,Gs,Gu))
            AA,bb=remote(j,p,n,self.aug,t,self.r,self.counts[2]//2)
            mats=[A,AA];vs=[b,bb];ks=[k,np.full(len(bb),3)]
            if t==0:
                D,d=diameter_rows(j,p,n,self.aug,t,32);mats.append(D);vs.append(d);ks.append(np.full(len(d),4))
            R=np.vstack(mats);K=np.concatenate(ks);L=np.zeros((len(R),6*self.lbl.n))
            L[K==0]=np.vstack(cut)
            allrows.append(np.column_stack([R,L]));bases.append(np.concatenate(vs));kinds.append(K)
        return np.vstack(allrows),np.concatenate(bases),np.concatenate(kinds)

    def trial(self,c,d):
        f=[self.body.move(j,p,n,t,c) for j,p,n,t in zip(self.j,self.p,self.n,self.ts)]
        return tuple(np.stack([a[k] for a in f]) for k in range(3)),self.layers+[d]

    def evaluate(self,field,layers):
        J,pp,nn=field;val=[];jac=1.;sp=[]
        for t,j in zip(self.ts,J):
            y,u,M,G,Gs,Gu,g=self.lbl.all(self.ref,t,self.s,self.u,layers)
            jac=min(jac,float(np.linalg.det(M).min()))
            r=mod.read(j[None],g)[0];val.append(r)
        vals={key:(min(r[key] for r in val) if key=='small' else max(r[key] for r in val)) for key in val[0]}
        geo=mod.geometry(J,list(zip(pp,nn)));fball=sphere_fixed_radius(J,pp,nn,self.r)
        return dict(g=vals,geometry=geo,fixed_radius_ball=fball,det_min=jac)

    def accept(self,field,layers):
        self.j,self.p,self.n=field;self.layers=layers


def optimize(rows,base,kind,trust,caps):
    scale=np.array([1.,.32,2.5,.42,.51])[kind];n=len(trust)
    A=sparse.csr_matrix(rows*scale[:,None]);E=sparse.eye(n,format='csr');z=sparse.csr_matrix((n,1))
    M=sparse.vstack([sparse.hstack([A,-np.ones((len(base),1)),sparse.csr_matrix((len(base),n))]),
                     sparse.hstack([E,z,-E]),sparse.hstack([-E,z,-E])],format='csr')
    rhs=np.r_[(np.array(caps)[kind]-base)*scale,np.zeros(2*n)]
    out=linprog(np.r_[np.zeros(n),1.,np.ones(n)*.00048],A_ub=M,b_ub=rhs,
                 bounds=[(-v,v) for v in trust]+[(None,None)]+[(0.,None)]*n,method='highs')
    if not out.success:raise RuntimeError(out.message)
    return out.x[:n],dict(linear_rows=len(base),slack=float(out.x[n]),worst=[float(base[kind==k].max()) for k in range(5)])
