"""Simultaneous actual shape and two-label variation for a registered rolling family."""
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.optimize import linprog
import r939_vary_the_true_outer_position_and_both_material_metric_columns_at_fixed_orbit_coordinates_of_the_moving_center_support as diff
import r939_match_two_true_material_openings_in_an_ordered_orbit_chart_and_pull_back_the_same_outer_surface_with_both_spatial_derivatives as mat
import r939_repair_the_one_sided_center_curvature_with_positive_section_sums_and_two_independent_displacements_of_actual_section_centers as shape_module
ray=mat.orbit
op=shape_module.donor.op

class Labels:
    def __init__(self):
        self.knots=np.r_[np.repeat(.004,6),[.08,.23,.42,.62,.81,.95],np.repeat(.996,6)]
        n=len(self.knots)-6;self.cols=np.arange(3,n-3);self.rad=BSpline(self.knots,np.eye(n)[:,self.cols],5)
        self.full_rows=n;self.co=np.zeros((2,len(self.cols),5));self.size=self.co.size
    def bases(self,x,u):
        c,s=np.cos(2*u),np.sin(2*u);c4,s4=np.cos(4*u),np.sin(4*u);zero=0*u
        ang=np.stack((1+zero,c,s,c4,s4),axis=1)
        a1=np.stack((zero,-2*s,2*c,-4*s4,4*c4),axis=1);a2=-ang*np.array([0,4,4,16,16])
        inside=((x>.004)&(x<.996))[:,None]
        B=[self.rad(np.clip(x,.004,.996),nu=j)*inside for j in range(3)]
        def outer(x,y):return (x[:,:,None]*y[:,None,:]).reshape(len(u),-1)
        return np.stack([outer(B[i],v) for i,v in ((0,ang),(1,ang),(0,a1),(2,ang),(1,a1),(0,a2))])
    def mapping(self,x,u):
        basis=self.bases(x,u);d=np.einsum('kni,ji->jkn',basis,self.co.reshape(2,-1))
        return mat.coordinate(x,1)+d[0],mat.coordinate(u,2)+d[1],basis
    def jac_bound(self,coef):
        a=np.zeros((2,self.full_rows,5));a[:,self.cols]=coef
        span=self.knots[6:-1]-self.knots[1:-6]
        dx=5*abs(np.diff(a,axis=1))/span[None,:,None]
        du=abs(a)*np.array([0,2,2,4,4])
        return np.max(dx.sum(axis=2),axis=1)+np.max(du.sum(axis=2),axis=1)

def donors(S,wide):
    L=S.body.L;conv=np.array([1.,L,1.,L**2,L,1])[:,None,None]
    def left(x,u):return conv*wide.raw(wide.ta+L*x,u+S.body.beta)
    def right(x,u):return conv*S.body.cap.upper(L*x,u,L)
    uu=np.arange(185)*2*np.pi/185
    def center_height(W):
        normal=np.cross(W[2],W[1]);normal/=np.linalg.norm(normal,axis=1)[:,None]
        return W[0,:,2]-S.r*normal[:,2]
    lower=center_height(left(0*uu,uu)).min()-.009
    upper=center_height(right(1+0*uu,uu)).max()+.014
    return left,right,lower,upper

class Frame:
    def __init__(self,body,time,wide,lam,archive,hard):
        self.src=body;self.time=time;self.var=shape_module.Shape(body,time);self.lab=Labels();self.lam=lam
        self.data=archive;self.hard=hard
        left,right,self.lo,self.hi=donors(body,wide)
        self.labels=mat.Material(left,right,lam,lock=.001,stop=.0017,ramp=.0017)
        self.donors=(left,right);self.ns=self.var.size;self.size=self.ns+self.lab.size
    def coef(self):return np.r_[self.var.coeff,self.lab.co.ravel()]
    def set(self,c):
        self.var.coeff=c[:self.ns].copy();self.lab.co=c[self.ns:].reshape(self.lab.co.shape).copy()
    def measure(self,x,u,derivative=True):
        Q,A,B=self.lab.mapping(x,u)
        w,b,info=self.labels.labels(Q[0],A[0])
        wa=mat.pull(w,Q,A);ba=mat.pull(b,Q,A)
        O=ray.Orbit(self.var.center,self.src.r,self.lam,self.lo,self.hi,36,63)
        W,inv,Z,phi=O.evaluate(w[0],b[0],return_nodes=True);info.update(inv)
        mapped=ray.compose(W,wa,ba)
        T=mapped[1:3].transpose(1,0,2);G=T@np.swapaxes(T,1,2)
        if not derivative:return mapped,G,info,None
        h0=self.src.center(Z,phi);D=self.var.design(Z,phi,h0)
        H=h0+np.einsum('knj,j->kn',D,self.var.coeff)
        geometry=ray.fields(lambda z,t:H,Z,phi,self.src.r,self.lam)
        dW=diff.spatial_variation(H,phi,geometry,W,D,self.lam)
        scols=diff.material_columns(W,wa,ba,dW)
        base=ray.compose(W,w,b);zero=np.zeros_like(B[:3]);ba_x=np.concatenate((B[:3],zero),axis=2)
        ba_u=np.concatenate((zero,B[:3]),axis=2)
        vv=diff.material_columns(base,Q,A,np.zeros((3,len(x),3,self.lab.size)),ba_x,ba_u)
        return mapped,G,info,diff.metric_variation(mapped,np.concatenate((scols,vv),axis=3))

    def physical(self):
        z,u,h0,D=self.data;r=self.src.r;c=self.var.coeff;H=h0+np.einsum('knj,j->kn',D,c)
        C,N,K,qz=op.physical.normal_data(H,z,u);X=C+r*N
        contacts=op.contacts(X,N,self.hard,r)
        cv=[];rhs=[]
        sh=np.c_[np.cos(u),np.sin(u),0.*u];tan=np.c_[-sh[:,1],sh[:,0],sh[:,2]]
        a=np.hypot(1.,H[1]);V=H[1,:,None]*sh;V[:,2]=1.
        dN=-V[:,:,None]*D[1,:,None,:]/a[:,None,None]**3
        dX=sh[:,:,None]*D[0,:,None,:]+tan[:,:,None]*D[3,:,None,:]+r*dN
        for sg,ii,jj,e,v,count in contacts:
            J=np.zeros((len(ii),3,self.ns))
            for indices,sign in ((ii,-1),(jj,1)):
                index=indices%count;use=index<len(X);ik=index[use];raw=dX[ik].copy()
                if sign==-1:raw+=sg*r*dN[ik]
                raw[:,:, :]*=np.where(indices[use]>=count,-1.,1.)[:,None,None]**np.array([0.,0.,1.])[None,:,None]
                J[use]+=sign*raw
            cv.append(-np.einsum('ni,nij->nj',e,J));rhs.append(v)
        return H,D,K,contacts,np.vstack(cv),np.concatenate(rhs)

