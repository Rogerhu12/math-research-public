"""Two changing tangent columns against their own whole-ring Hilbert norms, with physical geometry cuts."""
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog
from scipy.spatial import cKDTree

import r938_project_registered_bridge_tangents_and_covariant_accelerations_into_one_physical_Cartesian_field as forms


def dot(a,b):return np.sum(a*b,axis=-1)

def unit(a):return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-12)

def smallest(M):
    ev,vec=np.linalg.eigh(M)
    return ev[...,0],vec[...,0]


def inspection(W,w,r):
    X,T,U,TT,TU,UU=W
    C=np.cross(U,T);area=np.linalg.norm(C,axis=-1)
    if np.min(area)<1.e-10:raise ValueError('Near singular bridge')
    N=C/area[...,None];D=np.stack((T,U),axis=-2)
    g=D@D.swapaxes(-1,-2)
    a=g[...,0,0]@w;b=g[...,1,1]@w
    S=np.stack((1/np.sqrt(a),1/np.sqrt(b)),axis=-1)[:,None,:]
    ev,z=np.linalg.eigh(g*S[...,None]*S[...,None,:])
    directions=z*S[...,None]
    ii=np.zeros_like(g)
    for h,k,y in ((0,0,TT),(0,1,TU),(1,1,UU)):ii[...,h,k]=ii[...,k,h]=dot(N,y)
    chol=np.linalg.cholesky(g);ci=np.linalg.inv(chol)
    k,Z=np.linalg.eigh(ci@ii@ci.swapaxes(-1,-2))
    curvature_rays=ci.swapaxes(-1,-2)@Z
    sup=dot(X[...,:2],N[...,:2])-r*dot(N[...,:2],N[...,:2])
    return dict(X=X,T=T,U=U,D=D,N=N,area=area,g=g,II=ii,A=a,G=b,ev=ev,rays=directions,
                k=k,kray=curvature_rays,support=sup,rad=np.linalg.norm(X,axis=-1))


def worst(a,count):
    z=np.asarray(a).ravel()
    if z.size<=count:return np.arange(z.size)
    return np.argpartition(z,-count)[-count:]


class Space:
    def __init__(self,t,u,weights,L,donor,unit_height,lower,cap,params,linearize=True):
        self.t,self.u,self.w,self.L=t,u,weights,L
        self.base=donor;self.height=unit_height
        self.pieces=(lower,cap)
        self.basis=forms.Tensor(t,u,L,params['radial'],params['angular'],params['bumps'])
        self.count=self.basis.n;self.size=3*self.count+1
        self.nr,self.na=len(t),len(u)
        self.shape=(3,self.basis.R[0].shape[1],self.basis.U[0][0].shape[1])
        self.ids=np.indices((len(t),len(u))).reshape(2,-1)
        self.where=tuple(self.ids)
        self.mats=[self.basis.matrices(a,self.where) for a in range(3)] if linearize else []
        self.hh=unit_height.reshape(6,-1,3)

    def state(self,x):
        return self.base+self.basis.state(x[:-1].reshape(self.shape))+x[-1]*self.height

    def world(self,i,ids,vec):
        ids=np.asarray(ids)
        parts=[self.mats[a][i,ids]*vec[:,a,None] for a in range(3)]
        return np.column_stack((*parts,dot(self.hh[i,ids],vec)))

    def mean_tangent(self,T,U):
        ids=np.arange(self.nr*self.na)
        t=self.world(1,ids,T.reshape(-1,3)).reshape(self.nr,self.na,-1)
        u=self.world(2,ids,U.reshape(-1,3)).reshape(self.nr,self.na,-1)
        return np.einsum('suk,u->sk',t,self.w),np.einsum('suk,u->sk',u,self.w)


def quartic_product(A,B):
    a,b,c=A[...,0,0],2*A[...,0,1],A[...,1,1]
    d,e,f=B[...,0,0],2*B[...,0,1],B[...,1,1]
    return np.stack((a*d,a*e+b*d,a*f+b*e+c*d,b*f+c*e,c*f),axis=-1)


def diagonal(a,b):
    return np.stack((a,0*a,0*a,b),axis=-1).reshape(a.shape+(2,2))


