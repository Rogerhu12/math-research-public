"""A complete registered annulus chart and a shared radial reference on one world."""
import numpy as np
from numpy.polynomial import Polynomial
from r938_trace_geodesic_polar_labels_and_jacobi_fields_on_one_inverse_smyth_world import interpolate

W=Polynomial([1,0,0,-10,15,-6]); IW=W.integ(); IW1=(Polynomial([0,1])*W).integ()


def window(x,d):
    t=np.clip(x/d,0,1)
    return W(t),np.where(x<d,W.deriv()(t)/d,0.),d*IW(t),d*d*IW1(t)


class Chart:
    def __init__(self,r,length):
        self.r=r;self.L=length
        # Derivatives on the two hard angular labels, as functions of
        # world azimuth at the associated endpoint.
        from r938_build_a_quarter_symmetric_radial_annulus_from_both_archived_negative_smyth_rims import periodic
        u=r.source['u'];p=r.theta
        self.V=periodic(p,length*r.vz(u))
        self.V1=periodic(p,length**2*r.az(u)-2*self.V(p,1)*length*r.vp(u))
        self.d=.06
        for _ in range(13):
            v=self.V(p);v1=self.V1(p)
            d=self.d;den=1-2*d*IW(1)
            low=(1-2*(d*IW(1)*max(v)+d*d*IW1(1)*max(abs(v1))))/den
            tm=min(r.angles(u+2*np.pi/len(u))-r.angles(u))/(2*np.pi/len(u))
            aphi=tm-d*length*max(abs(r.vp(u,1)))-.5*d*d*length**2*max(abs(r.ap(u,1)))
            if low>.01 and min(v)-d*max(abs(v1))>.01 and aphi>.01:break
            self.d/=2
        else: raise ValueError("registered moving-coordinate speed buffer lost")

    def coordinates(self,x,u):
        r=self.r;L=self.L;d=self.d
        xx=x[:,None];u=u[None,:]; y=1-xx
        t=1-W(xx);dt=-W.deriv()(xx)
        a=r.angles(u);b=r.angles(u+np.pi/2)-np.pi/2
        ad=1+r.tau(u,1);bd=1+r.tau(u+np.pi/2,1)
        lc=window(xx,d);rc=window(y,d)
        phi=(1-t)*a+t*b;px=dt*(b-a);pu=(1-t)*ad+t*bd
        for z,ww,sign,ul in [(xx,lc,1,u),(y,rc,-1,u+np.pi/2)]:
            # phi at the lower boundary follows upper donor at the
            # reversed arc parameter under a physical minus-quarter turn.
            pd=L*r.vp(ul);pdd=L*L*r.ap(ul)
            inc=z*pd+.5*z*z*pdd
            phi+=ww[0]*inc;px+=sign*(ww[1]*inc+ww[0]*(pd+z*pdd))
            pu+=ww[0]*(z*L*r.vp(ul,1)+.5*z*z*L*L*r.ap(ul,1))
        vl=self.V(phi);vr=self.V(phi+np.pi/2)
        dl=self.V1(phi);dr=self.V1(phi+np.pi/2)
        il=d*IW(1);jl=d*d*IW1(1)
        den=1-2*il
        c=(1-il*(vl+vr)-jl*(dl+dr))/den
        c1=(-il*(self.V(phi,1)+self.V(phi+np.pi/2,1))-
            jl*(self.V1(phi,1)+self.V1(phi+np.pi/2,1)))/den
        l0=lc[2]; lt=lc[3];r0=il-rc[2];rt=jl-rc[3]
        base=xx-l0-r0
        a0=c*base+vl*l0+dl*lt+vr*r0+dr*rt
        at=(c*(1-lc[0]-rc[0])+(vl+xx*dl)*lc[0]+(vr+y*dr)*rc[0])
        ap=(c1*base+self.V(phi,1)*l0+self.V1(phi,1)*lt+
            self.V(phi+np.pi/2,1)*r0+self.V1(phi+np.pi/2,1)*rt)
        return a0,phi,at+ap*px,ap*pu,px,pu,at*pu


def metric(c,g,x,n,shift=0.):
    u=2*np.pi*(np.arange(n)+shift)/n
    z,p,zx,zu,px,pu,d=c.coordinates(x,u)
    A=interpolate(g['A'],z,p);B=interpolate(g['B'],z,p);C=interpolate(g['C'],z,p)
    X=A*zx*zx+2*B*zx*px+C*px*px
    Y=A*zu*zu+2*B*zu*pu+C*pu*pu
    Z=A*zx*zu+B*(zx*pu+zu*px)+C*px*pu
    return X,Z,Y,d


class Reference:
    def __init__(self,c,g):
        self.c=c;r=c.r; L=c.L; p=float(r.source['P']);v=float(r.source['v']);K=float(r.source['K'])
        self.data=(np.log(L),np.log(p),L*v/p,-L**2*(K+v**2/p**2))
        x=np.linspace(0,1,61); E,_,G,_=metric(c,g,x,96)
        le,lp=self.ends(x)
        B=self.basis(x)
        self.a=np.linalg.lstsq(B,.5*np.log(np.maximum(1e-14,np.mean(E,axis=1)))-le,rcond=None)[0]
        self.b=np.linalg.lstsq(B,.5*np.log(np.maximum(1e-14,np.mean(G,axis=1)))-lp,rcond=None)[0]

    def ends(self,x):
        l,p,s,ss=self.data
        z=x[:,None];y=1-z;w=window(z,.22)[0];h=window(y,.22)[0]
        pp=p+w*(s*z+.5*ss*z*z)+h*(s*y+.5*ss*y*y)
        return np.full(len(x),l),pp[:,0]
    def basis(self,x):
        return np.sin(np.pi*x[:,None])**3*np.cos(2*np.pi*x[:,None]*np.arange(7)[None,:])
    def values(self,x):
        l,p=self.ends(x);b=self.basis(x)
        return np.exp(l+b@self.a),np.exp(p+b@self.b)


def read(c,g,ref,x,n,shift):
    A,B,C,d=metric(c,g,x,n,shift);la,P=ref.values(x)
    A/=la[:,None]**2;B/=la[:,None]*P[:,None];C/=P[:,None]**2
    err=(abs(A+C-2)+np.sqrt((A-C)**2+4*B*B))/2
    i,j=np.unravel_index(np.argmax(err),err.shape)
    return dict(gram=float(err[i,j]),peak=[float(x[i]),float((j+shift)*2*np.pi/n)],
        minimum_coordinate_jacobian=float(d.min()),minimum_lapse=float(la.min()),min_P=float(P.min()))
