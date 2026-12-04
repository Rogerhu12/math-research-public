"""A full positive-radius world graph realizing the two polar mirror positions and their transverse curvature data."""
import numpy as np
from scipy.interpolate import BSpline,PchipInterpolator
from numpy.polynomial.polynomial import polyval
import r938_construct_one_complete_positive_radius_height_graph_between_the_true_nonround_polar_disk_and_larger_shoulder as g

Q=np.pi/2
G,W=np.polynomial.legendre.leggauss(18)
def log(v):
    x=v.a[0];return v.chain(np.log(x),1/x,-1/x**2)
def step(x):return x.power(3)*(10+x*(-15+6*x))
def lookup(f,x):
    t=x.a[0];return x.chain(f(t),f(t,1),f(t,2))
def angular_distance(phi,origin):
    return g.Jet((phi.a[0]-origin+Q)%(2*Q)-Q,*phi.a[1:])
def trig(theta):
    return np.stack((np.sin(theta),np.cos(theta)),axis=-1)

class Model:
    def __init__(self,d):
        self.d=d;self.L=float(d['parameters'][4]);self.left=d['hard_left'];self.knots=d['heading_knots']
        self.theta=BSpline(self.knots,d['heading_controls'].T,3)
        self.breaks=np.unique(self.knots);self.ws=d['weights'];self.wk=d['radius_knots']
        self.p0=1.1722250421807228;self.v0=.015880853162135875
        # Each integral is over a single smooth heading span. Storing the primitive, rather than independent jets, preserves both curves.
        t=self.breaks[:-1,None]+np.diff(self.breaks)[:,None]*(1+G)/2
        ds=np.diff(self.breaks)[:,None]*W/2
        self.orig=self.left[:,None,:2]+self.L*np.concatenate((np.zeros((2,1,2)),
            np.cumsum(np.einsum('ng,ngaj->anj',ds,trig(self.theta(t))),axis=1)),axis=1)
        self.rk=np.unique(np.r_[self.breaks,self.wk])
        z=np.linspace(0,1,6);b=self.rk[:-1,None];h=np.diff(self.rk)[:,None];t=b+h*z
        n=-self.theta(t,1)/self.L;v=np.interp(t,self.wk,self.ws)*np.prod(n,axis=-1)
        self.poly=np.linalg.solve(np.vander(z,6,increasing=True),v.T).T
        P=[self.p0];V=[self.v0]
        for coeff,dx in zip(self.poly,np.diff(self.rk)*self.L):
            P.append(P[-1]+dx*V[-1]-dx**2*sum(coeff/np.arange(1,7)/np.arange(2,8)))
            V.append(V[-1]-dx*sum(coeff/np.arange(1,7)))
        self.P=np.array(P);self.V=np.array(V)
        self.fraction=[];self.zends=self.orig[:,[0,-1],1]
        x=np.unique(np.r_[np.linspace(0,1,1801),self.rk])
        for i in range(2):
            z=self.arc(i,x)[0][:,1];y=(z-z[0])/(z[-1]-z[0])
            self.fraction.append(PchipInterpolator(y,x,extrapolate=False))
    def arc(self,i,x):
        t=np.asarray(x);ix=np.clip(np.searchsorted(self.breaks,t,'right')-1,0,len(self.breaks)-2)
        a=self.breaks[ix];dt=t-a;q=a[...,None]+dt[...,None]*(1+G)/2
        pos=self.orig[i,ix]+self.L*(dt/2)[...,None]*np.einsum('g,...gj->...j',W,trig(self.theta(q)[...,i]))
        theta=self.theta(t)[...,i];T=trig(theta);N=np.stack((T[...,1],-T[...,0]),axis=-1)
        return pos,T,N,self.theta(t,1)[...,i]/self.L
    def p(self,x):
        t=np.asarray(x);ix=np.clip(np.searchsorted(self.rk,t,'right')-1,0,len(self.rk)-2)
        h=self.L*(self.rk[ix+1]-self.rk[ix]);z=(t-self.rk[ix])/(self.rk[ix+1]-self.rk[ix])
        poly=self.poly[ix];pow0=z[...,None]**np.arange(6)
        m=np.sum(poly*pow0,axis=-1)
        v=self.V[ix]-h*z*np.sum(poly*pow0/np.arange(1,7),axis=-1)
        p=self.P[ix]+h*z*self.V[ix]-(h*z)**2*np.sum(poly*pow0/np.arange(1,7)/np.arange(2,8),axis=-1)
        return p,v,m
    def ell(self,i,x):
        p=self.p(x)[0];return -np.interp(x,self.wk,self.ws)*self.theta(x,1)[...,1-i]/(self.L*p)
    def arc_y(self,i,y):
        target=np.clip(np.asarray(y),0.,1.);x=self.fraction[i](target);za,zb=self.zends[i]
        for j in range(2):
            p,t,_,_=self.arc(i,x);x=np.clip(x-(p[...,1]-za-(zb-za)*target)/(self.L*t[...,1]),0.,1.)
        p,T,N,k=self.arc(i,x);dz=zb-za;r=p[...,0];t=T[...,0]/T[...,1]
        return x,np.log(r),dz*t/r,dz**2*(k/(r*T[...,1]**3)-(t/r)**2)
    def radial_log(self,i,y):
        _,f,d,dd=self.arc_y(i,y.a[0]);return y.chain(f,d,dd)
    def fraction_x(self,i,x):
        p,T,N,k=self.arc(i,x.a[0]);za,zb=self.zends[i];dz=zb-za
        return x.chain((p[...,1]-za)/dz,self.L*T[...,1]/dz,self.L**2*k*N[...,1]/dz)
    def speed_ratio(self,i,x):
        p,v,m=self.p(x.a[0]);X,T,N,k=self.arc(i,x.a[0]);r=X[...,0];rr=T[...,0];rr2=k*N[...,0]
        val=p/r;d=v/r-p*rr/r**2;dd=-m/r-2*v*rr/r**2-p*rr2/r**2+2*p*rr**2/r**3
        return x.chain(val,self.L*d,self.L**2*dd)

