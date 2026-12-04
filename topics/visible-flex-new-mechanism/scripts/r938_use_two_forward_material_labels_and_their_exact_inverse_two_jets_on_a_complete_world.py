"""Two globally guarded forward material labels on an unchanged working chart.
The inverse two-jet is algebraic at the actual world point; no sampled world point
is moved when a label changes. Spatial changes are separate genuine XYZ fields.
"""
import numpy as np
from scipy.interpolate import BSpline
from r938_complete_two_tilted_round_disks_with_free_spatial_splines_and_one_rotational_metric import (
    radial_basis,angular_basis,ORD,norm,dot)

TAU=2*np.pi

class Labels:
    def __init__(self,q,u,c):
        self.q=np.asarray(q);self.u=np.asarray(u);self.shape=(len(q),len(u));self.n=len(q)*len(u)
        self.nr=c['label_radial_controls'];self.na=2*c['label_angular_modes']+1;self.size=self.nr*self.na*2
        self.R,self.knots=radial_basis(self.q,self.nr,c['hard_coordinate_width'])
        self.U=angular_basis(self.u,c['label_angular_modes'])
        self.freq=np.r_[0,np.repeat(np.arange(1,c['label_angular_modes']+1),2)]
    def values(self,D):
        return np.stack([np.einsum('ir,rkc,jk->ijc',self.R[a],D,self.U[b],optimize=True).reshape(self.n,2) for a,b in ORD])
    def adjoint(self,A):
        out=np.zeros((self.nr,self.na,2))
        for j,(a,b) in enumerate(ORD):
            out+=np.einsum('ir,ijc,jk->rkc',self.R[a],A[j].reshape(*self.shape,2),self.U[b],optimize=True)
        return out
    def evaluate(self,D):
        V=self.values(D);q,u=np.meshgrid(self.q,self.u,indexing='ij')
        V[0,:,0]+=q.ravel();V[0,:,1]+=u.ravel();V[1,:,0]+=1;V[2,:,1]+=1
        return V
    def guard(self,D):
        # Positive B-spline partition and exact Fourier l1 bounds cover every point.
        C=np.pad(D,((3,3),(0,0),(0,0)));n=len(C)
        den=self.knots[6:6+n-1]-self.knots[1:n]
        A=5*np.diff(C,axis=0)/den[:,None,None]
        rq=np.max(np.sum(abs(A),axis=1),axis=0)
        ru=np.max(np.sum(abs(C)*self.freq[None,:,None],axis=1),axis=0)
        V=np.array([[rq[0],TAU*ru[0]],[rq[1]/TAU,ru[1]]])
        # Work on (q,u/(2pi)); a periodic lift with perturbation norm<1 is injective.
        upper=float(norm(V.ravel()))*(1+2e-11)+2e-11
        return dict(global_scaled_lipschitz_upper=upper,scaled_derivative_entry_bounds=V.tolist(),
            determinant_lower=(1-upper)**2 if upper<1 else None)
    def material(self,W,D):
        M=self.evaluate(D);J=M[1:3].transpose(1,0,2);det=np.linalg.det(J)
        if det.min()<=0 or M[0,:,0].min()<-2e-12 or M[0,:,0].max()>1+2e-12:
            raise ArithmeticError('The forward material chart is not admissible')
        inv=np.linalg.inv(J);G=inv@W[1:3].transpose(1,0,2)
        Z=W.copy();Z[1:3]=G.transpose(1,0,2)
        B=W[3:]-M[3:,:,0,None]*Z[1]-M[3:,:,1,None]*Z[2]
        H=np.stack((B[[0,1]],B[[1,2]]),axis=1).transpose(2,0,1,3)
        T=np.einsum('nai,nijc,nbj->nabc',inv,H,inv)
        Z[3],Z[4],Z[5]=T[:,0,0],T[:,0,1],T[:,1,1]
        return dict(M=M,J=J,inv=inv,det=det,Z=Z)

