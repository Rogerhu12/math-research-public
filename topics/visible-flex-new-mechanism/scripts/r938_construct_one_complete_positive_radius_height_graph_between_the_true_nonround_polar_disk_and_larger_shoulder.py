"""One positive-radius height graph and its complete material two-jet at both hard annular mouths."""
import numpy as np
from scipy.interpolate import BPoly, CubicSpline
from scipy.special import ellipeinc

PER=2*np.pi


class Jet:
    """Value, two first derivatives and three symmetric second derivatives."""
    def __init__(self,value,dx=0.,du=0.,dxx=0.,dxu=0.,duu=0.):
        self.a=np.stack(np.broadcast_arrays(value,dx,du,dxx,dxu,duu))
    @classmethod
    def array(cls,data):
        v=cls.__new__(cls);v.a=np.asarray(data);return v
    def __add__(self,b):
        if isinstance(b,Jet):return Jet.array(self.a+b.a)
        return Jet(self.a[0]+b,*self.a[1:])
    __radd__=__add__
    def __neg__(self):return Jet.array(-self.a)
    def __sub__(self,b):return self+(-b)
    def __rsub__(self,b):return (-self)+b
    def __mul__(self,b):
        if not isinstance(b,Jet):return Jet.array(self.a*b)
        a,x,u,xx,xu,uu=self.a;c,y,v,yy,yv,vv=b.a
        return Jet(a*c,x*c+a*y,u*c+a*v,xx*c+2*x*y+a*yy,xu*c+x*v+u*y+a*yv,uu*c+2*u*v+a*vv)
    __rmul__=__mul__
    def __truediv__(self,b):
        if not isinstance(b,Jet):return self*(1./b)
        t=b.a[0];return self*b.chain(1/t,-1/t**2,2/t**3)
    def chain(self,f,p,pp):
        a,x,u,xx,xu,uu=self.a
        return Jet(f,p*x,p*u,pp*x*x+p*xx,pp*x*u+p*xu,pp*u*u+p*uu)
    def sin(self):
        f=np.sin(self.a[0]);return self.chain(f,np.cos(self.a[0]),-f)
    def cos(self):
        f=np.cos(self.a[0]);return self.chain(f,-np.sin(self.a[0]),-f)
    def exp(self):
        e=np.exp(self.a[0]);return self.chain(e,e,e)
    def power(self,n):
        if n==0:return self*0+1
        if n==1:return self
        x=self.a[0];return self.chain(x**n,n*x**(n-1),n*(n-1)*x**(n-2))
    def asin(self):
        a=self.a[0];d=np.sqrt(1-a*a);return self.chain(np.arcsin(a),1/d,a/d**3)
    def atan(self):
        a=self.a[0];d=1+a*a;return self.chain(np.arctan(a),1/d,-2*a/d**2)


def cap_six(S,h,H,alpha,u):
    # s increases from the shoulder toward the regular pole at the receiving disk.
    a=Jet(np.zeros_like(u)+alpha,-1/S);v=Jet(u,0,1)
    ca,sa=a.cos(),a.sin();eta=(sa*v.cos()).asin()
    phi=(sa*v.sin()/ca).atan()/h
    es,ec=np.sin(eta.a[0]),np.cos(eta.a[0]);den=np.sqrt(1-h*h*es*es)
    q=eta.chain(ellipeinc(eta.a[0],h*h),den,-h*h*es*ec/den)
    return np.stack([(S*q).a,(S*h*eta.cos()*phi.sin()).a,(H-S*h+S*h*eta.cos()*phi.cos()).a],axis=-1)


class Periodic:
    """A single periodic C2 function, also on the interval crossing the angular origin."""
    def __init__(self,u,value,first=None,second=None):
        u=np.asarray(u);self.start=u[0];t=np.r_[u,u[0]+PER]
        if np.min(np.diff(t))<=0:raise ValueError('A complete true rim failed its angular graph test')
        data=np.r_[value,value[0]]
        if first is None:
            self.p=CubicSpline(t,data,bc_type='periodic');return
        d=np.r_[first,first[0]]
        if second is None:second=CubicSpline(t,d,bc_type='periodic')(u,1)
        self.p=BPoly.from_derivatives(t,np.column_stack((data,d,np.r_[second,second[0]])))
    def __call__(self,a,n=0):
        if not isinstance(a,Jet):return self.p(self.start+(a-self.start)%PER,n)
        x=self.start+(a.a[0]-self.start)%PER
        return a.chain(self.p(x,n),self.p(x,n+1),self.p(x,n+2))


