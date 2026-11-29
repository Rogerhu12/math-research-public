"""Cartesian two-jets for the two exact ruled cores and a genuinely closed rounded pair of lips."""
import numpy as np
from numpy.polynomial.legendre import leggauss

XX,WW=leggauss(8)
XG=(XX+1)/2;WG=WW/2


class Jet:
    __array_priority__=1000
    def __init__(self,v,x=0.,p=0.,xx=0.,xp=0.,pp=0.):
        self.a=tuple(np.broadcast_arrays(*map(np.asarray,(v,x,p,xx,xp,pp))))
    def __add__(self,b):
        b=asjet(b);return Jet(*[a+c for a,c in zip(self.a,b.a)])
    __radd__=__add__
    def __neg__(self):return Jet(*[-q for q in self.a])
    def __sub__(self,b):return self+(-asjet(b))
    def __rsub__(self,b):return asjet(b)+(-self)
    def __mul__(self,b):
        v,x,p,xx,xp,pp=self.a;w,y,q,yy,yq,qq=asjet(b).a
        return Jet(v*w,x*w+v*y,p*w+v*q,xx*w+2*x*y+v*yy,
                xp*w+x*q+p*y+v*yq,pp*w+2*p*q+v*qq)
    __rmul__=__mul__
    def __truediv__(self,b):
        if isinstance(b,Jet):return self*b.unary(lambda z:1/z,lambda z:-1/z**2,lambda z:2/z**3)
        return self*(1./b)
    def __rtruediv__(self,b):return asjet(b)/self
    def __pow__(self,n):
        if n==0:return Jet(1.)
        if n==1:return self
        return self.unary(lambda z:z**n,lambda z:n*z**(n-1),lambda z:n*(n-1)*z**(n-2))
    def unary(self,f,fp,fpp):
        v,x,p,xx,xp,pp=self.a;d=fp(v);dd=fpp(v)
        return Jet(f(v),d*x,d*p,d*xx+dd*x*x,d*xp+dd*x*p,d*pp+dd*p*p)
    def sqrt(self):return self.unary(np.sqrt,lambda z:.5/np.sqrt(z),lambda z:-.25/z**1.5)
    def atan(self):return self.unary(np.arctan,lambda z:1/(1+z*z),lambda z:-2*z/(1+z*z)**2)
    def sin(self):return self.unary(np.sin,np.cos,lambda v:-np.sin(v))
    def cos(self):return self.unary(np.cos,lambda v:-np.sin(v),lambda v:-np.cos(v))


def asjet(q):
    return q if isinstance(q,Jet) else Jet(q)


def choose(mask,a,b):
    a=asjet(a);b=asjet(b)
    return Jet(*[np.where(mask,x,y) for x,y in zip(a.a,b.a)])


def clip(a,lo,hi):
    return choose(a.a[0]<lo,lo,choose(a.a[0]>hi,hi,a))


def H(z):return z**4*(2.5-3*z+z*z)


def ramp(t,d=.04):
    z=clip(t,0.,1.);l=z/d;r=(1-z)/d
    return choose(z.a[0]<d,d*H(l),choose(z.a[0]>1-d,1-d-d*H(r),z-.5*d))/(1-d)


def transform(y,b,edge):
    # Integral of the curvature envelope: linear onset at the true core seam,
    # quintic soft landing into the vertical return. This leaves a nonzero
    # third normal jet jump only at the four material core/lip circles.
    d=edge;mu=1-5*d/6
    left=y/d;right=(1-y)/d
    primitive=choose(y.a[0]<d,d*(left**2-left**3/3),
                 choose(y.a[0]>1-d,mu-d*H(right),y-d/3))
    return b-(np.pi/2+b)*(primitive/mu)


def arc(t,b,edge):
    x=Jet(0.);z=Jet(0.)
    for lo,hi in ((0.,edge),(edge,1-edge),(1-edge,1.)):
        width=clip(t-lo,0.,hi-lo)
        for g,w in zip(XG,WG):
            angle=transform(lo+g*width,b,edge)
            x=x+w*width*angle.cos();z=z+w*width*angle.sin()
    return x,z


