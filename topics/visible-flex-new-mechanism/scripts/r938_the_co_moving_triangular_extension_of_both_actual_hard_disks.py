"""The full two-dimensional ambient triangular extension and its implicit two-jet on the actual initial sphere."""
import numpy as np
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import S,IS
from r938_an_earlier_physical_hinge_on_the_actual_initial_marked_disk import turn

def const(a):
    a=np.asarray(a,dtype=float);z=np.zeros(a.shape+(6,));z[...,0]=a;return z

def scalar(a,f,d,dd):
    y=a*d[...,None];y[...,0]=f
    y[...,3]+=dd*a[...,1]**2
    y[...,4]+=dd*a[...,1]*a[...,2]
    y[...,5]+=dd*a[...,2]**2
    return y

def times(a,b):
    y=a*b[...,0,None]+b*a[...,0,None];y[...,0]=a[...,0]*b[...,0]
    y[...,3]+=2*a[...,1]*b[...,1]
    y[...,4]+=a[...,1]*b[...,2]+a[...,2]*b[...,1]
    y[...,5]+=2*a[...,2]*b[...,2];return y

def ramp(a,integrated=False):
    x=a[...,0];v=np.clip(x,0.,1.);sp=30*v*v*(1-v)**2
    if integrated:return scalar(a,IS(x),S(x),sp)
    dd=60*v*(1-v)*(1-2*v)*((x>0)&(x<1))
    return scalar(a,S(x),sp,dd)

def hf(x,z,t):
    v=x[...,0]
    ((dx,dx1,dx2),(j,j1,j2)),theta,w,ww=turn(v,t)
    k=np.sin(theta);c=np.cos(theta)
    sin=scalar(x,k,c*w,c*ww-k*w*w)
    cos=scalar(x,c,-k*w,-k*ww-c*w*w)
    a=x+scalar(x,dx,dx1,dx2)+times(z+const(1.),sin)-const(.10*t)
    b=-const(1.)-scalar(x,j,j1,j2)+times(z+const(1.),cos)+const(.36*t)
    c=np.cos(.65*t);s=np.sin(.65*t)
    return c*a-s*b,s*a+c*b

def root(X,V,t):
    def parts(x):
        p=const(x);p[...,1]=1.
        z=const(V[...,0]);z[...,2]=1.
        return hf(p,z,t)[0]
    x=X[...,0].copy();lo=np.minimum(x-8.,-8.);hi=np.maximum(x+8.,8.)
    if np.any(parts(lo)[...,0]>X[...,0]) or np.any(parts(hi)[...,0]<X[...,0]):
        raise ValueError('triangular inverse does not bracket this attained material label')
    for _ in range(35):
        h=parts(x);r=h[...,0]-X[...,0]
        if h[...,1].min()<.45:raise ValueError('horizontal inverse lost its true positive branch')
        if np.max(abs(r))<2.e-14:break
        lo=np.where(r<0,x,lo);hi=np.where(r>0,x,hi)
        nx=x-r/h[...,1];x=np.where((nx>=lo)&(nx<=hi),nx,(lo+hi)/2)
    h=parts(x);res=np.max(abs(h[...,0]-X[...,0]))
    if res>2.e-12:raise ValueError('horizontal inverse residual '+str(res))
    out=const(x)
    for i in (1,2):out[...,i]=(X[...,i]-h[...,2]*V[...,i])/h[...,1]
    for k,i,j in ((3,1,1),(4,1,2),(5,2,2)):
        out[...,k]=(X[...,k]-h[...,2]*V[...,k]-h[...,3]*out[...,i]*out[...,j]-
                    h[...,4]*(out[...,i]*V[...,j]+out[...,j]*V[...,i])-h[...,5]*V[...,i]*V[...,j])/h[...,1]
    return out,float(res)

def ambient(F,t):
    if not t:return F.copy(),0.
    x,y,z=np.moveaxis(F,-1,0)
    g=-const(1.02)+.02*ramp((z+const(1.03))/.02,True)
    # Freeze the inverse slice above the true disk, avoiding the full height times alpha'' in the shoulder.
    # This monotone upper saturation equals z up to -.999 and has upper value -.998.
    g=g-.002*ramp((g+const(.999))/.002,True)
    w=const(1.)-ramp((z+const(.99))/.91)
    h,_=hf(x,g,t);X=x+times(w,h-x)
    u,err=root(X,g,t);_,f=hf(u,g,t)
    delta=f-g
    L=delta-.12*ramp((delta-const(.36))/.12,True)
    Z=z+times(w,L)
    c=np.cos(.65*t);s=np.sin(.65*t)
    return np.stack((c*X+s*Z+const(.10*t),y,-s*X+c*Z-const(.36*t)),axis=-1),err
