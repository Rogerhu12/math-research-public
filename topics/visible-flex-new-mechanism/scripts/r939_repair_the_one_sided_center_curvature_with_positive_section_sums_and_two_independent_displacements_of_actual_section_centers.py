"""Change the actual entire center field with globally positive horizontal radii.

The two independent horizontal translations leave every sectional radius intact.
A frozen supporting affine form of the exact center Schur bound is used at each
sample. Neither the design nor its acceptance requires ordered outer height.
"""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy import sparse
import r939_close_the_whole_widening_polar_receiver_by_a_constant_meridian_radius_and_use_its_real_parallel_in_every_mirror_normalized_section as donor

def harmonic(fn,u):
    c,s=np.cos(u),np.sin(u)
    if fn==0:h,t,r=c,-s,0.*u
    elif fn==1:h,t,r=s,c,0.*u
    elif fn==2:h,t,r=1+0*u,0*u,1+0*u
    else:
        aa,bb=(1.,.27) if fn==3 else (.27,1.)
        h=np.hypot(aa*c,bb*s);t=(bb*bb-aa*aa)*s*c/h;r=(aa*bb)**2/h**3
    return np.stack((h,0*u,0*u,t,0*u,r))

def times(base,q):
    a,b,c=q;H=base[...,None]
    def k(i):return H[i]
    return np.stack((k(0)*a,k(1)*a+k(0)*b,k(2)*a+2*k(1)*b+k(0)*c,k(3)*a,k(4)*a+k(3)*b,k(5)*a))

