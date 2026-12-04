"""Build one registered spatial position from a homogeneous support. All three coordinates use the same scalar."""
from math import factorial
import numpy as np
from scipy.interpolate import make_interp_spline, BSpline
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from r938_restore_both_actual_wide_rims_after_selecting_a_shortened_and_scaled_smyth_cap_by_continuous_support_inequalities import sample

tau=2*np.pi
def dot(a,b):return np.sum(a*b,axis=-1)
def vec(A):return np.stack(A,axis=-1)
def interp(a,v):
    return make_interp_spline(np.r_[a,a[0]+tau],np.r_[v,v[:1]],k=5,bc_type='periodic')

class Jet:
    """Factorial-divided (x, longitude) Taylor coefficients of total order three."""
    def __init__(self,c):self.c=c
    @classmethod
    def scalar(cls,a):
        return cls({(0,0):a})
    def __add__(self,b):
        if not isinstance(b,Jet):b=Jet.scalar(b)
        return Jet({q:self.c.get(q,0)+b.c.get(q,0) for q in self.c.keys()|b.c.keys()})
    __radd__=__add__
    def __neg__(self):return Jet({q:-v for q,v in self.c.items()})
    def __sub__(self,b):return self+(-b)
    def __rsub__(self,b):return -self+b
    def __mul__(self,b):
        if not isinstance(b,Jet):return Jet({q:b*v for q,v in self.c.items()})
        co={}
        for (i,j),v in self.c.items():
            for (k,l),w in b.c.items():
                if i+j+k+l<=3:
                    q=(i+k,j+l);co[q]=co.get(q,0)+v*w
        return Jet(co)
    __rmul__=__mul__
    def __pow__(self,k):
        if isinstance(k,(int,np.integer)) and k>=0:
            if k==0:return Jet.scalar(1.)
            if k==1:return self
            a=self**(k//2);b=a*a
            return b if k%2==0 else b*self
        a=self.c[(0,0)];v=Jet({q:w/a for q,w in self.c.items() if q!=(0,0)})
        return (1+k*v+(k*(k-1)/2)*(v*v)+(k*(k-1)*(k-2)/6)*(v*v*v))*(a**k)
    def der(self,axis):
        return Jet({(i-(axis==0),j-(axis==1)):(i if axis==0 else j)*v for (i,j),v in self.c.items() if (i if axis==0 else j)>0})
    def val(self,i=0,j=0):
        return self.c.get((i,j),0)*factorial(i)*factorial(j)

def trig_jet(a,mode,sine=False):
    return Jet({(0,j):mode**j*np.cos(mode*a+(j-int(sine))*np.pi/2)/factorial(j) for j in range(4)})

class Rim:
    def __init__(self,co,r,n):
        self.co=co;self.r=r;u=tau*np.arange(n)/n
        X,T,U,A,M,D=sample(co,u);N=np.cross(U,T);N/=np.linalg.norm(N,axis=1)[:,None]
        n_h=np.linalg.norm(N[:,:2],axis=1)
        self.phi=np.unwrap(np.arctan2(N[:,1],N[:,0]));self.u=u
        if np.min(n_h)<.001 or np.min(np.diff(np.r_[self.phi,self.phi[0]+tau]))<=0:raise ValueError('Hard Gauss longitude folds')
        y=N[:,2]/n_h;er=N[:,:2]/n_h[:,None];C=X-r*N
        base=dot(er,C[:,:2])+y*C[:,2];self.data=interp(self.phi,np.column_stack((y,base,C[:,2])))
        self.angle=interp(u,self.phi-u)
    def values(self,phi):
        return [Jet({(0,j):self.data(phi,nu=j)[:,k]/factorial(j) for j in range(4)}) for k in range(3)]
    def lift(self,u):return u+self.angle(u)

class Support:
    def __init__(self,ends,r,n,opt):
        self.r=r;self.rims=[Rim(x,r,n) for x in ends];self.opt=opt
        a=tau*np.arange(n)/n
        p,q=[m.data(a) for m in self.rims];d=q[:,0]-p[:,0];dz=q[:,2]-p[:,2]
        frac=(q[:,1]-p[:,1]-d*p[:,2])/(d*dz);room=min(frac.min(),1-frac.max())
        if min(d.min(),dz.min(),room)<=0:raise ValueError('Selected finite ports have inconsistent two-end support slopes')
        self.degree=max(2,int(np.ceil(1/room))+1);self.nh=opt['free_harmonics']+1
        if self.degree>opt['maximum_density_order']:raise ValueError('The positive endpoint-moment density needs more resolution')
        br=np.array(opt['radial_breaks']);kn=np.r_[[0.]*6,br,[1.]*6]
        nc=len(kn)-6
        self.basis=BSpline(kn,np.eye(nc)[:,2:-2],5);self.nr=nc-4
        self.info=dict(endpoint_moment_fraction=[float(frac.min()),float(frac.max())],normal_slope_separation=float(d.min()),
            contracted_center_height_separation=float(dz.min()),density_order=self.degree,shape_columns=self.nr*self.nh)
    def zeros(self):return np.zeros((self.nr,self.nh))
    def geometry(self,x,a,c,full=True):
        x,a=np.broadcast_arrays(np.atleast_1d(x),np.atleast_1d(a))
        y0,f0,z0=self.rims[0].values(a);y1,f1,z1=self.rims[1].values(a)
        X=Jet({(0,0):x,(1,0):np.ones_like(x)});d=y1-y0;dz=z1-z0
        inv=d**-1;y=y0+d*X;ell=(1+y*y)**.5
        m=((f1-f0)*inv-z0)*(dz**-1);k=self.degree
        q=((k+1)-(k+2)*m)*(1./k)
        W=(1-q)*(X-(1-(1-X)**(k+2))*(1./(k+2)))+q*(X**(k+2))*(1./(k+2))
        F=f0+d*(z0*X+dz*W)
        modes=2*np.arange(self.nh);tails={}
        for i in range(4):
            work=self.basis(x,nu=i)@c
            for j in range(4-i):
                v=(modes**j*np.cos(a[:,None]*modes+j*np.pi/2)*work).sum(axis=1)
                tails[i,j]=v/(factorial(i)*factorial(j))
        F=F+Jet(tails)
        shift=y.der(1)*inv;Z=F.der(0)*inv;H=F.der(1)-Z*y.der(1)
        Fyy=Z.der(0)*inv;Fyt=Z.der(1)-shift*Z.der(0);Ftt=H.der(1)-shift*H.der(0)
        Q=np.empty((len(x),2,2));Q[:,0,0]=(ell**3*Fyy).val()
        Q[:,0,1]=Q[:,1,0]=(ell**2*Fyt).val()
        Q[:,1,1]=(ell*(F+Ftt-y*Z)).val()
        R=F-y*Z;ct=trig_jet(a,1);st=trig_jet(a,1,True)
        center=vec(((ct*R-st*H).val(),(st*R+ct*H).val(),Z.val()))
        if not full:return Q,center
        rad=self.r*(ell**-1);RR=R+rad
        coords=(ct*RR-st*H,st*RR+ct*H,Z+y*rad)
        six=np.stack([vec([v.val(i,j) for v in coords]) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
        return Q,center,six
    def columns(self,x,a):
        # Each column is an exact linear perturbation of F before differentiating either spatial position or radius matrix.
        p=self.rims[0].data;q=self.rims[1].data
        yp0,yp1=p(a)[:,0],q(a)[:,0];d=yp1-yp0;y=yp0+x*d;ell=np.sqrt(1+y*y)
        dy=q(a,nu=1)[:,0]-p(a,nu=1)[:,0];yt=p(a,nu=1)[:,0]+x*dy
        ytt=p(a,nu=2)[:,0]+x*(q(a,nu=2)[:,0]-p(a,nu=2)[:,0]);b=yt/d
        k=2*np.arange(self.nh);R=[self.basis(x,nu=i) for i in range(3)]
        U=[k**j*np.cos(a[:,None]*k+j*np.pi/2) for j in range(3)]
        def bmat(i,j):return (R[i][:,:,None]*U[j][:,None,:]).reshape(len(a),-1)
        f=bmat(0,0);fx=bmat(1,0);fxx=bmat(2,0);ft=bmat(0,1);fxt=bmat(1,1);ftt=bmat(0,2)
        z=fx/d[:,None];h=ft-b[:,None]*fx
        q0=(ell**3/d**2)[:,None]*fxx
        q1=(ell**2/d)[:,None]*(fxt-b[:,None]*fxx-(dy/d)[:,None]*fx)
        q2=ell[:,None]*(f+ftt-2*b[:,None]*fxt+b[:,None]**2*fxx+((2*b*dy-ytt)/d)[:,None]*fx-y[:,None]*z)
        rr=f-y[:,None]*z;ct=np.cos(a)[:,None];st=np.sin(a)[:,None]
        return (q0,q1,q2),(ct*rr-st*h,st*rr+ct*h,z)
    def solve(self,c,opt,level):
        nr,na=opt['solver_grid'][level];x,a=np.meshgrid(np.linspace(0,1,nr),tau*(np.arange(na)+.31)/na,indexing='ij')
        x=x.ravel();a=a.ravel();Q,C=self.geometry(x,a,c,False);e,W=np.linalg.eigh(Q);q,dC=self.columns(x,a)
        v=W[:,:,0];s=np.linalg.norm(C,axis=1);normal=C/np.maximum(s,1e-12)[:,None]
        eps=opt['strict_radius_margin'];bound=opt['center_budget']
        rows=[];rhs=[]
        # Fixed coordinate directions and the actual minimum eigenvector cut the same affine 2x2 matrix.
        for b in (v,np.broadcast_to([1.,0.],v.shape),np.broadcast_to([0.,1.],v.shape),
                  np.broadcast_to(np.array([1.,1.])/np.sqrt(2),v.shape),np.broadcast_to(np.array([1.,-1.])/np.sqrt(2),v.shape)):
            w0=b[:,0];w1=b[:,1]
            D=w0[:,None]**2*q[0]+2*(w0*w1)[:,None]*q[1]+w1[:,None]**2*q[2]
            old=np.einsum('ni,nij,nj->n',b,Q,b)
            rows.append(np.column_stack((-D,-np.ones(len(x)),np.zeros(len(x)))))
            rhs.append(old-eps)
        one=sum(normal[:,j,None]*dC[j] for j in range(3))
        rows.append(np.column_stack((one,np.zeros(len(x)),-np.ones(len(x)))));rhs.append(bound-s)
        lim=opt['coefficient_trust'][level];m=c.size
        z=linprog(np.r_[np.zeros(m),1.,opt['origin_weight']],A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),
                  bounds=[(-lim,lim)]*m+[(0.,None),(0.,None)],method='highs',options={'time_limit':opt['lp_seconds']})
        return (z.x[:m].reshape(c.shape) if z.success else None),dict(success=bool(z.success),message=z.message,
               model_minimum_radius=float(e[:,0].min()),model_center_norm=float(s.max()),rows=sum(map(len,rows)),
               epigraphs=(z.x[-2:].tolist() if z.success else None))