def eigen_rays(G,H):
    C=np.linalg.inv(np.linalg.cholesky(G));E,Q=np.linalg.eigh(C@H@C.transpose(0,2,1))
    return E,C.transpose(0,2,1)@Q

def fit(frames,material):
    nf=len(frames);size=frames[0].size;ns=frames[0].ns;rows=[];rhs=[];tot=nf*size
    def add(parts,limit,slack,weight=1.):
        n=len(next(iter(parts.values())))
        places=[sparse.csr_matrix(parts[j]) if j in parts else sparse.csr_matrix((n,size)) for j in range(nf)]
        C=np.zeros((n,4))
        if slack>=0:C[:,slack]=-1.
        rows.append(sparse.hstack([weight*p for p in places]+[sparse.csr_matrix(C)],format='csr'))
        rhs.append(weight*np.broadcast_to(limit,(n,)))
    def shape(A):return np.pad(A,((0,0),(0,size-ns)))
    G0,d0=material[0][1],material[0][3]
    for j,frame in enumerate(frames):
        if j:
            G,dG=material[j][1],material[j][3];mu,R=eigen_rays(G0,G)
            for i in (0,1):
                v=R[:,:,i];old=np.log(mu[:,i])
                project=lambda M:np.einsum('ni,nijk,nj->nk',v,M,v,optimize=True)
                curr=project(dG)/mu[:,i,None];initial=project(d0)
                for sign in (1.,-1.):add({0:-sign*initial,j:sign*curr},-sign*old,0)
        H,D,K,contacts,db,val=frame.physical();r=frame.src.r;z,u,_,_=frame.data
        h,p,k,_,b,rho=H;a=np.hypot(1.,p);B=1/(2*r);y=np.clip(b/(1/a+B*rho),-5.85,5.85)
        margin=B*(a**3-y*y/a+2*y*b-B*y*y*rho)-k
        ds=D[2]-B*((3*a*p+y*y*p/a**3)[:,None]*D[1]+2*y[:,None]*D[4]-B*y[:,None]**2*D[5])
        add({j:shape(ds/a[:,None]**3)},margin/a**3,1)
        add({j:shape(db)},-val,2,12.)
        for sign in (1.,-1.):
            add({j:shape(sign*D[0])},.032,-1);add({j:shape(sign*D[1])},.24,-1)
        if j==0:
            lim=np.sqrt(np.maximum(.01,(1.499-r)**2-z*z))
            add({j:shape(D[0])},np.maximum(0.,lim-h),-1)
            weak=abs(np.cos(u))<1e-8
            if weak.any():add({j:shape(D[0][weak])},np.maximum(0.,.740-r-h[weak]),-1)
    bounds=[]
    for f in frames:
        co=f.coef();bb=f.var.bounds-co[:ns,None];bounds.extend(bb.tolist())
        bounds.extend([(-.006,.006)]*(size-ns))
    sol=linprog(np.r_[np.zeros(tot),1.,.25,.75,.0001],A_ub=sparse.vstack(rows),b_ub=np.concatenate(rhs),
                bounds=bounds+[(0.,None)]*4,method='highs-ipm')
    if not sol.success:raise ArithmeticError(sol.message)
    return sol.x[:tot].reshape(nf,size),sol.x[tot:].tolist()
