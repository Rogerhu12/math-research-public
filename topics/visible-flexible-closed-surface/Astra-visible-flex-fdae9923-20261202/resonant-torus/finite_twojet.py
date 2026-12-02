"""Actual closed C2 position fields at nonzero amplitude from two angular orders."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import make_interp_spline
from second_shoot import shoot
from hashlib import sha256
p,g=.17,.1
c,d,k=-.5014824793677607,.7931279734076653,.06410821791077513
m=3
H=.061

def meridian(y):
    def integrands(v):
        left=v<=.5
        angle=np.where(left,2*np.pi*v,np.pi*(2*v-1))
        f=np.where(left,c,d); coef=np.where(left,k,0.)
        s,t=np.sin(angle),np.cos(angle)
        ph=np.pi*v*v*(3-2*v)+f*s**3+coef*s**3*t
        ph1=6*np.pi*v*(1-v)+6*np.pi*f*s**2*t+2*np.pi*coef*(3*s**2*t*t-s**4)
        ell=1+g*(np.hypot(ph1,.5)-4)
        return ell*np.sin(ph),ell*np.cos(ph)
    n,w=leggauss(64)
    z=np.asarray(y);r=np.full_like(z,p);h=np.full_like(z,H)
    for lo,hi in [(0,.5),(.5,1)]:
        span=np.clip(z-lo,0,hi-lo)[:,None]
        tx=lo+span*(1+n)/2
        dr,dh=integrands(tx)
        r+=span[:,0]*(dr@w)/2;h+=span[:,0]*(dh@w)/2
    dr,dh=integrands(z)
    return r,h,dr,dh

def splines(span_count):
    y=np.linspace(0,1,span_count+1)
    A,h,r,a,j=shoot(m,p,g,c,d,k,2e-7,4e-12,points=y)
    C=-((m-1/m)**2*A**2+m*m*h**2)/(4*r)
    # Each endpoint cylinder is constant along z. Heights and all meridian two-jets
    # below are imposed exactly in the finite interpolation problem.
    h[[0,-1]]=0.;j[[0,-1]]=0.
    values=np.column_stack([A,-A/m,h,a,(-a-C)/(2*m),j])
    zero=np.zeros(6)
    sp=make_interp_spline(y,values,k=5,bc_type=([(1,zero),(2,zero)],[(1,zero),(2,zero)]))
    # Repeated controls give literal zero first/second endpoint derivatives even
    # when the numerical interpolation solve left last-bit differences.
    sp.c[:3]=values[0]
    sp.c[-3:]=values[-1]
    return sp

def metrics(sp,y,u,amp,ref=None):
    r,z,ry,zy=meridian(y)
    r,z,ry,zy=[x[:,None] for x in (r,z,ry,zy)]
    co=np.cos(m*u);si=np.sin(m*u);co2=np.cos(2*m*u);si2=np.sin(2*m*u)
    def terms(arr):
        A,B,h,a,b,j=arr.T
        A,B,h,a,b,j=[x[:,None] for x in (A,B,h,a,b,j)]
        return np.stack([amp*A*co+amp**2*a*co2,amp*B*si+amp**2*b*si2,amp*h*co+amp**2*j*co2],axis=-1)
    f=sp(y);X=terms(f);V=terms(sp(y,nu=1))
    X[:,:,0]+=r;X[:,:,2]+=z
    V[:,:,0]+=ry;V[:,:,2]+=zy
    A,B,h,a,b,j=[x[:,None] for x in f.T]
    W=np.stack([-amp*m*A*si-amp**2*2*m*a*si2-X[:,:,1],
                amp*m*B*co+amp**2*2*m*b*co2+X[:,:,0],
                -amp*m*h*si-amp**2*2*m*j*si2],axis=-1)
    E=(V*V).sum(-1);F=(V*W).sum(-1);G=(W*W).sum(-1)
    if ref is None: E0,G0=E.mean(1)[:,None],G.mean(1)[:,None]
    else:E0,G0=ref
    e=E/E0-1;f=F/np.sqrt(E0*G0);gg=G/G0-1
    norm=abs(e+gg)/2+np.hypot((e-gg)/2,f)
    return float(np.max(norm)),2*np.max(np.linalg.norm(X,axis=-1)),(E0,G0)

if __name__=='__main__':
    y=(np.arange(733)+.37)/733
    u=2*np.pi*(np.arange(191)+.278)/191
    for n in [64,128,256]:
        sp=splines(n)
        print('spans',n,'coeffSHA',sha256(sp.c.astype('<f8').tobytes()).hexdigest())
        for amp in [.0001,.00025,.00045,.0006,.0008]:
            v,D,_=metrics(sp,y,u,amp)
            print('q',amp,'angular Gram',v,'sampled 2 norm',D,'triplet delta lower',abs(2*amp*sp(1.)[0]),flush=True)
