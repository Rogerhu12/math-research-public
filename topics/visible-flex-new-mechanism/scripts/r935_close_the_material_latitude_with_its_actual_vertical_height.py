"""A cyclically closed spatial latitude with prescribed vertical height and differentiated load."""
from fractions import Fraction as Q
from math import comb
import numpy as np
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import jd,unary
from r935_the_actual_global_nonlinear_horizontal_bearing_field_on_both_poles import Nonlinear, power, expi, inverse
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import I,F,prange,basis,combine


def coefficients(n):
    b=Q(-1,2)
    for j in range(1,n+1):
        for k in range(-j,j+1):
            sign=-1 if k%2 else 1
            yield j,k,b*sign*Q(comb(2*j,j-k),4**j)
        b*=Q(2*j-1,2*j+2)


def slope_bound(model,bins):
    b=F(model['b']);m=model['m'];A=combine(list(map(F,model['A'])),basis(len(model['A']),'L'))
    Ap=[i*A[i] for i in range(1,len(A))] or [Q(0)]
    upper=Q(0)
    for i in range(bins):
        lo=Q(2*i,bins)-1;hi=lo+Q(2,bins);z=I(lo,hi);S=1-z.sq();R=(b+(1-b)*z.sq()).sqrt()
        inv=I(1/R.b,1/R.a);a=prange(A,lo,hi);ap=prange(Ap,lo,hi)
        C=(m*(m+1)*z*R*a-S*(R*ap+(m*m-1)*(1-b)*z*inv*a))*Q(1,m*m)
        fac=m*m*max(abs(C.a),abs(C.b))**2*S.b**(m-1)/R.a**2
        upper=max(upper,fac)
    return upper


def error_bound(load_abs,fac,n):
    v=Q(load_abs)**2*fac
    if v>=1:return dict(positive=False,squared_slope_upper=str(v))
    b=Q(1,2)
    for j in range(1,n+1):b*=Q(2*j-1,2*j+2)
    e=b*v**(n+1)/(1-v)
    return dict(positive=True,squared_slope_upper=str(v),relative_G_error_upper=str(2*e+e*e))


