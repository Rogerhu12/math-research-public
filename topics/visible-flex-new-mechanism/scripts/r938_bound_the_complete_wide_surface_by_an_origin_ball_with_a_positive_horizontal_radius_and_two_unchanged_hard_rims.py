"""Keep one Cartesian wide height graph inside a prescribed origin ball while changing its shape."""

import numpy as np
from scipy.interpolate import BSpline
from r938_vary_the_true_cartesian_wide_surface_at_the_two_fan_labels_and_their_frozen_rotational_metric import paired

def constant(v):
    v=np.asarray(v)
    return np.stack((v,*(np.zeros_like(v) for _ in range(5))))

def product(a,b):
    v,x,u,xx,xu,uu=a;w,y,t,yy,yt,tt=b
    return np.stack((v*w,x*w+v*y,u*w+v*t,xx*w+2*x*y+v*yy,
                     xu*w+x*t+u*y+v*yt,uu*w+2*u*t+v*tt))

def function(a,v,p,q):
    t,x,u,xx,xu,uu=a
    return np.stack((v,p*x,p*u,p*xx+q*x*x,p*xu+q*x*u,p*uu+q*u*u))

def inverse(a):
    r=1/a[0]
    return function(a,r,-r*r,2*r**3)

def roof(z,limit):
    g=limit**2-z[0]**2
    if np.min(g)<=0:raise ValueError('The source height exceeds the requested ball')
    c=np.sqrt(g)
    return function(z,c,-z[0]/c,-limit**2/c**3)

def positive(a,width):
    y=product(a,inverse(width));t=y[0];s=np.clip(t,-1.,1.)
    h=np.where(t>=1,t,(1+s)**3*(3-s)/16)
    dh=np.where(t>=1,1.,(1+s)**2*(2-s)/4)
    ddh=.75*(1-s*s)
    return product(width,function(y,h,dh,ddh))

def cylindrical(f,phi):
    er=np.stack((np.cos(phi),np.sin(phi),np.zeros_like(phi)),axis=-1)
    et=np.stack((-er[:,1],er[:,0],er[:,2]),axis=-1)
    r=np.einsum('fni,ni->fn',f,er)
    r[2]+=np.einsum('ni,ni->n',f[0],et)
    r[4]+=np.einsum('ni,ni->n',f[1],et)
    r[5]+=2*np.einsum('ni,ni->n',f[2],et)-r[0]
    return r,f[:,:,2],er,et

def cartesian(r,er,et):
    # The two angular derivatives act also on the horizontal unit vector.
    X=r[...,None]*er
    X[...,2,:,:]+=r[...,0,:,None]*et
    X[...,4,:,:]+=r[...,1,:,None]*et
    X[...,5,:,:]+=2*r[...,2,:,None]*et-r[...,0,:,None]*er
    return X

class Controls:
    def __init__(self,knots,degree):
        self.knots=np.asarray(knots)
        t=np.r_[[knots[0]]*5,knots,[knots[-1]]*5];n=len(t)-6
        self.B=BSpline(t,np.eye(n)[:,3:-3],5,extrapolate=False)
        self.angular=BSpline(np.r_[np.zeros(degree+1),np.ones(degree+1)],np.eye(degree+1),degree)
        self.size=(n-6)*(degree+1)
    def columns(self,x,phi):
        b=[np.nan_to_num(self.B(x,nu=j)) for j in range(3)]
        v=(1-np.cos(2*phi))/2;vp=np.sin(2*phi);vpp=2*np.cos(2*phi)
        a=self.angular(v);d=self.angular(v,nu=1);dd=self.angular(v,nu=2)
        g=[a,d*vp[:,None],dd*vp[:,None]**2+d*vpp[:,None]]
        return np.stack([np.einsum('ni,nj->ijn',b[i],g[j]).reshape(self.size,-1)
                         for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],axis=1)