class Edge:
    def __init__(self,u,W):
        self.u=u;self.W=W;X,T,U,A,M,B=W
        h=W[...,0]+1j*W[...,1]
        z=W[...,2];self.phi=t=np.unwrap(np.angle(h[0]))
        ds,du=h[1]/h[0],h[2]/h[0]
        ds2,dsu,du2=h[3]/h[0]-ds*ds,h[4]/h[0]-ds*du,h[5]/h[0]-du*du
        v,w=ds.imag,du.imag
        if w.min()<=0:raise ValueError('Physical longitude is not a degree-one positive rim label')
        J=np.stack((np.column_stack((z[1],v)),np.column_stack((z[2],w))),axis=1)
        self.minimum_source_determinant=float(np.linalg.det(J).min())
        if self.minimum_source_determinant<=0:raise ValueError('Physical height and longitude are not ordered at the rim')
        Ji=np.linalg.inv(J)
        lder=np.einsum('nij,nj->ni',Ji,np.column_stack((ds.real,du.real)))
        second=np.stack((ds2.real,dsu.real,du2.real),axis=1)
        second-=lder[:,0,None]*z[[3,4,5]].T+lder[:,1,None]*np.stack((ds2.imag,dsu.imag,du2.imag),axis=1)
        B2=np.stack((second[:,(0,1)],second[:,(1,2)]),axis=1)
        world2=Ji@B2@np.swapaxes(Ji,1,2)
        zd=z[2]/w;zdd=(z[5]-du2.imag*zd)/w**2
        qd=du.real/w;qdd=(du2.real-du2.imag*qd)/w**2
        self.z=Periodic(t,z[0],zd,zdd);self.logR=Periodic(t,np.log(np.abs(h[0])),qd,qdd)
        self.logR_z=Periodic(t,lder[:,0],world2[:,0,1]+world2[:,0,0]*zd)
        self.logR_zz=Periodic(t,world2[:,0,0])
        # At fixed world longitude the first and second physical radial height rates.
        g=z[1]-zd*v;gp=z[4]/w-zdd*v-zd*dsu.imag/w
        self.z_s=Periodic(t,g,gp)
        self.z_ss=Periodic(t,z[3]-2*gp*v-zdd*v*v-zd*ds2.imag)
        self.phase=Periodic(u,t-u,w-1,du2.imag)
        self.phase_s=Periodic(u,v,dsu.imag)
        self.phase_ss=Periodic(u,ds2.imag)


def clipjet(x,lo,hi):
    return x.chain(np.clip(x.a[0],lo,hi),((x.a[0]>lo)&(x.a[0]<hi)).astype(float),0.)


def smooth(x):
    return x.power(3)*(10+x*(-15+6*x))


def collar(x,width):
    z=clipjet(x/width,0.,1.);y=x
    w=(1-z).power(3)
    return y*w*(1+3*z),.5*y*y*w


def correction(x,width,end):
    # Both first derivatives at the endpoints of the clipped window are understood from inside the annulus.
    y=x if end==0 else 1-x
    z=y/width
    z=z.chain(np.minimum(z.a[0],1.),(z.a[0]<1.).astype(float),0.)
    a=(1-z).power(3)
    return (1 if end==0 else -1)*y*a*(1+3*z),.5*y*y*a


def density_primitives(x,width):
    # Integrated cubic Hermite basis for a and w*a' at the left end of a collar.
    raw=x/width
    z=raw.chain(np.minimum(raw.a[0],1.),(raw.a[0]<1.).astype(float),0.)
    i0=width*(z-z.power(3)+.5*z.power(4))
    i1=width**2*(.5*z*z-2*z.power(3)/3+.25*z.power(4))
    return i0,i1


class Cylinder:
    def __init__(self,left,right,L,shape_width,phase_width,density_width,interior=(0.,0.,0.)):
        self.edges=[left,right];self.L=L;self.shape_width=shape_width;self.phase_width=phase_width
        self.density_width=density_width;self.interior=interior
    def radial_graph(self,t,phi):
        l,r=self.edges;zl,zr=l.z(phi),r.z(phi);z=zl+(zr-zl)*t
        left,right=l.logR(phi),r.logR(phi)
        b=right-left;out=left+t*b;span=zr-zl
        for e,edge in enumerate(self.edges):
            c1,c2=correction(t,self.shape_width[e],e)
            out=out+c1*(span*edge.logR_z(phi)-b)+c2*span*span*edge.logR_zz(phi)
        c0,c2,c4=self.interior
        out=out+64*(t*(1-t)).power(3)*(c0+c2*(2*phi).cos()+c4*(4*phi).cos())
        rad=out.exp()
        return np.stack([(rad*phi.cos()).a,(rad*phi.sin()).a,z.a],axis=-1)
    def material_chart(self,x,u):
        l,r=self.edges;L=self.L
        # Connect the two actual lifts, including their radial twist at both physical rims.
        phase=u+(1-smooth(x))*l.phase(u)+smooth(x)*r.phase(u)
        for e,edge in enumerate(self.edges):
            g,h=correction(x,self.phase_width[e],e)
            phase=phase+g*L*edge.phase_s(u)+h*L**2*edge.phase_ss(u)
        span=r.z(phase)-l.z(phase);a=L*l.z_s(phase)/span;b=L*r.z_s(phase)/span
        aa=L*L*l.z_ss(phase)/span;bb=L*L*r.z_ss(phase)/span
        wl,wr=self.density_width
        mid=(1-wl*a/2-wr*b/2-wl**2*aa/12+wr**2*bb/12)/(1-(wl+wr)/2)
        left,slopeL=density_primitives(x,wl)
        right,slopeR=density_primitives(1-x,wr)
        # Integrate a positive cubic density through both exact endpoint derivatives.
        t=mid*x+left*(a-mid)+slopeL*aa+(wr/2-right)*(b-mid)-(wr**2/12-slopeR)*bb
        controls=np.stack([a.a[0],(a+wl*aa/3).a[0],mid.a[0],(b-wr*bb/3).a[0],b.a[0]])
        return t,phase,controls
    def field(self,x,u):
        x,u=np.broadcast_arrays(x,u);a=Jet(x,1,0);b=Jet(u,0,1)
        t,p,d=self.material_chart(a,b)
        return self.radial_graph(t,p),dict(t=t.a,phase=p.a,density_controls=d,
                chart_jacobian=t.a[1]*p.a[2]-t.a[2]*p.a[1])