class Transverse:
    """Twice integrated centered differences impose a continuous second jet at each physical mirror."""
    def __init__(self,knots,values,width,scale):
        self.end=[float(values[0]),float(values[-1])];z=knots**3*(10+knots*(-15+6*knots))
        residual=values-(1-z)*values[0]-z*values[-1];residual[[0,-1]]=0.
        self.f=PchipInterpolator(knots,residual).antiderivative(2);self.width=width;self.scale=scale
    def apply(self,x,t):
        y=x.a[0];D=y*(1-y);width=self.width*D/(D+2.25*self.scale*self.width)
        inside=(width>0)&(np.abs(t.a[0])<width);out=np.zeros_like(x.a)
        if np.any(inside):
            a=g.Jet.array(x.a[:,inside]);b=g.Jet.array(t.a[:,inside]);D=a*(1-a);w=self.width*D/(D+2.25*self.scale*self.width)
            h=self.scale*b
            f=(lookup(self.f,a+h)+lookup(self.f,a-h)-2*lookup(self.f,a))/(2*self.scale**2)
            out[:,inside]=(f*(1-(b/w).power(2)).power(3)).a
        return g.Jet.array(out)

class World:
    def __init__(self,model,l,r,widths,axis_width,scale,n):
        self.M=model;self.l=l;self.r=r;self.widths=widths;self.L=model.L
        self.pins=[np.array(self.M.arc_y(i,np.array([0.,1.]))[1:]) for i in range(2)]
        self.axes=[];self.labels=[]
        x=np.unique(np.r_[np.linspace(0,1,n),self.M.rk]);X=g.Jet(x);L=self.L
        for i in range(2):
            phi=g.Jet(np.zeros(len(x))+i*Q,0.,1.);xphys=self.M.arc_y(i,x)[0]
            pos,T,N,_=self.M.arc(i,xphys);p,v,_=self.M.p(xphys);ell=self.M.ell(i,xphys);rr=pos[:,0]
            za=self.l.z(phi);zb=self.r.z(phi)
            e=1-rr*ell/T[:,1]+T[:,0]/(T[:,1]*rr)*(za.a[5]+x*(zb.a[5]-za.a[5]))
            q=self.radial_base(X,phi);self.axes.append(Transverse(x,e-q.a[5],axis_width,scale))
            pos,T,N,_=self.M.arc(i,x);p,v,_=self.M.p(x);ell=self.M.ell(i,x);rr=pos[:,0]
            y=self.height_base(X,phi);desired=(rr**2*(-v*T[:,1]/p+ell*T[:,0])-za.a[5]-y.a[0]*(zb.a[5]-za.a[5]))/(zb.a[0]-za.a[0])
            self.labels.append(Transverse(x,desired-y.a[5],axis_width,scale))
    def radial_base(self,y,phi):
        w=phi.sin().power(2);b=(1-w)*self.M.radial_log(0,y)+w*self.M.radial_log(1,y);t=step(y)
        span=self.r.z(phi)-self.l.z(phi)
        for j,e in enumerate((self.l,self.r)):
            v=[(1-w)*self.pins[0][k,j]+w*self.pins[1][k,j] for k in range(3)]
            c1,c2=g.correction(y,self.widths[j],j)
            b=b+(t if j else 1-t)*(e.logR(phi)-v[0])+c1*(span*e.logR_z(phi)-v[1])+c2*(span.power(2)*e.logR_zz(phi)-v[2])
        return b
    def radial_graph(self,y,phi):
        q=self.radial_base(y,phi)
        for i,field in enumerate(self.axes):q=q+field.apply(y,angular_distance(phi,i*Q))
        rad=q.exp();z0=self.l.z(phi);z=z0+(self.r.z(phi)-z0)*y
        return np.stack([(rad*phi.cos()).a,(rad*phi.sin()).a,z.a],axis=-1)
    def height_base(self,x,phi):
        w=phi.sin().power(2);Y=(1-w)*self.M.fraction_x(0,x)+w*self.M.fraction_x(1,x);span=self.r.z(phi)-self.l.z(phi)
        for j,e in enumerate((self.l,self.r)):
            a=g.Jet(np.full_like(x.a[0],j),1.);p0=self.M.fraction_x(0,a);p1=self.M.fraction_x(1,a)
            c1,c2=g.correction(x,self.widths[j],j)
            Y=Y+c1*(self.L*e.z_s(phi)/span-((1-w)*p0.a[1]+w*p1.a[1]))+c2*(self.L**2*e.z_ss(phi)/span-((1-w)*p0.a[3]+w*p1.a[3]))
        return Y
    def phi_base(self,x,u):
        a=self.M.speed_ratio(0,x);b=self.M.speed_ratio(1,x)
        return u+(a-b)*(2*u).sin()/4+(a+b-2)*(4*u).sin()/8
    def material_chart(self,x,u):
        phi=self.phi_base(x,u);t=step(x)
        for j,e in enumerate((self.l,self.r)):
            p0=g.Jet(np.full_like(x.a[0],j),1.);a0=self.M.speed_ratio(0,p0);a1=self.M.speed_ratio(1,p0)
            # Evaluate the angular function and its first two fixed-u radial derivatives, retaining all angular chain rules.
            def comp(i):
                f=(2*u).sin()*(a0.a[i]-a1.a[i])/4+(4*u).sin()*(a0.a[i]+a1.a[i]-(2 if i==0 else 0))/8
                return f
            v0,v1,v2=comp(0),comp(1),comp(3);c1,c2=g.correction(x,self.widths[j],j)
            phi=phi+(t if j else 1-t)*(e.phase(u)-v0)+c1*(self.L*e.phase_s(u)-v1)+c2*(self.L**2*e.phase_ss(u)-v2)
        y=self.height_base(x,phi)
        for i,field in enumerate(self.labels):y=y+field.apply(x,angular_distance(phi,i*Q))
        return y,phi
