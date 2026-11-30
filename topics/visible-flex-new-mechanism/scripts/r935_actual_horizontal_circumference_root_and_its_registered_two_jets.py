"""Fit one horizontal spatial radius to a prescribed material circumference and invert the common positive angular speed."""
from fractions import Fraction
import numpy as np
from r935_cylindrical_radius_and_two_periodic_closure_equations import Table


def dot(x,y):
    return np.sum(x*y,axis=-1)


def norm(x):
    return np.linalg.norm(x,axis=-1)


def mean(x):
    return x.mean(axis=1,keepdims=True)


def axis(theta):
    return np.stack((np.cos(theta),np.sin(theta),np.zeros_like(theta)),axis=-1)


def columns(table,y,p):
    return np.stack([table.values(y,p,a,b) for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2),(2,1))],axis=-2)


def fft(x):
    return np.fft.rfft(x,axis=1)/x.shape[1]


def square_product(x,y):
    # Odd sections have a unique real Fourier interpolation. Padding beyond twice the degree avoids circular aliasing.
    n=2*x.shape[1]-1
    a=np.fft.irfft(n*fft(x),n=n,axis=1);b=np.fft.irfft(n*fft(y),n=n,axis=1)
    return fft(a*b)


def many(co,p,k=0):
    j=np.arange(co.shape[1])
    if np.all(p==p[:1]):
        w=np.exp(1j*p[0,:,None]*j)*(1j*j)**k*np.where(j>0,2.,1.)
        return (co@w.T).real
    w=np.exp(1j*p[:,:,None]*j)*(1j*j)**k*np.where(j>0,2.,1.)
    return np.einsum('ijk,ik->ij',w,co).real


def primitive(co,p):
    j=np.arange(1,co.shape[1])
    if np.all(p==p[:1]):
        w=(np.exp(1j*p[0,:,None]*j)-1)*(2/(1j*j))
        return (co[:,1:]@w.T).real
    w=(np.exp(1j*p[:,:,None]*j)-1)*(2/(1j*j))
    return np.einsum('ijk,ik->ij',w,co[:,1:]).real