class Shape:
    def __init__(self,body,time):
        self.body=body;self.time=time;self.zl,self.zr=body.zl,body.zr;self.r=body.r
        span=self.zr-self.zl
        knots=np.r_[np.zeros(6),[.008,.017,.030,.049,.073,.106,.15,.21,.28,.37,.47,.57,.68,.77,.84,.90,.941,.967,.984,.994],np.ones(6)]
        n=len(knots)-6;ids=np.arange(3,n-3)
        self.s=BSpline(knots,np.eye(n)[:,ids],5)
        self.count=len(ids);self.size=4*self.count+2
        self.coeff=np.zeros(self.size);self.coeff[-2:]=.095 if time>0 else 0.
        lo=np.r_[-.27*np.ones(self.count),np.zeros(3*self.count),[.045,.045] if time>0 else [0.,0.]]
        hi=np.r_[.31*np.ones(self.count),np.full(3*self.count,.27),[.22,.22] if time>0 else [0.,0.]]
        self.bounds=np.c_[lo,hi]
        if span<=0:raise ValueError('Unordered genuine center grafts')

    def design(self,z,u,H):
        z=np.asarray(z).ravel();u=np.asarray(u).ravel()
        L=self.zr-self.zl;x=np.clip((z-self.zl)/L,0.,1.);inside=(z>self.zl)&(z<self.zr)
        bs=[self.s(x,nu=j)/L**j*inside[:,None] for j in range(3)]
        columns=[times(H,bs)]+[times(harmonic(f,u),bs) for f in (2,3,4)]
        for f in (0,1):
            power0,power1=(3,4) if f==0 else (4,3)
            poly=np.polynomial.polynomial.polymul([0]*power0+[64.],np.polynomial.polynomial.polypow([1.,-1.],power1))
            B=[(self.time*np.polynomial.polynomial.polyval(x,np.polynomial.polynomial.polyder(poly,j))*inside/L**j)[:,None] for j in range(3)]
            columns.append(times(harmonic(f,u),B))
        return np.concatenate(columns,axis=2)
    def center(self,z,u):
        H=self.body.center(z,u)
        return H+np.einsum('knj,j->kn',self.design(z,u,H),self.coeff)
    def evaluate_grid(self,z,u,H):
        D=self.design(z,u,H)
        return z,u,H,D
    def grade(self,data,coeff):
        z,u,H,D=data;h,p,k,hd,b,rho=H+np.einsum('knj,j->kn',D,coeff)
        a=np.hypot(1.,p);c=1/(a*rho);m=b/a;K=k/a**3
        lower=.5*(c+c*m*m-K-np.hypot(c-c*m*m+K,2*c*m))
        low=int(np.argmin(lower));gap=max(0.,-lower[low]-1/(2*self.r))
        sup=np.min(h-.18*z*p)
        extra=max(0.,.055-sup);fit=gap+3*extra
        if self.time==0:
            center_hlimit=np.sqrt(np.maximum(.01,(1.499-self.r)**2-z*z))
            size=max(0.,float(np.max(h-center_hlimit)))
            weak=abs(np.cos(u))<1e-9
            if weak.any():size+=max(0.,float(np.max(h[weak])-(.7395-self.r)))
            fit+=14*size
        return float(fit),dict(minimum_center_curvature=float(lower[low]),location=[float(z[low]),float(u[low])],
             offset_factor=float(1+self.r*lower[low]),height_derivative=float((1-self.r*K).min()),
             sectional_radius=float(rho.min()),scaled_flow_support=float(sup),curvature_deficit=float(gap))

    def propose(self,data,coef,active):
        z,u,H0,D=data;H=H0+np.einsum('knj,j->kn',D,coef)
        h,p,k,_,b,rho=H;a=np.hypot(1.,p);B=1/(2*self.r);y=np.clip(b/(1/a+B*rho),-5.85,5.85)
        f=a**3-y*y/a;df=3*a*p+y*y*p/a**3
        margin=B*(f+2*y*b-B*y*y*rho)-k
        grad=D[2]-B*(df[:,None]*D[1]+2*y[:,None]*D[4]-B*(y*y)[:,None]*D[5])
        rows=[];vals=[]
        def add(A,rhs,slack=-1,weight=1.):
            slackcols=np.zeros((len(A),4))
            if slack>=0:slackcols[:,slack]=-np.broadcast_to(weight,(len(A),))
            rows.append(sparse.hstack((sparse.csr_matrix(A),sparse.csr_matrix(slackcols)),format='csr'))
            vals.append(np.broadcast_to(rhs,(len(A),)))
        # Division by a^3 expresses the slack in the vertical normal-component rate.
        add(grad[active],margin[active],0,a[active]**3)
        for sg in (-1.,1.):
            add(sg*D[1][active],.42)
            add(sg*D[0][active],.065)
        add((-D[0]+.18*z[:,None]*D[1])[active],(h-.18*z*p-.06)[active],1)
        if self.time==0:
            lim=np.sqrt(np.maximum(.01,(1.499-self.r)**2-z*z));add(D[0][active],(lim-h)[active],2)
            weak=abs(np.cos(u))<1e-9
            if weak.any():add(D[0][weak],.7395-self.r-h[weak],2)
        add(np.eye(self.size),0.,3);add(-np.eye(self.size),0.,3)
        bnd=self.bounds-coef[:,None]
        sol=linprog(np.r_[np.zeros(self.size),1.,4.,16.,.035],
            A_ub=sparse.vstack(rows),b_ub=np.concatenate(vals),bounds=bnd.tolist()+[(0,None)]*4,method='highs-ipm')
        if not sol.success:raise ArithmeticError(sol.message)
        return sol.x[:self.size],sol.x[self.size:].tolist()
    def fit(self,work,validation,steps):
        z,u,H,D=work
        active=np.arange(len(z))
        record=[]
        for _ in range(steps):
            c=self.coeff.copy();step,sl=self.propose(work,c,active);trials=[];best=None
            for q in (0.,.16,.36,.61,.84,1.):
                p=np.clip(c+q*step,self.bounds[:,0],self.bounds[:,1])
                e,m=self.grade(work,p);ev,mv=self.grade(validation,p);value=max(e,ev)+.45*(e+ev)
                trials.append([q,value,m['minimum_center_curvature'],mv['minimum_center_curvature']])
                if best is None or value<best[0]-1e-9:best=value,q,p.copy()
            record.append(dict(fraction=best[1],slacks=sl,trials=trials))
            self.coeff=best[2]
            if best[1]==0.:break
        return record
