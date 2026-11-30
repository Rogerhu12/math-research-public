"""Blend the actual H23 and H24 shells in one angular registration and a common terminal cap yaw."""
import numpy as np
from scipy.spatial import cKDTree
from r885_complete_named_scientific_operands import aid
from r935_independent_cap_axes_and_full_cartesian_wings import ramp,turn,rotation,angular_mode
from r935_independent_spatial_wings_and_complete_ordered_contacts import Cloud
from r935_actual_long_shoulder_cartesian_curvature_contacts_and_image import Mesh as Geometry


def multiply(f,Z):
    a,b,c,d,e,g=np.moveaxis(f,-1,0);Y=a[...,None,None]*Z
    Y[...,1,:]+=b[...,None]*Z[...,0,:];Y[...,2,:]+=c[...,None]*Z[...,0,:]
    Y[...,3,:]+=2*b[...,None]*Z[...,1,:]+d[...,None]*Z[...,0,:]
    Y[...,4,:]+=b[...,None]*Z[...,2,:]+c[...,None]*Z[...,1,:]+e[...,None]*Z[...,0,:]
    Y[...,5,:]+=2*c[...,None]*Z[...,2,:]+g[...,None]*Z[...,0,:]
    return Y


class Fields:
    def __init__(self,c):
        self.c=c;self.n=1+len(c['mode'])*len(c['cells']);self.side_count=self.n+3*len(c['cells'])*len(c['xyz_mode'])
        self.count=2*self.side_count
    def end(self,q):return np.eye(3),np.zeros(3)
    def jets(self,y,p,which):
        cols=[]
        if which=='mode':
            h=np.zeros((len(y),6));h[:,0]=1.;cols.append(h)
        for a,b in self.c['cells']:
            t=np.clip((y-a)/(b-a),0.,1.);z=t*(1-t);d=1-2*t
            v=64*z**3;w=192*z*z*d/(b-a);x=384*(z*d*d-z*z)/(b-a)**2
            for j in self.c[which]:
                h,k,l=angular_mode(p,j)
                cols.append(np.stack((v*h,w*h,v*k,x*h,w*k,v*l),axis=1))
        return np.stack(cols,axis=1)


class Body:
    def __init__(self,A,B,design,q):
        self.A=A;self.B=B;self.parent=A;self.base=A.base;self.book=A.book;self.basis=design;self.q=np.asarray(q,float)
        if B.base is not self.base or B.book is not self.book or self.q.shape!=(2,design.side_count):
            raise ValueError('the parents need a common metric, material frame and complete controls')
    def tag(self):return ['spatial linear combination of two complete, registered equatorial Gauss shots',self.A.tag(),self.B.tag(),self.basis.c,aid(self.q)]
    def trial(self,dx):return Body(self.A,self.B,self.basis,self.q+np.asarray(dx).reshape(self.q.shape))