class Latitude(Nonlinear):
    def __init__(self,chart,model,J,blend,remove,scale,n):
        super().__init__(chart,model,J,blend,remove)
        self.scale=scale;self.order=n
        self.interior=np.flatnonzero(self.S[:,0]>0)
        ix=self.interior;S=self.S[ix];R=self.R[ix];C=self.cc[ix];G=self.G[ix]
        sr=np.sqrt(S[:,0]);s=unary(S,sr,.5/sr,-.25/sr**3)
        rho=self.ell*jd(s,R)
        c_over_r=self.m*jd(C,inverse(R))
        lam2=jd(power(S,self.m-1),jd(c_over_r,c_over_r))
        multiplier=self.m/(2*self.ell)*jd(G,power(s,self.m))
        tables={}
        def accumulate(freq,degree,val):
            block=tables.setdefault(freq,{})
            if degree in block:block[degree]+=val
            else:block[degree]=val.copy()
        for j,k,coef in coefficients(n):
            q=1+2*k*self.m
            rad=float(coef)*jd(rho,power(lam2,j))
            accumulate(q,2*j,rad/q)
            for f in (q+self.m,q-self.m):
                accumulate(f,2*j+1,jd(rad,multiplier)/f)
        self.coefficients=tables

    def correction(self,h,w,theta_h):
        if h==0:return np.zeros_like(w),np.zeros_like(w)
        ix=self.interior;v=w[ix];a=np.empty_like(v.real)
        a[:,0]=np.angle(v[:,0]);d=v[:,1:3]/v[:,:1];a[:,1:3]=d.imag
        a[:,3:]=(v[:,3:]/v[:,:1]-np.column_stack((d[:,0]**2,d[:,0]*d[:,1],d[:,1]**2))).imag
        delta=np.zeros_like(w);rate=np.zeros_like(w);theta_h=theta_h[ix]
        for k,poly in self.coefficients.items():
            phase=expi(a,k)
            coefficient=sum(h**n*c for n,c in poly.items())
            derivative=sum(n*h**(n-1)*c for n,c in poly.items())
            part=jd(coefficient,phase)
            delta[ix]+=part;rate[ix]+=jd(derivative,phase)+1j*k*jd(part,theta_h)
        return delta,rate

    def calculated(self,load):
        m=self.m;ell=self.ell;t=load/ell
        g=self.G;C=self.cc;one=self.one;Z=self.Zm;rad=np.abs(t*g[:,0]*Z[:,0]);lo=-rad;hi=rad
        if np.max(m*rad)>=1:raise ValueError('nonlinear angular clock is not positive at all sampled labels')
        for _ in range(52):
            mid=(lo+hi)/2;r=mid+t*g[:,0]*np.imag(Z[:,0]*np.exp(1j*m*mid))
            hi=np.where(r>=0,mid,hi);lo=np.where(r<0,mid,lo)
        d=np.zeros_like(one);d[:,0]=(lo+hi)/2
        def inverse_residual():
            ww=jd(Z,expi(d,m));return d+t*jd(g,ww.imag)
        den=1+t*m*g[:,0]*np.real(Z[:,0]*np.exp(1j*m*d[:,0]))
        d[:,1:3]=-inverse_residual()[:,1:3]/den[:,None];d[:,3:]=-inverse_residual()[:,3:]/den[:,None]
        w=jd(self.zeta,expi(d));wm=power(w,m);w2m=jd(wm,wm);wplus=jd(wm,w);wminus=jd(self.S,power(w,m-1).conj())
        dt=-jd(jd(g,wm.imag),inverse(one+t*m*jd(g,wm.real)))
        Y=jd(self.R,w)+t*m/2*jd(self.RG,wplus/(m+1)+wminus/(1-m))
        Yt=1j*jd(jd(self.R,w),dt)+(m/2)*jd(self.RG,wplus/(m+1)+wminus/(1-m))
        Yt+=.5j*t*m*jd(jd(self.RG,dt),wplus+wminus)
        quad=-self.J/2+(m/4)*jd(self.GC,w2m.real-self.Sm)
        H=t*jd(C,wm.real)+t*t*quad
        Ht=jd(C,wm.real)-t*m*jd(jd(C,wm.imag),dt)+2*t*quad-t*t*m*m/2*jd(jd(self.GC,w2m.imag),dt)
        F=np.stack((ell*Y.real,ell*Y.imag,self.z+ell**2*H),axis=-1)
        Ft=np.stack((Yt.real,Yt.imag,ell*Ht),axis=-1)
        excess=F-self.X-load*self.C.V;slope=Ft-self.C.V
        if self.remove:excess-=load**2*self.second;slope-=2*load*self.second
        delta,change=self.correction(load,w,dt/ell)
        D=np.stack((delta.real,delta.imag,np.zeros_like(H)),axis=-1)
        Vd=np.stack((change.real,change.imag,np.zeros_like(H)),axis=-1)
        return excess,slope,H,F,float(np.max(abs(inverse_residual()[:,0]))),D,Vd

    def six(self,q):
        h=float(q[0]);ex,dv,_,_,_,D,Vd=self.fields(h)
        self.V=self.C.V+self.blend*dv+self.scale*Vd
        return self.X+h*self.C.V+self.blend*ex+self.scale*D+self.P@q[1:].reshape(-1,3)

    def diagnostic(self,h):
        _,_,_,F,res,D,_=self.fields(h)
        def rows(six):
            T=self.L@six[:,1:3]
            err=T@T.swapaxes(1,2)-np.eye(2)
            return float(np.max(np.linalg.norm(err,ord=2,axis=(1,2))))
        n=self.labels;az=np.column_stack((-n[:,1],n[:,0],np.zeros(len(n))))
        u=np.eye(3)[np.argmin(abs(n),axis=1)];u-=n*(n*u).sum(axis=1)[:,None];u/=np.linalg.norm(u,axis=1)[:,None]
        vec=np.column_stack(((az*u).sum(axis=1),(az*np.cross(n,u)).sum(axis=1)))
        xy=np.einsum('na,nad->nd',vec,(F+D)[:,1:3])
        base=np.einsum('na,nad->nd',vec,self.X[:,1:3])
        ix=self.interior
        rel=(xy[ix]**2).sum(axis=1)/(base[ix]**2).sum(axis=1)-1
        return dict(load=h,relative_G_peak_for_pure_corrected_curve=float(np.max(abs(rel))),
                    original_pure_gram=rows(F),corrected_pure_gram=rows(F+D),
                    inverse_residual=res,polar_correction_six_peak=float(np.max(abs(D[np.abs(n[:,2])==1]))))