class Shape:
    def __init__(self,world,controls,spec):
        self.world=world;self.controls=controls
        self.cap,self.seed_cap,self.width0,self.width1=spec
        if not 0<self.seed_cap<self.cap or min(self.width0,self.width1)<=0:raise ValueError('Invalid bounding balls')
    def base(self,f,x,phi):
        r,z,er,et=cylindrical(f,phi);one=constant(np.ones_like(x))
        t=constant(x);t[1]=1.
        w=4*product(t,one-t);width=self.width0*one+self.width1*product(w,w)
        lo=.24*one;raw=lo+positive(r-lo,.047*one)
        lim=roof(z,self.seed_cap);src=lim-positive(lim-raw,width)
        if min(src[0])<=0:raise ValueError('The lower and upper radial bounds crossed')
        c=roof(z,self.cap);gain=product(src,one-product(src,inverse(c)))
        return src,gain,z,er,et
    def prepare(self,x,phi,table=None):
        x,phi=np.broadcast_arrays(x,phi);x=x.ravel();phi=phi.ravel()
        f=table.field(x,phi) if table is not None else paired(self.world,x,phi)
        return self.base(f,x,phi),self.controls.columns(x,phi)
    def apply(self,data,p,columns=False):
        src,gain,z,er,et=data[0];V=data[1]
        if np.max(abs(p))>=1:raise ValueError('A spatial Bernstein control left the open allowed interval')
        delta=np.tensordot(p,V,axes=1);r=src+product(gain,delta);X=cartesian(r,er,et);X[:,:,2]=z
        if columns:
            var=np.moveaxis(product(gain[:,None,:],np.moveaxis(V,1,0)),0,1)
            return X,cartesian(var,er,et)
        return X
    def field(self,x,phi,p,table=None):
        return self.apply(self.prepare(x,phi,table),p)

def hard_bounds(left,cap,lo,hi,recipes):
    """Bound the finite Fourier lower rim and the analytic upper spindle before choosing a body."""
    from flint import arb,acb,ctx
    from fractions import Fraction
    ctx.prec=112
    def ar(x):
        v=Fraction.from_float(float(x));return arb(v.numerator)/arb(v.denominator)
    def largest(a,b):
        if a>b:return a
        if b>a:return b
        return (a+b+abs(a-b))/2
    S,H,cut,h,axis,L=cap;S,H,cut,h,L=map(ar,(S,H,cut,h,L))
    upper=cut+L*(1-ar(hi))/S+arb('1e-12')
    if not (upper<arb('.60') and h>arb('.92') and h<=1 and H>=S):raise ValueError('Upper rim left the circular comparison range')
    y=upper.sin();eps=S*((1-h)*(1+(1+(upper/h)**2).sqrt())+(1-h*h)*y**3/(6*(1-y*y)))
    # The round cap lies in B(H), and at its rim the horizontal length is S*sin(upper).
    top_norm=H+eps;top_horizontal=S*cut.sin()-eps
    C=np.asarray(left.coefficients(np.array([lo]))[0][0]);n=min(45,len(C));N=256
    data=[[acb(ar(v.real),ar(v.imag)) for v in row] for row in C]
    tail=sum((sum(abs(q) for q in row) for row in data[n:]),arb(0))
    sec=sum((int(k)**2*sum(abs(q) for q in row) for k,row in enumerate(data[:n])),arb(0))
    first=sum((int(k)*sum(abs(q) for q in row[:2]) for k,row in enumerate(data[:n])),arb(0))
    pi=arb.pi();delta=2*pi/N;upper_norm=arb(0);upper_z=arb(0);lower_xy=arb(10)
    for j in range(N):
        theta=delta*j;w=acb(theta.cos(),theta.sin());power=acb(1);a=[arb(0),arb(0),arb(0)]
        for row in data[:n]:
            a=[v+(power*q).real for v,q in zip(a,row)];power*=w
        val=sum(v*v for v in a).sqrt();xy=(a[0]**2+a[1]**2).sqrt()
        upper_norm=largest(upper_norm,val);upper_z=largest(upper_z,abs(a[2]));lower_xy=-largest(-lower_xy,-xy)
    err=sec*delta**2/8+tail;upper_norm+=err;upper_z+=err;lower_xy-=first*delta/2+tail
    fixed=[]
    for B,Bs,w0,w1 in recipes:
        capmin=(ar(Bs)**2-H**2).sqrt()
        low=(-largest(-ar(.24),-capmin))-arb(3)/16*(ar(w0)+ar(w1))
        gap=ar(Bs)-largest(top_norm,upper_norm)-ar(w0)
        fixed.append(dict(positive_lower=str(low),hard_upper_identity_margin=str(gap),
                passed=bool(low>0 and gap>0 and lower_xy>ar(.24)+ar(.047) and top_horizontal>ar(.24)+ar(.047) and upper_z<H)))
    return dict(lower_rim_norm=str(upper_norm),lower_rim_abs_z=str(upper_z),lower_rim_horizontal_floor=str(lower_xy),
                upper_disk_norm=str(top_norm),upper_rim_horizontal_floor=str(top_horizontal),round_comparison_error=str(eps),recipes=fixed)