def angular_lower_bound(h,density,den,delta,w):
    # Every complex coefficient here denotes two binary rationals. Compare the stored FFT convolution to the exact square.
    def integers(values):
        rows=[(float(v.real).as_integer_ratio(),float(v.imag).as_integer_ratio()) for v in values]
        d=max(z[1] for pair in rows for z in pair)
        return [(a*(d//b),c*(d//e)) for ((a,b),(c,e)) in rows],d
    f,df=integers(h);g,dg=integers(density)
    spec=[(a,-b) for a,b in reversed(f[1:])]+f
    re=[0]*(2*len(spec)-1);im=re.copy()
    for i,(a,b) in enumerate(spec):
        for j,(c,e) in enumerate(spec):
            re[i+j]+=a*c-b*e;im[i+j]+=a*e+b*c
    center=len(spec)-1
    dnum,dd=float(den).as_integer_ratio();enum,ed=float(delta).as_integer_ratio()
    common=max(dd*dg,df*df,ed);err=0
    for k,(a,b) in enumerate(g):
        r=dnum*a*(common//(dd*dg))-re[center+k]*(common//(df*df))
        if k==0:r-=enum*(common//ed)
        z=dnum*b*(common//(dd*dg))-im[center+k]*(common//(df*df))
        err+=(1 if k==0 else 2)*(abs(r)+abs(z))
    lower=(Fraction(enum,ed)-Fraction(err,common))/Fraction(dnum,dd)
    blend=Fraction.from_float(float(w))
    if blend<0:raise ValueError('negative angular blending coefficient')
    return 1-blend+blend*lower


def quintic_window(y,edges):
    def up(a,b):
        z=np.clip((y-a)/(b-a),0,1);v=z*(1-z)
        return z**3*(10+z*(-15+6*z)),30*v*v/(b-a),60*v*(1-2*z)/(b-a)**2
    a,b,c=up(*edges[:2]);u,v,w=up(*edges[2:])
    return tuple(t[:,None] for t in (a*(1-u),b*(1-u)-a*v,c*(1-u)-2*b*v-a*w))


class HorizontalCorrection:
    """A finite real Hermite/Fourier body, one increasing root per active latitude, and a single degree-one lift."""
    def __init__(self,y,p,D,Dy,Dyy,m,X,angle,window,delta,shift=None):
        self.X=X;self.y=y;self.p=p;self.D=D[:,None];self.m=m[:,None];self.delta=delta
        self.window=window;w,wy,wyy=window
        self.shift=tuple(np.zeros((len(y),1)) for _ in range(3)) if shift is None else shift
        self.P=np.broadcast_to(p,(len(y),len(p)))
        self.n=axis(p+angle)[None,:,:];self.t=axis(p+angle+np.pi/2)[None,:,:]
        if p.size%2!=1 or delta<=0:raise ValueError('the positive speed representation requires an odd grid and positive floor')
        n,t=self.n,self.t
        px=X[:,:,2];magnitude=mean(norm(px));bound=2*(self.D+magnitude+1)
        active=w[:,0]>0.
        def terms(a):
            v=px+a[:,:,None]*t;speed=norm(v)
            direction=np.divide(v,speed[:,:,None],out=np.zeros_like(v),where=speed[:,:,None]>0)
            return mean(speed),mean(dot(direction,t))
        l=-bound;r=bound
        for _ in range(53):
            a=(l+r)/2;_,df=terms(a);l=np.where(df<=0,a,l);r=np.where(df>0,a,r)
        minimum=(l+r)/2
        low,_=terms(minimum)
        missing=active&(low[:,0]>=D)
        if np.any(missing):
            i=np.flatnonzero(missing)[0];raise ValueError(f'circumference has no increasing horizontal root at y={y[i]}: {low[i,0]} >= {D[i]}')
        l=minimum;r=bound
        for _ in range(55):
            a=(l+r)/2;v,_=terms(a);l=np.where(v<self.D,a,l);r=np.where(v>=self.D,a,r)
        a=np.where(active[:,None],(l+r)/2,0.)
        q=px+a[:,:,None]*t;speed=norm(q)
        if not np.isfinite(speed).all() or speed.min()<=1.e-9:raise ValueError('vanishing actual longitude at the spatial length root')
        T=q/speed[:,:,None];fa=mean(dot(T,t))
        if np.any(fa[active]<=1.e-7):raise ValueError('positive root derivative lacks a numerical margin')
        fa=np.where(active[:,None],fa,1.)
        ay=np.where(active[:,None],(Dy[:,None]-mean(dot(T,X[:,:,4])))/fa,0.)
        qy=X[:,:,4]+ay[:,:,None]*t
        qyy=X[:,:,6]
        aty=(qy-dot(qy,T)[:,:,None]*T)/speed[:,:,None]
        ayy=np.where(active[:,None],(Dyy[:,None]-mean(dot(aty,qy)+dot(T,qyy)))/fa,0.)
        self.root=(a,ay,ayy,fa,T,aty,active)
        scale,first,second=w*a,wy*a+w*ay,wyy*a+2*wy*ay+w*ayy
        self.Y=X.copy()
        for idx,c,v in ((0,scale,n),(1,first,n),(2,scale,t),(3,second,n),(4,first,t),(5,-scale,n),(6,second,t)):
            self.Y[:,:,idx]+=c[:,:,None]*v
        q=self.Y[:,:,2];qy=self.Y[:,:,4];qyy=self.Y[:,:,6]
        sp=norm(q)
        if sp.min()<=1.e-9 or not np.isfinite(sp).all():raise ValueError('angular speed lost in the spatial transition')
        T=q/sp[:,:,None];spy=dot(T,qy);self.speed=sp;self.T=T
        spyy=(dot(qy,qy)-spy**2)/sp+dot(T,qyy)
        h=np.sqrt(sp);hy=spy/(2*h);hyy=(spyy-2*hy**2)/(2*h)
        self.h=h;self.hy=hy
        co=square_product(h,h);co[:,0]+=delta
        cy=2*square_product(h,hy);cyy=2*(square_product(hy,hy)+square_product(h,hyy))
        den=co[:,0].real[:,None];dy=cy[:,0].real[:,None];dyy=cyy[:,0].real[:,None]
        self.c=co/den;self.c[:,0]=1.
        self.cy=(cy-self.c*dy)/den;self.cy[:,0]=0.
        self.cyy=(cyy-2*self.cy*dy-self.c*dyy)/den;self.cyy[:,0]=0.
        self.den=den;self.dy=dy
        self.derivatives=self.angle(self.P)
        self.info=dict(minimum_root_derivative=float(np.min(fa[active])) if active.any() else None,
                       minimum_strict_circumference_headroom=float(np.min((self.D-low)[active])) if active.any() else None,
                       root_offset_range=[float(a.min()),float(a.max())],whole_root_nodes=int(active.sum()),
                       spatial_speed_min=float(sp.min()),mean_squared_speed_floor=delta,
                       max_quadrature_circumference_error_on_full_window=float(np.max(abs((mean(sp)-self.D)[w[:,0]==1.]))) if np.any(w==1) else None)
    def angle(self,p):
        w,wy,wyy=self.window
        g=primitive(self.c,p);gy=primitive(self.cy,p)
        dens=many(self.c,p);densy=many(self.cy,p)
        s,sy,syy=self.shift
        return p+w*g+s,wy*g+w*gy+sy,1+w*(dens-1),wyy*g+2*wy*gy+w*primitive(self.cyy,p)+syy,wy*(dens-1)+w*densy,w*many(self.c,p,1)
    def tangent(self):
        _,fy,fp,*_=self.derivatives
        return np.stack(((self.Y[:,:,1]-self.Y[:,:,2]*(fy/fp)[:,:,None])/self.m[:,:,None],
                         self.Y[:,:,2]/(fp*self.D)[:,:,None]),axis=2)
    def spatial_variation(self,U):
        a,ay,ayy,fa,T,Ty,active=self.root
        w,wy,wyy=self.window;n,t=self.n,self.t
        q=self.X[:,:,2]+a[:,:,None]*t;qy=self.X[:,:,4]+ay[:,:,None]*t
        qyy=self.X[:,:,6]+ayy[:,:,None]*t;sp=norm(q);sy=dot(T,qy)
        da=np.where(active[:,None],-mean(dot(T,U[:,:,2]))/fa,0.)
        vp=U[:,:,2]+da[:,:,None]*t
        day=np.where(active[:,None],-mean(dot(Ty,vp)+dot(T,U[:,:,4]))/fa,0.)
        vyp=U[:,:,4]+day[:,:,None]*t;ds=dot(T,vp);dt=(vp-ds[:,:,None]*T)/sp[:,:,None]
        curv=(dot(qy,qy)-sy**2)/sp
        dcurv=(2*(dot(qy,vyp)-sy*(dot(dt,qy)+dot(T,vyp)))-curv*ds)/sp
        dayy=np.where(active[:,None],-mean(dcurv+dot(dt,qyy)+dot(T,U[:,:,6]))/fa,0.)
        f=w*da;fy=wy*da+w*day;fyy=wyy*da+2*wy*day+w*dayy
        v=U.copy()
        for idx,c,ax in ((0,f,n),(1,fy,n),(2,f,t),(3,fyy,n),(4,fy,t),(5,-f,n),(6,fyy,t)):
            v[:,:,idx]+=c[:,:,None]*ax
        return v
    def jacobian(self,v,shift_y=0.):
        w,wy,_=self.window
        vy,vp,vyp=v[:,:,1],v[:,:,2],v[:,:,4]
        ds=dot(self.T,vp);dT=(vp-ds[:,:,None]*self.T)/self.speed[:,:,None]
        dsy=dot(dT,self.Y[:,:,4])+dot(self.T,vyp);dh=ds/(2*self.h);dhy=(dsy-2*dh*self.hy)/(2*self.h)
        raw=2*square_product(self.h,dh);rawy=2*(square_product(self.hy,dh)+square_product(self.h,dhy))
        dm=raw[:,0].real[:,None];dmy=rawy[:,0].real[:,None]
        dc=(raw-self.c*dm)/self.den;dc[:,0]=0.
        dcy=(rawy-dc*self.dy-self.cy*dm-self.c*dmy)/self.den;dcy[:,0]=0.
        _,py,pp,*_=self.derivatives
        dpy=wy*primitive(dc,self.P)+w*primitive(dcy,self.P)+shift_y
        dpp=w*many(dc,self.P)
        v=py/pp;dv=(dpy-v*dpp)/pp
        return np.stack(((vy-vp*v[:,:,None]-self.Y[:,:,2]*dv[:,:,None])/self.m[:,:,None],
                         (vp-self.Y[:,:,2]*(dpp/pp)[:,:,None])/(pp*self.D)[:,:,None]),axis=2)
    def register(self):
        # Evaluate the finite squared speed by its full Fourier polynomial, including the anchored integration constants.
        hco=fft(self.h)
        floor=min(angular_lower_bound(h,v,d,self.delta,w) for h,v,d,w in zip(
            hco,self.c,self.den[:,0],self.window[0][:,0],strict=True))
        if floor<=0:raise ValueError('stored angular Fourier density has no positive exact-square lower bound')
        p=self.P;qtarget=np.mod(p-self.shift[0],2*np.pi)
        l=np.zeros_like(p);r=np.full_like(p,2*np.pi);w=self.window[0]
        for _ in range(48):
            q=(l+r)/2;test=q+w*primitive(self.c,q);l=np.where(test<qtarget,q,l);r=np.where(test>=qtarget,q,r)
        q=np.where(qtarget==0.,0.,(l+r)/2)
        a,ay,ap,ayy,ayp,app=self.angle(q)
        if not np.isfinite(ap).all() or ap.min()<=0:raise ValueError('a selected finite positive angular derivative failed')
        v=-ay/ap;vv=-(ayy+2*ayp*v+app*v*v)/ap
        # Each radial jet has its own angular Fourier polynomial on this knot. Evaluate all chain terms at the identical inverse.
        Ytab=Table.from_grid(self.y,self.Y[:,:,[0,1,3]].transpose(0,2,1,3))
        yy=np.broadcast_to(self.y[:,None],q.shape)
        z,zy,zp,zyy,zyp,zpp=[Ytab.values(yy,q,i,j) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
        val=np.stack((z,zy+zp*v[:,:,None],zyy+2*zyp*v[:,:,None]+zpp*(v*v)[:,:,None]+zp*vv[:,:,None]),axis=1)
        return val,dict(all_angles_at_every_measured_knot_derivative_floor=str(floor),inverse_residual=float(np.max(abs(np.arctan2(np.sin(p-a),np.cos(p-a))))),minimum_inverse_denominator=float(ap.min()),
                        fixed_raw_tangent_G_debit=float(np.max(abs(dot(self.tangent()[:,:,1],self.tangent()[:,:,1])-1))))