class Reference:
    def __init__(self,c,seed):
        self.c=c;self.seed=seed;self.ng=c['metric_controls']
        unused,knots=radial_basis(np.array([0.,.5,1.]),self.ng,c['hard_coordinate_width'])
        total=len(knots)-6;self.sp=BSpline(knots,np.eye(total),5,extrapolate=False)
    def evaluate(self,q,G):
        w=self.c['hard_coordinate_width'];qc=np.clip(q,w,1-w);inside=(q>=w)&(q<=1-w)
        B=[np.where(inside[:,None],self.sp(qc,nu=j)[:,3:-3],0.) for j in range(4)]
        V=np.stack([A@G for A in B])
        t=np.minimum(q,1-q);sign=np.where(q<=.5,1.,-1.)
        base=[self.seed.radius(t,nu=j)*sign**j for j in range(4)]
        lam=self.c['end_radial_rate']*np.exp(V[0,:,0]);p=base[0]*np.exp(V[0,:,1]);a=V[0,:,2]
        f0=base[1]/base[0];h0=base[2]/base[0];k0=base[3]/base[0]
        f=f0+V[1,:,1];dl=V[1,:,0];aq=V[1,:,2]
        h=h0+2*f0*V[1,:,1]+V[2,:,1]+V[1,:,1]**2
        third=k0+3*h0*V[1,:,1]+3*f0*(V[2,:,1]+V[1,:,1]**2)+V[3,:,1]+3*V[1,:,1]*V[2,:,1]+V[1,:,1]**3
        m=h-f*dl;K=-m/lam**2
        mq=third-h*f-(h-f*f)*dl-f*V[2,:,0]
        Kq=-(mq-2*m*dl)/lam**2
        return dict(B=B,V=V,lam=lam,p=p,a=a,f=f,dl=dl,aq=aq,K=K,Kq=Kq)

def metric_rows(U,V,log_weight):
    n=len(U);rt=np.sqrt(2)
    residual=[dot(U,U)-1,rt*dot(U,V),dot(V,V)-1]
    du=[2*U,rt*V,np.zeros_like(U)];dv=[np.zeros_like(V),rt*U,2*V]
    if log_weight:
        A=np.stack((dot(U,U),dot(U,V),dot(U,V),dot(V,V)),axis=1).reshape(n,2,2)
        eps=1e-12;ev,Q=np.linalg.eigh(A+eps*np.eye(2))
        if ev.min()<=0:raise ArithmeticError('The actual metric lost positivity')
        logs=np.log(ev);H=np.einsum('nai,ni,nbi->nab',Q,logs,Q)-np.log1p(eps)*np.eye(2)
        den=ev[:,1]-ev[:,0];near=abs(den)<1e-8*np.maximum(ev[:,0],ev[:,1])
        off=np.divide(logs[:,1]-logs[:,0],den,out=2/(ev[:,0]+ev[:,1]),where=~near)
        L=np.zeros((n,2,2));L[:,0,0]=1/ev[:,0];L[:,1,1]=1/ev[:,1];L[:,0,1]=L[:,1,0]=off
        E=np.array([[[1.,0.],[0.,0.]],[[0.,1/rt],[1/rt,0.]],[[0.,0.],[0.,1.]]])
        for k,h in enumerate((H[:,0,0],rt*H[:,0,1],H[:,1,1])):
            EQ=np.einsum('nia,ij,njb->nab',Q,E[k],Q);C=np.einsum('nai,nij,nbj->nab',Q,L*EQ,Q)
            residual.append(log_weight*h)
            du.append(2*log_weight*(C[:,0,0,None]*U+C[:,0,1,None]*V))
            dv.append(2*log_weight*(C[:,1,0,None]*U+C[:,1,1,None]*V))
    return np.stack(residual),np.stack(du),np.stack(dv)

def gauss_world_gradient(s):
    W,N,area=s['W'],s['N'],s['area'];det=area**2
    L=-dot(N,W[3]);M=-dot(N,W[4]);P=-dot(N,W[5]);K=(L*P-M*M)/det
    A=np.zeros_like(W);A[3]=-P[:,None]*N/det[:,None];A[4]=2*M[:,None]*N/det[:,None];A[5]=-L[:,None]*N/det[:,None]
    h=(-P[:,None]*W[3]+2*M[:,None]*W[4]-L[:,None]*W[5])/det[:,None]
    z=(h-N*dot(N,h)[:,None])/area[:,None]
    A[1]=np.cross(W[2],z)-2*K[:,None]*np.cross(W[2],N)/area[:,None]
    A[2]=np.cross(z,W[1])-2*K[:,None]*np.cross(N,W[1])/area[:,None]
    return K,A
