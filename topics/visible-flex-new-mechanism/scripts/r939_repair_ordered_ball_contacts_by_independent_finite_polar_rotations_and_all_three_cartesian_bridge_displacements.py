"""Real finite rotations about both poles and a C2 Cartesian bridge; both polar metric disks survive."""
import numpy as np
from scipy.spatial.transform import Rotation
from scipy.spatial import cKDTree
from scipy.optimize import linprog
from r939_solve_one_global_integrable_height_while_moving_both_real_poles_and_preserving_their_exact_spherical_disks import Height
import r939_select_and_move_true_spatial_tangent_frames_against_a_single_fixed_metric_on_the_entire_two_cap_sphere as mod

TERMS=(((0,0,1),),((1,0,1),(0,1,1)),((2,0,1),(0,2,1)),((3,0,1),(1,1,2),(0,3,1)),
       ((4,0,1),(1,2,1),(2,1,1),(0,4,1)),((5,0,1),(2,2,2),(0,5,1)))


class Moves:
    def __init__(self,S,s,u,nrad,degree):
        model=Height(S,nrad,degree)
        self.B=model.material(s,u)[1]
        self.phi=[];self.ns=len(s);self.bound=model.bound
        for sign in [-1,1]:
            x=(sign*s/model.bound-.16)/.84
            t=np.clip(x,0,1);b=t**3*(10-15*t+6*t*t)
            d=sign/(.84*model.bound);bs=30*t*t*(1-t)**2*d
            bss=60*t*(1-t)*(1-2*t)*d*d
            self.phi.append(np.stack([b,bs,0*t,bss,0*t,0*t]))
        self.m=6+3*model.n
        self.time=Height.time

    def pieces(self,j,poles):
        self.rel=[]
        for i,p in enumerate(poles):
            z=j.copy();z[0]-=p
            self.rel.append(np.stack([sum(n*self.phi[i][k,:,None]*z[l] for k,l,n in row) for row in TERMS]))

    def apply(self,j,pp,nn,t,param):
        self.pieces(j,pp)
        x=self.time(t)@param
        f=j.copy();N=nn.copy()
        for i in [0,1]:
            R=Rotation.from_rotvec(x[3*i:3*i+3]).as_matrix()
            f+=self.rel[i]@(R-np.eye(3)).T
            N[i]=R@nn[i]
        return f+self.B@x[6:].reshape(-1,3),N

    def columns(self,ids):
        n=len(ids);cols=np.zeros((6,n,self.m,3))
        for i in [0,1]:
            cols[:,:,3*i:3*i+3]=np.cross(np.eye(3)[None,None,:,:],self.rel[i][:,ids,None,:])
        cols[:,:,6:]=(self.B[:,ids,:,None,None]*np.eye(3)[None,None,None,:,:]).reshape(6,n,-1,3)
        return cols


def augment(j,pp,nn):
    unit=np.eye(3)[np.argmin(abs(nn),axis=1)]
    E=np.cross(unit,nn);E/=np.linalg.norm(E,axis=1)[:,None]
    ext=np.zeros((6,2,3));ext[0]=pp;ext[2]=E;ext[1]=np.cross(nn,E)
    return np.concatenate([j,ext],axis=1)


def top(v,k):
    return np.argsort(v)[-min(k,len(v)):]


