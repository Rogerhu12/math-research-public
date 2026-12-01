"""The global nonlinear horizontal forcing field with polar-safe inverse and its complete differentiated spatial jets."""
from fractions import Fraction as Q
from math import comb
import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.chebyshev import Chebyshev
from numpy.polynomial.legendre import Legendre
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import jd,unary
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import F,prange,basis,combine


def primitive(model):
    z=Chebyshev([0.,1.]);S=1-z*z;m=model['m'];A=Legendre(model['A']).convert(kind=Chebyshev)
    B=-(m+1)*z*A+S*A.deriv();return (S**(m-1)*B*B).integ(lbnd=0.)


def clock(model,bins):
    ell=F(model['aspect']);b=F(model['b']);m=model['m']
    A=combine(list(map(F,model['A'])),basis(len(model['A']),'L'));upper=Q(0);worst=None
    for i in range(bins):
        l=Q(2*i,bins)-1;r=l+Q(2,bins);v=0 if l*r<=0 else min(l*l,r*r)
        ra=prange(A,l,r);q=(m*m-1)**2*(1-v)**m*max(abs(ra.a),abs(ra.b))**2/(b+(1-b)*v)
        if q>upper:upper=q;worst=[str(l),str(r)]
    return dict(squared_clock_factor=str(upper),fixed_ell=str(ell),cells=bins,worst=worst)


def clock_margin(poly,bound):
    q=list(F(v[0]) for v in poly);n=len(q)-1
    bs=[sum(Q(comb(i,j),comb(n,j))*q[j] for j in range(i+1)) for i in range(n+1)]
    upper=max(map(abs,bs));s=upper**2*Q(bound['squared_clock_factor'])/Q(bound['fixed_ell'])**2
    return dict(complete=s<1,squared_clock_deviation_upper=str(s),bernstein_load_max=str(upper))


def power(x,n):
    one=np.zeros_like(x);one[:,0]=1
    for _ in range(n):one=jd(one,x)
    return one


def expi(d,k=1):
    v=np.exp(1j*k*d[:,0]);return unary(d,v,1j*k*v,-k*k*v)


def inverse(x):
    a=x[:,0];return unary(x,1/a,-1/a**2,2/a**3)


class Nonlinear:
    def __init__(self,chart,model,J,blend,remove_second):
        self.C=chart;self.X=chart.X;self.L=chart.L;self.P=chart.P;self.dim=chart.dim;self.V=chart.V
        self.labels=chart.labels;self.weights=chart.weights;self.m=m=model['m'];self.ell=model['aspect']
        self.blend=blend;self.remove=remove_second
        n=self.labels;u=np.eye(3)[np.argmin(abs(n),axis=1)];u-=n*(n*u).sum(axis=1)[:,None];u/=np.linalg.norm(u,axis=1)[:,None]
        x,y,z=np.stack((n,u,np.cross(n,u),-n,np.zeros_like(n),-n),axis=1).transpose(2,0,1)
        self.z=z;self.zeta=x+1j*y;one=np.zeros_like(z);one[:,0]=1;self.one=one
        b=model['b'];S=one-jd(z,z);self.S=S;U=one-(1-b)*S
        sr=np.sqrt(U[:,0]);self.R=unary(U,sr,.5/sr,-.25/sr**3);ir=inverse(self.R)
        def at(f):return unary(z,f(z[:,0]),f.deriv()(z[:,0]),f.deriv(2)(z[:,0]))
        A=Legendre(model['A']);az=at(A);v=m-1/m;self.G=-v*jd(az,ir)
        self.cc=(m*(m+1)*jd(jd(z,self.R),az)-jd(S,jd(self.R,at(A.deriv()))+(m*m-1)*(1-b)*jd(jd(z,ir),az)))/m**2
        self.Zm=power(self.zeta,m);self.J=at(J);self.GC=jd(self.G,self.cc);self.Sm=power(S,m)
        self.RG=jd(self.R,self.G);d1=-jd(self.G,self.Zm.imag);d2=-m*jd(jd(self.G,d1),self.Zm.real)
        h=jd(jd(self.R,self.zeta),1j*d2-.5*jd(d1,d1))
        h+=.5j*m*jd(jd(self.RG,d1),power(self.zeta,m+1)+jd(S,power(self.zeta,m-1).conj()))
        v2=-m*jd(jd(self.cc,d1),self.Zm.imag)-self.J/2+(m/4)*jd(self.GC,power(self.zeta,2*m).real-self.Sm)
        self.second=np.stack((h.real/self.ell,h.imag/self.ell,v2),axis=-1)
        self.cache={}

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
        return excess,slope,H,F,float(np.max(abs(inverse_residual()[:,0])))

    def fields(self,load):
        if load not in self.cache:
            if len(self.cache)>=18:self.cache.clear()
            self.cache[load]=self.calculated(load)
        return self.cache[load]

    def six(self,q):
        h=float(q[0]);ex,dv,_,_,_=self.fields(h);self.V=self.C.V+self.blend*dv
        return self.X+h*self.C.V+self.blend*ex+self.P@q[1:].reshape(-1,3)

    def diagnostic(self,h):
        ex,dv,H,F,res=self.fields(h);A=self.L@F[:,1:3];v=(self.L@H[:,1:3,None])[:,:,0]
        rank=self.ell**4*v[:,:,None]*v[:,None,:];actual=A@A.swapaxes(1,2)-np.eye(2)
        err=actual-rank
        return dict(load=h,rank_one_peak=float(np.max(np.linalg.norm(rank,ord=2,axis=(1,2)))),
                    actual_auxiliary_gram_peak=float(np.max(np.linalg.norm(actual,ord=2,axis=(1,2)))),
                    actual_binary_debit_beyond_rank_one=float(np.max(np.linalg.norm(err,ord=2,axis=(1,2)))),
                    bearing_root_residual=res,spatial_pole_jets=F[-2:].tolist())
