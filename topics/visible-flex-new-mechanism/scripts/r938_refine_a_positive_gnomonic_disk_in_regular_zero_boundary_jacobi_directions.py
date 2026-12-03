"""Higher Dirichlet degrees at fixed boundary data on a positive round cap.

The unit disk variables below are the two gnomonic coordinates divided by tan(r_b).
The free columns vanish identically on the entire material rim.
"""
from math import comb
import numpy as np
from numpy.polynomial import polynomial as poly
from scipy.special import eval_jacobi, roots_legendre
from scipy.optimize import linprog

import r938_solve_a_free_complete_spindle_Dirichlet_disk_and_develop_one_regular_position as disk


def harmonics(z, m):
    shape=z.shape
    v=z**m
    a=m*z**(m-1) if m else np.zeros(shape,dtype=complex)
    b=m*(m-1)*z**(m-2) if m>=2 else np.zeros(shape,dtype=complex)
    return v.real, a.real, -a.imag, b.real, -b.imag, -b.real


def hessian_columns(x,y,modes,degree,rim):
    x,y=np.broadcast_arrays(x/rim,y/rim)
    z=x+1j*y;t=x*x+y*y
    columns=[]
    for m in modes:
        columns.append(np.stack(harmonics(z,int(m))[3:],axis=-1))
    for m in range(0,degree+1,2):
        H,Hx,Hy,Hxx,Hxy,Hyy=harmonics(z,m)
        for j in range((degree-m)//2+1):
            # Jacobi in squared radius, normalized to P_j(1)=1.
            F=eval_jacobi(j,0,m,2*t-1)
            Ft=(j+m+1)*eval_jacobi(j-1,1,m+1,2*t-1) if j else np.zeros_like(t)
            Ftt=(j+m+1)*(j+m+2)*eval_jacobi(j-2,2,m+2,2*t-1) if j>=2 else np.zeros_like(t)
            g=(1-t)*F;gt=(1-t)*Ft-F;gtt=(1-t)*Ftt-2*Ft
            columns.append(np.stack((Hxx*g+4*x*Hx*gt+H*(2*gt+4*x*x*gtt),
                Hxy*g+2*(y*Hx+x*Hy)*gt+4*x*y*H*gtt,
                Hyy*g+4*y*Hy*gt+H*(2*gt+4*y*y*gtt)),axis=-1))
    return np.stack(columns,axis=-2)/rim**2


def as_monomials(modes,degree,c):
    # Convert once for rapid radial transport and independent Hessian comparison.
    n=max(degree+2,max(modes))+1
    a=np.zeros((n,n),dtype=float)
    def add(m,radial,weight):
        for l,co in enumerate(radial):
            for k in range(0,m+1,2):
                h=comb(m,k)*(-1)**(k//2)
                for r in range(l+1):
                    a[m-k+2*r,k+2*(l-r)]+=weight*co*comb(l,r)*h
    col=0
    for m in modes:
        add(m,[1.],c[col]);col+=1
    for m in range(0,degree+1,2):
        for j in range((degree-m)//2+1):
            # Shifted Jacobi exact integer coefficients in t.
            # P_j^(0,m)(2t-1)=sum_l C(j,l) C(j+m+l,l+m) (-1)^(j-l) t^l.
            radial=[(-1)**(j-l)*comb(j,l)*comb(j+m+l,j) for l in range(j+1)]
            add(m,np.convolve(radial,[1.,-1.]),c[col]);col+=1
    if col!=len(c):raise ValueError('Incomplete Jacobi coefficient conversion')
    return a


def background(x,y,h):
    c=1/np.sqrt(1+x*x+y*y);z=y*c;d=np.sqrt(1-z*z);b=np.sqrt(1-h*h*z*z)

    sx=x*c;sy=y*c;A=b/(h*d);F2=(h*h-1)/(h*b*d**3)
    zx=-sx*sy;zy=1-sy*sy
    return c[...,None]*np.stack((A*(1-sx*sx)+F2*zx*zx,
        -A*sx*sy+F2*zx*zy,A*(1-sy*sy)+F2*zy*zy),axis=-1)


def lattice(rim,nr,nu,shift,include_edge):
    # Two unrelated positive quadrant grids for working and measurement.
    t,_=roots_legendre(nr)
    v=(1+t)/2
    if include_edge:v=np.r_[0.,v,1.]
    u=np.unique(np.r_[0.,(np.arange(nu)+shift)*np.pi/(2*nu),np.pi/2])
    x=rim*np.sqrt(v[:,None])*np.cos(u[None,:]);y=rim*np.sqrt(v[:,None])*np.sin(u[None,:])
    return x,y


class RefinedDisk:
    def __init__(self,sp,modes,degree):
        self.S,self.r,self.h=sp.S,sp.r,sp.h
        self.rim=np.tan(self.r);self.modes=tuple(map(int,modes));self.degree=degree
        self.nb=len(modes)

    def grid(self,nr,nu,shift,edge=True):
        x,y=lattice(self.rim,nr,nu,shift,edge)
        target=(1+x*x+y*y)**-2
        return background(x,y,self.h),hessian_columns(x,y,self.modes,self.degree,self.rim),target,x,y

    def set_control(self,c):
        self.c=np.asarray(c).copy()
        self.monomial=as_monomials(self.modes,self.degree,self.c)
        dv=lambda i,j:poly.polyder(poly.polyder(self.monomial,m=i,axis=0),m=j,axis=1)/self.rim**2
        self.second=[dv(2,0),dv(1,1),dv(0,2)]

    def fit(self,bound,mesh):
        tab=self.grid(mesh[0],mesh[1],.273);h0,cols,target=tab[:3]
        b=cols[...,self.nb:,:]/target[...,None,None]
        c=np.r_[bound,np.zeros(cols.shape[-2]-self.nb)]
        def vals(z):
            H,det,lam=disk.evaluate_form((h0,cols,target),z)
            return H,det/target,lam.min()
        history=[]
        for i in range(12):
            H,e,lower=vals(c)
            if lower<=0:raise ValueError('Initial iterate lost convexity')
            J=(b[...,0]*H[...,2,None]+b[...,2]*H[...,0,None]-2*b[...,1]*H[...,1,None]).reshape(-1,len(c)-self.nb)
            r=e.ravel();scale=np.maximum(np.linalg.norm(J,axis=0),1e-18)
            if i<4:
                dc=np.linalg.lstsq(J/scale,-r,rcond=2e-13)[0]/scale
                objective=np.linalg.norm
            else:
                # Minimax refinement on the full working set.
                A=np.vstack((J/scale,-J/scale));A=np.column_stack((A,-np.ones(len(A))))
                norm=max(abs(r).max(),1.e-12)
                lp=linprog(np.r_[np.zeros(J.shape[1]),1.],A_ub=A,b_ub=np.r_[-r,r]/norm,
                       bounds=[(None,None)]*J.shape[1]+[(0,None)],method='highs')
                if not lp.success:break
                dc=lp.x[:-1]*norm/scale
                objective=lambda rr:np.max(abs(rr))
            score=float(objective(r));accepted=0.
            for frac in (1.,.5,.25,.125,.0625):
                trial=c.copy();trial[self.nb:]+=frac*dc
                _,e1,lo=vals(trial)
                if lo>0 and objective(e1.ravel())<score*(1.-4e-14):
                    c=trial;accepted=frac;break
            history.append((i,float(abs(r).max()),float(lower),accepted))
            if accepted==0 and i>=4:break
        self.set_control(c)
        return history

    def surface_form(self,x,y):
        base=background(x,y,self.h)
        J=np.stack([poly.polyval2d(x/self.rim,y/self.rim,p) for p in self.second],axis=-1)
        return base+J

    def check(self,nr,nu):
        base,B,target,x,y=self.grid(nr,nu,.413)
        H,e,lam=disk.evaluate_form((base,B,target),self.c)
        R=self.surface_form(x,y)
        return dict(relative_determinant=float(np.max(abs(e/target))),
              min_Hessian=float(lam.min()),conversion_max=float(np.max(abs(R-H))),
              polynomial_L1=float(np.sum(abs(self.monomial))))

    def shape(self,rad,u,control):
        rad,u=np.broadcast_arrays(rad,u);co=np.cos(rad);x=np.tan(rad)*np.cos(u);y=np.tan(rad)*np.sin(u)
        a,b,d=np.moveaxis(self.surface_form(x,y),-1,0);cs=np.cos(u);sn=np.sin(u)
        k=(a*cs**2+2*b*cs*sn+d*sn**2)/(self.S*co**3)
        m=((d-a)*cs*sn+b*(cs**2-sn**2))/(self.S*co**2)
        l=(d*cs**2-2*b*cs*sn+a*sn**2)/(self.S*co)
        return k,m,l,a*d-b*b-co**4,(a+d-np.hypot(a-d,2*b))/2