def frame_rows(j,g,model,pp,nn,t,r,counts):
    j=augment(j,pp,nn);model.pieces(j,pp)
    x=j[0];P=np.stack([j[1],j[2]],axis=-1)
    N=np.cross(j[2],j[1]);N/=np.linalg.norm(N,axis=1)[:,None]
    I=P.swapaxes(-1,-2)@P
    invI=np.linalg.inv(I)
    ginv=np.linalg.inv(np.linalg.cholesky(g))
    vals,vec=np.linalg.eigh(ginv@I[:-2]@ginv.swapaxes(-1,-2))
    vdir=ginv.swapaxes(-1,-2)@vec
    h=N[:-2,None,:]*np.moveaxis(j[3:,:-2],0,1)
    kk=h.sum(axis=2)
    II=np.stack([kk[:,[0,1]],kk[:,[1,2]]],axis=1)
    cinv=np.linalg.inv(np.linalg.cholesky(I[:-2]))
    cur,cv=np.linalg.eigh(cinv@II@cinv.swapaxes(-1,-2));cv=cinv.swapaxes(-1,-2)@cv
    blocks=[];bases=[];kinds=[]
    def add(k,d,base):
        blocks.append((model.time(t)[None,:,None]*d[:,None,:]).reshape(len(d),-1));bases.extend(base);kinds.extend([k]*len(base))
    for k in (0,1):
        sg=2*k-1;v=sg*(vals[:,k]-1);i=top(v,counts[0])
        q=vdir[i,:,k];Z=model.columns(i);U=np.einsum('li,lai->la',q,P[i])
        dP=q[:,0,None,None]*Z[1]+q[:,1,None,None]*Z[2]
        add(0,2*sg*np.einsum('lma,la->lm',dP,U),v[i])
        v=sg*cur[:,k];i=top(v,counts[1]);q=cv[i,:,k];Z=model.columns(i)
        dP=q[:,0,None,None]*Z[1]+q[:,1,None,None]*Z[2]
        xy=q[:,0,None]**2*j[3,i]+2*np.prod(q,axis=1)[:,None]*j[4,i]+q[:,1,None]**2*j[5,i]
        tang=np.einsum('lij,laj,la->li',invI[i],P[i],xy)
        dA=q[:,0,None,None]**2*Z[3]+2*np.prod(q,axis=1)[:,None,None]*Z[4]+q[:,1,None,None]**2*Z[5]
        dA-=tang[:,0,None,None]*Z[1]+tang[:,1,None,None]*Z[2]
        dst=np.einsum('lma,la->lm',dA,N[i])-2*cur[i,k,None]*np.einsum('lma,la->lm',dP,np.einsum('li,lai->la',q,P[i]))
        add(1,sg*dst,v[i])
    tree=cKDTree(x);active=[]
    for sg in [-1,1]:
        c=x+sg*r*N
        d,idx=tree.query(c,k=3)
        first=np.where(idx[:,0]==np.arange(len(x)),1,0);idx=idx[np.arange(len(x)),first];d=d[np.arange(len(x)),first]
        res=r-d
        ii=top(res,counts[2]*6)[::-1];sel=[]
        # Without spatial spacing many cuts can describe the same tiny patch.
        for a in ii:
            if all(np.linalg.norm(x[a]-x[b])>.08 or np.linalg.norm(x[idx[a]]-x[idx[b]])>.12 for b in sel):
                sel.append(int(a))
            if len(sel)>=counts[2]:break
        sel=np.array(sel,dtype=int);dest=idx[sel];V=(c[sel]-x[dest])/d[sel,None]
        J0=model.columns(sel);J1=model.columns(dest)
        cov=np.einsum('lij,laj,la->li',invI[sel],P[sel],V)
        dR=np.einsum('lma,la->lm',J1[0]-J0[0],V)
        dR+=sg*r*np.einsum('lma,la->lm',cov[:,0,None,None]*J0[1]+cov[:,1,None,None]*J0[2],N[sel])
        add(2,dR,res[sel])
        a=sel[0];b=dest[0]
        active.append(dict(sign=sg,source=int(a),target=int(b),time=float(t),gap=float(res[a]),chord=float(np.linalg.norm(x[a]-x[b])),
                           source_hard=bool(max(q[0,a] for q in model.phi)>1-1e-14),target_hard=bool(max(q[0,b] for q in model.phi)>1-1e-14)))
    return np.concatenate(blocks),np.array(bases),np.array(kinds),active


def direction(rows,base,kind,trust,cap,prior):
    # Minimize the maximum calibrated excess. The positive slack permits entry from a penetrating parent.
    target=np.array(cap)[kind];scale=np.array([1.,.42,3.3])[kind]
    max0=np.array([base[kind==i].max() for i in range(3)])
    rhs=(target-base)*scale
    lhs=rows*scale[:,None]
    # Secondary L1 penalty avoids remote saturated controls unrelated to observed contacts.
    from scipy import sparse
    n=lhs.shape[1];eye=sparse.eye(n,format='csr');z=sparse.csr_matrix((n,1))
    A=sparse.vstack([sparse.hstack([sparse.csr_matrix(lhs),-np.ones((len(lhs),1)),sparse.csr_matrix((len(lhs),n))]),
                     sparse.hstack([eye,z,-eye]),sparse.hstack([-eye,z,-eye])],format='csr')
    b=np.r_[rhs,np.zeros(2*n)]
    res=linprog(np.r_[np.zeros(n),1.,np.ones(n)*.0006],A_ub=A,b_ub=b,bounds=[(-v,v) for v in trust]+[(None,None)]+[(0.,None)]*n,method='highs')
    if not res.success:raise RuntimeError(res.message)
    return res.x[:n],dict(slack=float(res.x[n]),base=max0.tolist(),rows=len(rhs),maxchange=float(abs(res.x[:n]).max()))


class Block:
    def __init__(self,z,nn,S,pole_coord,nrad,degree,skip):
        self.j=z['world'][::skip].copy();self.p=z['poles'][::skip];self.n=nn[::skip].copy();self.g=z['one_reference'];self.ts=z['times'][::skip]
        self.s=z['s'];self.u=z['u'];self.aug=Moves(S,np.r_[self.s,-pole_coord,pole_coord],np.r_[self.u,0.,0.],nrad,degree)
        self.model=Moves(S,self.s,self.u,nrad,degree)

    def rows(self,r,counts):
        allrows=[frame_rows(j,self.g,self.aug,p,n,t,r,counts) for j,p,n,t in zip(self.j,self.p,self.n,self.ts)]
        return (np.concatenate([y[0] for y in allrows]),np.concatenate([y[1] for y in allrows]),
                np.concatenate([y[2] for y in allrows]),[y[3] for y in allrows])

    def changed(self,c):
        a=[self.model.apply(j,p,n,t,c) for j,p,n,t in zip(self.j,self.p,self.n,self.ts)]
        return np.stack([v[0] for v in a]),np.stack([v[1] for v in a])

    def read(self,j,nn):
        m=mod.read(j,self.g)[0];geo=mod.geometry(j,list(zip(self.p,nn)))
        return dict(g=m,geometry=geo)