def minimum_quartic(coeff):
    """All projective real rays of a two-variable quartic, including the vertical one."""
    a,b,c,d,e=coeff
    polynomial=np.trim_zeros(np.array([-d,4*e-2*c,3*(d-b),2*c-4*a,b]),'f')
    roots=np.roots(polynomial) if len(polynomial)>1 else []
    rays=[np.array([1.,0.]),np.array([0.,1.])]
    rays.extend(unit(np.array([1.,j.real])) for j in roots if abs(j.imag)<1e-6*(1+abs(j.real)))
    Z=np.array(rays);x,y=Z.T
    values=a*x**4+b*x**3*y+c*x*x*y*y+d*x*y**3+e*y**4
    i=int(np.argmin(values))
    return values[i],Z[i]



def physical_cloud(S,W,height):
    """Complete upper surface and its lower reflection, with derivative identities for every point."""
    xyz=[];normal=[];tangents=[];indices=[];moving=[]
    def piece(X,T,U,N,idx,dh):
        xyz.append(X);normal.append(N);tangents.append(np.stack((T,U),axis=1))
        indices.append(idx);moving.append(dh)
    X,T,U=(a.reshape(-1,3) for a in W[:3])
    piece(X,T,U,unit(np.cross(U,T)),np.arange(len(X)),np.zeros(len(X)))
    for i,p in enumerate(S.pieces):
        X,T,U=(a.reshape(-1,3).copy() for a in p[:3])
        X[:,2]+=i*height
        piece(X,T,U,unit(np.cross(U,T)),np.full(len(X),-1),np.full(len(X),i))
    Z=np.array([[0.,0.,S.base_pole+height]])
    piece(Z,np.array([[1.,0.,0.]]),np.array([[0.,1.,0.]]),np.array([[0.,0.,1.]]),np.array([-1]),np.array([1]))
    X,N,T,idx,dh=map(np.concatenate,(xyz,normal,tangents,indices,moving))
    flip=np.array([1.,1.,-1.]);sg=np.ones_like(X)
    return dict(X=np.concatenate((X,X*flip)),N=np.concatenate((N,N*flip)),D=np.concatenate((T,T*flip)),
                idx=np.tile(idx,2),h=np.tile(dh,2),sg=np.concatenate((sg,sg*flip)))


def ball_read(cloud,r,count):
    X=cloud['X'];N=cloud['N'];tree=cKDTree(X);rows=[];report=[]
    for sign in (-1.,1.):
        dst,other=tree.query(X+sign*r*N,k=1)
        chord=np.linalg.norm(X[other]-X,axis=1)
        s=int(np.argmin(dst));report.append(dict(sign=sign,margin=float(dst[s]-r),
            source=X[s].tolist(),target=X[other[s]].tolist(),chord=float(chord[s])))
        # Self and seam duplicates never give a negative distance-minus-radius, and yield zero covectors.
        ids=np.flatnonzero(chord>1e-7)
        if len(ids):
            ix=ids[worst(-dst[ids],count)]
            rows.extend(zip(ix.tolist(),other[ix].tolist()))
    return np.array(sorted(set(rows)),dtype=int).reshape(-1,2),report


def pair_columns(S,c,field,ids,v):
    ids=np.asarray(ids);vec=c['sg'][ids]*v
    ret=np.zeros((len(ids),S.size));local=c['idx'][ids]
    pick=local>=0
    if np.any(pick):ret[pick]=S.world(field,local[pick],vec[pick])
    if field==0:ret[~pick,-1]=c['h'][ids[~pick]]*vec[~pick,2]
    return ret

