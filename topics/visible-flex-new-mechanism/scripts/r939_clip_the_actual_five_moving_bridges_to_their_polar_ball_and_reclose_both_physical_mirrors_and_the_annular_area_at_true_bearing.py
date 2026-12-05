"""A compact smooth polar-gauge maximum and two mirror freedom directions at actual outer height."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
from numpy.polynomial import Polynomial
from r938_construct_one_complete_positive_radius_height_graph_between_the_true_nonround_polar_disk_and_larger_shoulder import Jet

PER=2*np.pi
# These radial polynomials, extended by zero, have continuous first and second derivatives.
P=Polynomial([0,1]);Q=1-P;BB=64*P**3*Q**3
MODES=[BB*(2*P-1)**j for j in range(4)]

def bump(z,lo,hi,co):
    length=hi-lo;u=(z-lo)/length;inside=(u>0)&(u<1)
    f=sum((float(v)*q for v,q in zip(co,MODES)),Polynomial([0.]))
    x=np.clip(u,0,1)
    return np.stack([np.where(inside,f.deriv(k)(x)/length**k,0.) for k in range(3)])

def mirror_change(z,normal,lo,hi,coeff):
    c=np.cos(2*normal);s=np.sin(2*normal)
    d,e=bump(z,lo,hi,coeff[0]),bump(z,lo,hi,coeff[1])
    a=(d+e)/2;b=(d-e)/2
    return np.stack((a[0]+b[0]*c,a[1]+b[1]*c,a[2]+b[2]*c,-2*b[0]*s,-2*b[1]*s,a[0]-3*b[0]*c))

def six(H,z,angle):
    h,p,k,hp,b,rho=H
    if min(np.min(h),np.min(rho))<=0:raise ValueError('Unordered horizontal support')
    beta=angle+np.arctan2(hp,h);R=np.hypot(h,hp);s=R/h
    lz=p/h;lu=hp/h;v=b/h-p*hp/h**2
    logR=Jet(np.log(R),lz,lu,k/h-lz**2-h/rho*v**2,h/rho*v*s**2,s**2-h/rho*s**4)
    return logR.exp(),beta,h*rho/R**2

def gauge(a,b,width):
    u=(b-a)/(b+a);d=u.a[0];s=np.clip(d/width,-1.,1.)
    F=.5+15/16*(s-2*s**3/3+s**5/5)
    G=np.where(d>=width,d,np.where(d<=-width,0.,d*F+width*(5/32)*(1-s*s)**3))
    return a+(a+b)*u.chain(G,F,15/(16*width)*(1-s*s)**2)

def window(z,lo,hi):
    x=(z-lo)/(hi-lo)
    def ramp(t):
        v=np.clip(t.a[0],0.,1.);q=v**3*(10+v*(-15+6*v))
        return t.chain(q,30*v*v*(1-v)**2,60*v*(1-v)*(1-2*v))
    return ramp((x-.009)/.36)*ramp((.991-x)/.36)

def clamp(R,z,H,lo,hi,level):
    shrink,width=level[:2]
    if len(level)>2:H+=level[2]
    # Caller treats the two polar points directly; all bridge chart points have |z|<H.
    if (np.abs(z.a[0])>=H).any():raise ValueError('Point outside the open ball-height interval')
    rr=R*(1-shrink*window(z,lo,hi))
    return gauge(rr.power(-1),(H*H-z*z).power(-.5),width).power(-1)

def physical(H,z,angle,p,level):
    R,beta,angular=six(H,z,angle)
    V=clamp(R,Jet(z,1.),p.raw.right.H,p.lo,p.hi,level)
    h,d,e,k,b,v=V.a
    co=np.cos(beta);si=np.sin(beta);n=np.c_[co,si,0*co];t=np.c_[-si,co,0*co]
    X=h[:,None]*n;X[:,2]=z
    T=np.stack((d[:,None]*n,e[:,None]*n+h[:,None]*t),axis=1);T[:,0,2]=1.
    acc=np.stack((k[:,None]*n,b[:,None]*n+d[:,None]*t,(v-h)[:,None]*n+2*e[:,None]*t),axis=1)
    N=np.cross(T[:,1],T[:,0]);den=np.linalg.norm(N,axis=1);N/=den[:,None]
    II=-np.einsum('nik,nk->ni',acc,N)
    idx=[0,1,1,2];inv=np.linalg.inv(np.linalg.cholesky(T@T.transpose(0,2,1)))
    ev=np.linalg.eigvalsh(inv@II[:,idx].reshape(-1,2,2)@inv.transpose(0,2,1))
    return dict(X=X,N=N,K=ev,T=T,R=h,Rz=d,horizontal=h*h+2*e*e-h*v,area=den*angular,raw_radius=R.a[0])

def direction(w,z,phi,D):
    # Multiply the two tensor factors before assembling the angle modes, without a points-by-all-controls array.
    L=w.p.hi-w.p.lo;x=(z-w.p.lo)/L;inside=(x>0)&(x<1)
    m=w.fq[None,:];c=np.cos(phi[:,None]*m);s=np.sin(phi[:,None]*m)
    g=np.sin(2*phi)[:,None]**2;gp=2*np.sin(4*phi)[:,None];gpp=8*np.cos(4*phi)[:,None]
    modes=[g*c,gp*c-g*m*s,(g+gpp-g*m*m)*c-2*gp*m*s]
    cols=[(w.rad(np.clip(x,0,1),nu=i)[:,w.ids]/L**i)@D for i in range(3)]
    return np.stack([np.einsum('ij,ij->i',cols[i],modes[j])*inside for i,j in ((0,0),(1,0),(2,0),(0,1),(1,1),(0,2))])

def breaks(w,order):
    p=w.p;g,wt=leggauss(order)
    t=np.r_[0.,.009,.18,.36,.369,.631,.72,.982,.991,1.]
    q=np.unique(np.clip(np.r_[w.raw_breaks,w.z,p.lo,p.hi,p.lo+(p.hi-p.lo)*np.r_[w.inner.knots,t],
       p.lo+w.width*np.array([0,.18,.4,.72,1]),p.hi-w.width*np.array([0,.18,.4,.72,1]),
       p.lo+np.r_[w.inner.d,1.5*w.inner.d,2*w.inner.d,2*w.inner.d+w.inner.fade],
       p.hi-np.r_[w.inner.d,1.5*w.inner.d,2*w.inner.d,2*w.inner.d+w.inner.fade]],p.lo,p.hi))
    return (q[:-1,None]+np.diff(q)[:,None]*(g+1)/2).ravel(),(np.diff(q)[:,None]*wt/2).ravel()

def two_mirrors(w,level,order=10):
    p=w.p;z,wt=breaks(w,order);c=np.zeros((2,4));rows=[]
    for j in (0,1):
        angle=np.full(len(z),j*np.pi/2);h=w.support(z,angle)
        reference=wt@np.hypot(1.,h[1])
        def length(aa):
            hh=h+mirror_change(z,angle,p.lo,p.hi,aa)
            rr=clamp(Jet(hh[0],hh[1],0.,hh[2]),Jet(z,1.),p.raw.right.H,p.lo,p.hi,level)
            return wt@np.hypot(1.,rr.a[1])
        residual=length(c)-reference
        dv=[]
        for k in range(4):
            step=np.zeros_like(c);step[j,k]=.0001
            dv.append((length(c+step)-length(c-step))/.0002)
        vec=np.array(dv)/(1+np.arange(4))**2
        vec/=max(np.linalg.norm(vec),1e-15)
        one=np.zeros_like(c);one[j]=vec
        def f(x):return length(c+x*one)-reference
        pts=np.linspace(-.22,.22,45);values=[f(q) for q in pts]
        roots=[float(a) for a,fa in zip(pts,values) if abs(fa)<7e-14]
        roots.extend(brentq(f,a,b,xtol=1e-14) for a,b,fa,fb in zip(pts,pts[1:],values,values[1:]) if fa*fb<0)
        if not roots:raise ValueError(f'No mirror root for axis {j}, range {min(values),max(values)}')
        r=min(roots,key=abs);c+=r*one
        rows.append(dict(original=reference,raw_residual=residual,amplitude=r,residual=length(c)-reference))
    return c,rows

def area_density(H,z,p,level):
    # This abscissa is the OLD section normal angle. Convert to bearing before integrating the new actual radius.
    h,pz,_,y,_,rho=H;R=np.hypot(h,y);jac=h*rho/R**2
    if min(h.min(),jac.min())<=0:raise ValueError('Nonpositive section while integrating area')
    zh=Jet(z,1.);rp=R*pz/h;ru=R*y/h
    V=clamp(Jet(R,rp,ru),zh,p.raw.right.H,p.lo,p.hi,level).a
    return np.hypot(V[0]*np.hypot(1.,V[1]),V[2])*jac

class AreaRule:
    def __init__(self,w,D,c,level,n,order,hard_area,quadrant=True):
        self.w=w;self.level=level;p=w.p;z,wt=breaks(w,order)
        if quadrant:u=np.pi/2*(np.arange(n)+.5)/n
        else:u=PER*(np.arange(n)+.319)/n
        g,v=leggauss(order);hard_u=PER*(np.arange(4*n)+.5)/(4*n) if quadrant else u
        self.hard=sum(hard_area(p,hard_u,((g+1)/2,v/2))[:2]);self.n=n
        self.z=np.repeat(z,n);self.wt=np.repeat(wt*PER/n,n);self.blocks=[]
        for i in range(0,len(self.z),1800):
            sel=slice(i,i+1800);zz=self.z[sel];aa=u[np.arange(i,min(i+1800,len(self.z)))%n]
            h=w.support(zz,aa)+mirror_change(zz,aa,p.lo,p.hi,c)
            delta=direction(w,zz,aa,D)
            self.blocks.append((sel,h[[0,1,3,5]],delta[[0,1,3,5]]))
    def value(self,s):
        tot=self.hard;p=self.w.p
        for sel,H,D in self.blocks:
            h,pz,y,rho=H+s*D
            val=area_density((h,pz,0,y,0,rho),self.z[sel],p,self.level)
            tot+=self.wt[sel]@val
        return float(tot)
    def root(self,target):
        f=lambda c:self.value(c)-target
        f0=f(0.);f1=f(.002);d=(f1-f0)/.002
        if abs(d)<1e-8:raise ValueError('Area response is flat')
        guess=-f0/d;end=np.sign(guess)*max(.004,1.2*abs(guess))
        for _ in range(9):
            if abs(end)>.75:break
            if f0*f(end)<=0:return brentq(f,min(0,end),max(0,end),xtol=6e-13)
            end*=1.7
        raise ValueError(f'Area target has no feasible local bracket, residual {f0}, derivative {d}')