class Mesh(Geometry):
    def __init__(self,S,g,beta):
        self.surface=S;self.basis=S.basis;self.grid=g;self.beta=float(beta)
        def cloud(W):return S.book.unit('actual registered incoming whole spatial shell used by both-parent field',
                                      [W.tag(),g.id,self.beta],lambda:Cloud(W,g,self.beta))
        A=cloud(S.A);B=cloud(S.B)
        for name in ('bottom','core','waist','reflect','iy','ip','upper','lower','nr','np','ncore','nlow','faces'):
            setattr(self,name,getattr(A,name))
        if not np.array_equal(A.faces,B.faces):raise ValueError('incoming labelled triangulations disagree')
        self.y=np.ones(len(A.Y));self.y[A.waist]=0.;self.y[A.core]=g.y[A.iy[A.core]]
        self.p=g.p[A.ip]+self.beta
        ez=np.array([0.,0.,1.]);xa=rotation(A.Y,ez,np.asarray(beta));xb=rotation(B.Y,ez,np.asarray(beta))
        dy=[sa.angle_end-sb.angle_end for sa,sb in zip(S.A.sides,S.B.sides,strict=True)]
        self.yaw_difference=dy;phi=np.where(A.bottom,dy[1],dy[0])
        self.delta=turn(xb,ez,ramp(self.y,.025,.975)*phi[:,None])-xa
        self.Y=xa.copy()
        for side in range(2):
            idx=np.flatnonzero(self.bottom==bool(side));q=S.q[side]
            u=S.basis.jets(self.y[idx],self.p[idx],'mode')
            f=np.einsum('nkj,k->nj',u,q[:S.basis.n])
            xyz=S.basis.jets(self.y[idx],self.p[idx],'xyz_mode')
            self.Y[idx]+=multiply(f,self.delta[idx])+np.einsum('nkj,ka->nja',xyz,q[S.basis.n:].reshape(-1,3))
        p=(2*self.nr-1)*self.np;nc=len(A.full['caps'][0]['six'])
        up=self.Y[:self.nr*self.np].reshape(self.nr,self.np,6,3)
        self.full=dict(A.full,V=self.Y,core=dict(A.full['core'],six=up[self.nlow:self.nlow+self.ncore]),
            known=dict(A.full['known'],low=up[:self.nlow],high=up[self.nlow+self.ncore:]),
            lower_raw_six=self.Y[self.nr*self.np:p],
            caps=[dict(A.full['caps'][0],six=self.Y[p:p+nc]),dict(A.full['caps'][1],six=self.Y[p+nc:])])
        self.seam=np.sqrt(3.)*max(abs(1.-S.q[0,0])+abs(S.q[0,0]),abs(1.-S.q[1,0])+abs(S.q[1,0]))*max(A.seam,B.seam)
        self.duplicates=len(self.Y)-len(np.unique(self.Y[:,0],axis=0))
        T=self.Y[:,1:3];n=np.cross(T[:,0],T[:,1]);self.area=np.linalg.norm(n,axis=1)
        if np.any(self.area<=0) or not np.isfinite(self.Y).all():raise ArithmeticError('singular registered blend')
        self.normal=n/self.area[:,None];self.g=T@T.swapaxes(1,2);self.tree=cKDTree(self.Y[:,0])
    def labels(self,i):return dict(super().labels(i),physical_hemisphere=(-1 if self.bottom[i] else 1))
    def columns(self,ids):
        ids=np.asarray(ids,int);S=self.surface;n=self.basis.side_count;J=np.zeros((len(ids),2*n,6,3))
        for side in range(2):
            take=np.flatnonzero(self.bottom[ids]==bool(side));i=ids[take]
            if not len(i):continue
            a=self.basis.jets(self.y[i],self.p[i],'mode');b=self.basis.jets(self.y[i],self.p[i],'xyz_mode')
            f=multiply(a,self.delta[i,None])
            v=b[:,:,None,:,None]*np.eye(3)[None,None,:,None,:]
            J[take,side*n:(side+1)*n]=np.concatenate((f,v.reshape(len(i),-1,6,3)),axis=1)
        return J


def tracked(C,i,beta,part,jac):
    Y=C.Y[i];J=C.columns([i])[0] if jac else None
    if part:
        ez=np.array([0.,0.,1.])
        Y=rotation(Y,ez,np.asarray(beta))
        if jac:J=rotation(J,ez,np.asarray(beta))
    return Y,J


def actual_witness(C,D,dD,record,jac):
    i,j,t=record['witness_at'];sg=record['sign'];tau=.1*D
    Y,J=tracked(C,i,t,record['source_group'],jac);Z,V=tracked(C,j,t,record['target_group'],jac)
    diff=Z[0]-Y[0];W=np.cross(Y[1],Y[2]);a=np.linalg.norm(W);n=W/a
    nd=n@diff;dd=diff@diff;value=2*sg*nd/tau-dd/tau**2
    if not jac:return float(value),None
    dw=np.cross(J[:,1],Y[2])+np.cross(Y[1],J[:,2]);dn=(dw-(dw@n)[:,None]*n)/a
    delta=V[:,0]-J[:,0]
    slope=2*sg*(dn@diff+delta@n)/tau-2*delta@diff/tau**2+.1*dD*(2*dd/tau**3-2*sg*nd/tau**2)
    return float(value),slope