class ConvexModel:
    def __init__(self,space,x,opt):
        self.S,self.opt=space,opt;self.x=x;self.W=space.state(x)
        self.old=inspection(self.W,space.w,opt['r'])
        g=self.old
        self.R=np.stack((1/np.sqrt(g['A']),1/np.sqrt(g['G'])),axis=-1)
        self.B=np.array(g['g'])*self.R[:,None,:,None]*self.R[:,None,None,:]
        self.mean0=space.mean_tangent(g['T'],g['U'])
        self.ain,self.bup=opt['target_norms']
        self.metric_rows=[];self.soft=[];self.hard=[]
        self.rep=[]
        
        self.geometry_rows()
        self.cloud=physical_cloud(space,self.W,x[-1]);self.pairs,_=ball_read(self.cloud,opt['r'],opt['pair_rows'])
        self.add_pairs(self.W,x[-1])

    def geometry_rows(self):
        S,W,g,op=self.S,self.W,self.old,self.opt
        N=g['N'].reshape(-1,3);T=W[1].reshape(-1,3);U=W[2].reshape(-1,3)
        A=g['area'].ravel();ix=np.arange(len(A));r=op['r']
        def normal(ids,z):
            w=(z-dot(z,N[ids])[:,None]*N[ids])/A[ids,None]
            return S.world(2,ids,np.cross(T[ids],w))+S.world(1,ids,np.cross(w,U[ids]))
        X=W[0].reshape(-1,3)
        for sign in (-1.,1.):
            k=g['k'][...,0 if sign<0 else 1];K=k.ravel()
            ids=worst(sign*r*K,op['geometry_rows'])
            z=g['kray'][...,0 if sign<0 else 1].reshape(-1,2)[ids]
            a,b=z[:,0],z[:,1]
            slope=a[:,None]*T[ids]+b[:,None]*U[ids]
            acc=(a*a)[:,None]*W[3].reshape(-1,3)[ids]+(2*a*b)[:,None]*W[4].reshape(-1,3)[ids]+(b*b)[:,None]*W[5].reshape(-1,3)[ids]
            jac=normal(ids,acc)
            for ii,f in ((3,a*a),(4,2*a*b),(5,b*b)):jac+=S.world(ii,ids,N[ids]*f[:,None])
            jac-=2*K[ids,None]*(S.world(1,ids,slope*a[:,None])+S.world(2,ids,slope*b[:,None]))
            self.soft.append((sign*r*jac,sign*r*K[ids]-1,'curvature'))
        ids=worst(-g['support'],op['geometry_rows'])
        v=X[ids].copy();v[:,2]=0.
        w=N[ids].copy();w[:,2]=0.
        jac=S.world(0,ids,w)+normal(ids,v-2*r*w)
        self.soft.append((-jac/r,-g['support'].ravel()[ids]/r,'support'))
        ids=worst(g['rad'],op['geometry_rows'])
        scale=op['ball'];jac=S.world(0,ids,unit(X[ids]))/scale
        self.soft.append((jac,g['rad'].ravel()[ids]/scale-1,'ball'))
        # Projected oriented area must retain positive first-order reserve on near-singular sites.
        ids=worst(-A,op['geometry_rows'])
        jarea=S.world(2,ids,np.cross(T[ids],N[ids]))+S.world(1,ids,np.cross(N[ids],U[ids]))
        self.hard.append((-jarea,.4*A[ids]))

    def add_pairs(self,W,height):
        if not len(self.pairs):return
        S=self.S;r=self.opt['r'];base=self.cloud;now=physical_cloud(S,W,height)
        i,j=self.pairs.T
        D=base['X'][j]-base['X'][i];T=base['D'][i]
        xi=(np.linalg.pinv(T.swapaxes(1,2))@D[...,None])[...,0]
        d=now['X'][j]-now['X'][i];m=unit(d-np.einsum('pi,pij->pj',xi,now['D'][i]))
        z=2*r*m-2*D
        jac=pair_columns(S,base,0,j,z)-pair_columns(S,base,0,i,z)
        for k in (0,1):jac-=pair_columns(S,base,k+1,i,2*r*m*xi[:,k,None])
        anchor=D-np.einsum('pi,pij->pj',xi,T)
        norm2=dot(D,D);off=2*r*dot(m,anchor)-norm2
        scale=np.maximum(norm2,.0001)
        self.soft.append((jac/scale[:,None],off/scale,'pair'))

    def add_metric(self,evalsep,ids,z):
        S=self.S;g=self.old;sep=evalsep;tidx=ids//S.na
        z=np.asarray(z);a,b=z[:,0],z[:,1]
        T,U=g['T'].reshape(-1,3)[ids],g['U'].reshape(-1,3)[ids]
        T1,U1=sep['T'].reshape(-1,3)[ids],sep['U'].reshape(-1,3)[ids]
        B0=a[:,None]*T+b[:,None]*U
        e0=unit(B0);ese=unit(a[:,None]*T1+b[:,None]*U1)
        n0=np.sqrt(a*a*g['A'][tidx]+b*b*g['G'][tidx]);n1=np.sqrt(a*a*sep['A'][tidx]+b*b*sep['G'][tidx])
        mt,mu=self.mean0;mt1,mu1=S.mean_tangent(sep['T'],sep['U'])
        mixed_t=dot(g['T'],sep['T'])@S.w;mixed_u=dot(g['U'],sep['U'])@S.w
        higher=S.world(1,ids,ese*a[:,None])+S.world(2,ids,ese*b[:,None])
        higher-=self.bup*(a[:,None]**2*mt[tidx]+b[:,None]**2*mu[tidx])/n0[:,None]
        lower=self.ain*(a[:,None]**2*mt1[tidx]+b[:,None]**2*mu1[tidx])/n1[:,None]
        lower-=S.world(1,ids,e0*a[:,None])+S.world(2,ids,e0*b[:,None])
        high0=dot(ese,B0)-self.bup*n0
        low0=self.ain*(a*a*mixed_t[tidx]+b*b*mixed_u[tidx])/n1-np.linalg.norm(B0,axis=1)
        self.metric_rows.extend(((higher/n0[:,None],high0/n0,'metric'),(lower/n0[:,None],low0/n0,'metric')))

    def separate(self,W,first=False):
        S=self.S;g=self.old;d=inspection(W,S.w,self.opt['r']);cnt=self.opt['metric_rows']
        if first:
            for k,score in ((0,-g['ev'][...,0]),(1,g['ev'][...,1])):
                ids=worst(score,cnt)
                self.add_metric(g,ids,g['rays'][...,k].reshape(-1,2)[ids])
            return
        # Use coordinates preconditioned by the original whole-ring mean; the old V Gram is I.
        R=self.R[:,None,:];M=d['g']*R[...,None]*R[...,None,:]
        T=dot(g['T'],d['T'])@S.w;U=dot(g['U'],d['U'])@S.w
        A=diagonal(T/g['A'],U/g['G'])[:,None]
        V=diagonal(d['A']/g['A'],d['G']/g['G'])[:,None]
        H0=g['D']@d['D'].swapaxes(-1,-2);H=(H0+H0.swapaxes(-1,-2))/2*R[...,None]*R[...,None,:]
        I=np.eye(2)
        p=self.bup**2*quartic_product(A,A)-quartic_product(M,I)
        q=quartic_product(H,H)-self.ain**2*quartic_product(V,self.B)
        weights=[];rays=[]
        for f in (p,q):
            ret=[minimum_quartic(v) for v in f.reshape(-1,5)]
            weights.append(np.array([v for v,z in ret]));rays.append(np.stack([z for v,z in ret]))
        vl,zz=smallest(H);weights.append(vl.ravel());rays.append(zz.reshape(-1,2))
        vl,zz=smallest(np.broadcast_to(A,H.shape));weights.append(vl.ravel());rays.append(zz.reshape(-1,2))
        for score,z in zip(weights,rays,strict=True):
            ids=worst(-score,max(6,cnt//3))
            self.add_metric(d,ids,z[ids]*self.R[ids//S.na])
        self.rep.append(dict(min_upper_quartic=float(weights[0].min()),min_lower_quartic=float(weights[1].min()),
                             min_physical_support=float(weights[2].min()),min_ring_support=float(weights[3].min())))

    def solve(self):
        S,op=self.S,self.opt;ng=S.size
        self.separate(self.W,True);last=None;report=[]
        for sweep in range(op['exchange_sweeps']):
            C=[];b=[]
            for rows,value,name in self.soft+self.metric_rows:
                scale=op['row_weights'][name]
                C.append(np.column_stack((rows*scale,-np.ones(len(rows)))))
                b.append(-value*scale)
            for rows,upper in self.hard:
                C.append(np.column_stack((rows,np.zeros(len(rows)))));b.append(upper)
            lim=op['coefficient_trust'];H=self.x[-1]+op['base_height']
            bounds=[(-lim,lim)]*(ng-1)+[(max(-op['height_step'],.85-H),min(op['height_step'],1.22-H)),(0.,None)]
            lp=linprog(np.r_[np.zeros(ng),1.],A_ub=np.vstack(C),b_ub=np.concatenate(b),
                       bounds=bounds,method='highs',options={'time_limit':op['lp_seconds']})
            report.append(dict(status=int(lp.status),message=lp.message,objective=float(lp.fun) if lp.success else None))
            if not lp.success:break
            last=lp.x[:-1].copy()
            if sweep+1<op['exchange_sweeps']:
                try:
                    proposal=S.state(self.x+last)
                    self.separate(proposal);self.add_pairs(proposal,self.x[-1]+last[-1])
                except (ValueError,np.linalg.LinAlgError):break
        return last,dict(solves=report,whole_ring_ray_checks=self.rep)