def translated_curve(t,b,e,radius,height):
    # A compactly smoothed fixed-displacement circular-straight-circular turn.
    # Every material endpoint chord has length H independently of the phase.
    H=.40;delta=.012;eta=.005;marker=.00030
    p=b.cos();z=b.sin();dt=-e*H*z;dn=H*p-marker
    dx=dt;dy=dn-2*radius
    length=(dx*dx+dy*dy).sqrt()
    angle=np.pi/2-(dx/dy).atan();co=dx/length;si=dy/length
    total=2*delta+np.pi*radius+length
    ell=t+(total-1)*ramp(t)
    cuts=[Jet(np.zeros_like(t.a[0])-eta)]
    for k in (delta,delta+radius*angle,delta+radius*angle+length,delta+np.pi*radius+length):
        cuts.append(clip(k-ell,-eta,eta))
    cuts.append(Jet(np.zeros_like(t.a[0])+eta))
    X=Jet(0.);Y=Jet(0.)
    for i,(lo,hi) in enumerate(zip(cuts,cuts[1:])):
        width=hi-lo
        for g,wt in zip(XG,WG):
            v=lo+g*width;s=ell+v
            ker=wt*width*(1-(v/eta)**2)**4/(eta*(256/315))
            if i==0:a=s;n=0.
            elif i==1:
                w=(s-delta)/radius;a=delta+radius*w.sin();n=radius*(1-w.cos())
            elif i==2:
                w=s-delta-radius*angle;a=delta+radius*si+w*co;n=radius*(1-co)+w*si
            elif i==3:
                w=(s-delta-length)/radius;a=delta+length*co+radius*w.sin();n=length*si+radius*(1-w.cos())
            else:a=delta+dt-(s-delta-np.pi*radius-length);n=dn
            X=X+ker*a;Y=Y+ker*n
    Y=Y+marker*t**3*(10+t*(-15+6*t))
    return e*X*p+Y*z,e*X*z-Y*p


class Guide:
    def __init__(self,donor,radius=.142,height=.073,edge=.035,translated=False):
        self.donor=donor;self.radius=radius;self.height=height;self.edge=edge;self.translated=bool(translated)

    def native(self,piece,local,psi,alpha):
        local,psi=np.broadcast_arrays(np.asarray(local),np.asarray(psi));sh=local.shape
        local=local.ravel();psi=psi.ravel()
        uniq,restore=np.unique(psi,return_inverse=True)
        tau,tq,tqq,beta,bq,bqq,P,Pq,Pqq=(a[restore] for a in self.donor.values(uniq,alpha))
        u=Jet(local,1.);b=Jet(beta,p=bq,pp=bqq);lng=Jet(tau,p=tq,pp=tqq)
        Px=[Jet(P[:,j],p=Pq[:,j],pp=Pqq[:,j]) for j in range(3)]
        p=b.cos();z=b.sin();b0=self.height
        if piece in (0,2):
            s=1+u if piece==0 else 2-u
            xy=s*p;zz=b0+Px[2]+s*z
            if piece==2:zz=zz-.40 if self.translated else -zz
        else:
            e=1. if piece==1 else -1.;a=2. if piece==1 else 1.
            t=u if piece==1 else 1-u
            if self.translated:
                dr,dz=translated_curve(t,b,e,self.radius,self.height)
                xy=a*p+dr;zz=b0+Px[2]+a*z+dz
            else:
                angle=e*b;edge=self.edge
                la=self.radius*(np.pi/2+angle)/(1-5*edge/6)
                ax,az=arc(Jet(np.ones_like(local)),angle,edge)
                zi=b0+Px[2]+a*z;zv=zi+la*az
                total=2*(la+zv)
                if np.min(zv.a[0])<=0:raise ArithmeticError("negative real vertical lip clearance")
                ar=t+(total-1)*ramp(t)
                lower=ar.a[0]>.5*total.a[0];from_top=choose(lower,total-ar,ar)
                active=from_top.a[0]<la.a[0]
                xx,yy=arc(clip(from_top/la,0.,1.),angle,edge)
                disp=choose(active,la*xx,la*ax)
                topz=choose(active,zi+la*yy,zv-(from_top-la))
                xy=a*p+e*disp;zz=choose(lower,-topz,topz)
        fx=Px[0]+xy*lng.cos();fy=Px[1]+xy*lng.sin()
        jets=np.stack([np.stack(q.a,axis=-1) for q in (fx,fy,zz)],axis=-1)
        return jets.reshape(sh+(6,3))


def chart(guide,piece,local,psi,alpha):
    # Memory stays bounded even for terminal Cartesian grids.
    local,psi=np.broadcast_arrays(np.asarray(local),np.asarray(psi));sh=local.shape
    x=local.ravel();q=psi.ravel();out=[]
    for i in range(0,len(x),1536):
        out.append(guide.native(piece,x[i:i+1536],q[i:i+1536],alpha))
    return np.concatenate(out).reshape(sh+(6,3))