def constant_steps(S,grids,phases):
    # A fixed positive quadrature on the same registered labels generates a real finite step.
    coeff=np.zeros((2,5));witness=[];q_scale=np.zeros(S.basis.count)
    for grid in grids:
        M=S.base.reference(grid.y)['M'];Linv=np.linalg.inv(np.linalg.cholesky(M))[:,None]
        for beta in phases:
            C=Mesh(S,grid,float(beta))
            for side,ids in enumerate((C.upper,C.lower)):
                def norm(T):return Linv@T.reshape(len(grid.y),len(grid.p),2,3)
                T=norm(C.Y[ids,1:3]);H=norm(C.delta[ids,1:3])
                ht=H.swapaxes(-1,-2);tt=T.swapaxes(-1,-2)
                R=T@tt-np.eye(2);B=T@ht+H@tt;Q=H@ht
                def ip(X,Y):return np.sum(X*Y)/(len(grid.y)*len(grid.p))
                coeff[side]+=[ip(R,R),2*ip(R,B),ip(B,B)+2*ip(R,Q),2*ip(B,Q),ip(Q,Q)]
                # Both fields at the exact same y,p; compare the actual radial error and the gradient sign.
                partner=(T+H)@(T+H).swapaxes(-1,-2)-np.eye(2)
                i,j=np.unravel_index(np.argmax(np.abs(R[:,:,0,0])),R.shape[:2])
                witness.append(dict(grid=grid.id,phase=float(beta),hemisphere=1-2*side,
                    label=[float(grid.y[i]),float(grid.p[j])],
                    current_rr=float(R[i,j,0,0]),after_unit_increase_rr=float(partner[i,j,0,0]),
                    opposite_radial_sign_fraction=float(np.mean(R[:,:,0,0]*partner[:,:,0,0]<0))))
    for side,c in enumerate(coeff):
        bounds=[-S.q[side,0],1.-S.q[side,0]]
        grow=c[1:]*np.arange(1,5)
        roots=np.polynomial.polynomial.polyroots(grow) if np.any(grow[1:]!=0) else []
        cand=[0.,*bounds,*[float(z.real) for z in roots if abs(z.imag)<1e-9 and bounds[0]<=z.real<=bounds[1]]]
        q_scale[side*S.basis.side_count]=min(cand,key=lambda z:np.polynomial.polynomial.polyval(z,c))
    return q_scale,dict(quartics=coeff.tolist(),constant_changes=q_scale.reshape(2,-1)[:,0].tolist(),same_label_comparisons=witness)


def all_rows(S,grids,phases,penalty):
    from scipy.linalg import solve
    n=S.basis.count;normal=penalty*np.eye(n);rhs=np.zeros(n)
    for grid in grids:
        inv=np.linalg.inv(np.linalg.cholesky(S.base.reference(grid.y)['M']))
        Linv=np.repeat(inv,len(grid.p),axis=0)
        for beta in phases:
            C=Mesh(S,grid,float(beta))
            for ids in (C.upper,C.lower):
                for start in range(0,len(ids),48):
                    take=ids[start:start+48];K=Linv[start:start+len(take)]
                    T=K@C.Y[take,1:3];P=K[:,None]@C.columns(take)[:,:,1:3]
                    R=T@T.swapaxes(-1,-2)-np.eye(2)
                    one=P@T.swapaxes(-1,-2)[:,None];B=one+one.swapaxes(-1,-2)
                    jac=B.transpose(0,2,3,1).reshape(-1,n)
                    wt=np.repeat((1.+2*np.linalg.norm(R,axis=(1,2)))**2,4)/len(ids)
                    normal+=jac.T@(wt[:,None]*jac);rhs-=jac.T@(wt*R.ravel())
    dq=solve(normal,rhs,assume_a='pos')
    return dq,dict(weighted_linear_residual=float(np.linalg.norm(normal@dq-rhs)),ridge=penalty)
