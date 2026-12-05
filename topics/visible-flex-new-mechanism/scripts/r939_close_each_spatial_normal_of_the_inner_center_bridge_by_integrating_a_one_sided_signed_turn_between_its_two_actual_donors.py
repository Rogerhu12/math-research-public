"""Construct the signed normal speed of a rolling-center support, with true source and receiving collars."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import BPoly
import r939_fit_positive_minkowski_sections_of_the_inner_parallel_body_under_a_single_upper_turning_bound as cm

def step(t):
    t=np.clip(t,0.,1.)
    return t**3*(10+t*(-15+6*t)),30*t*t*(1-t)**2,60*t*(1-t)*(1-2*t)

def ramp(t,d=.08):
    # Integral of a linear speed ramp with rounded ends. S(0)=0, S(1)=1, S'(0)=S'(1)=0.
    x=np.clip(t,0.,1.);a=np.minimum(x,1-x);u=np.clip(a/d,0.,1.)
    value=np.where(a<d,.5*d*(u-np.sin(np.pi*u)/np.pi),a-.5*d)/(1-d)
    sp=np.where(a<d,.5*(1-np.cos(np.pi*u)),1.)/(1-d)
    return np.where(x<=.5,value,1-value),sp

def toe(t,d=.08):
    y=np.maximum(0.,1-t/d)
    return t*y**3,y*y*(1-4*t/d)

class Original:
    def __init__(self,pair,opt,coeff):
        self.p=pair;self.m=cm.World(pair,opt);self.c=coeff.reshape(self.m.nr,self.m.na+1)
    def support(self,z,u):
        B=self.p.base(z,u);m=self.m;L=m.hi-m.lo;t=(z-m.lo)/L
        live=((t>0)&(t<1))[:,None];ts=np.clip(t,0,1)
        b,d,e=[m.b(ts,j)*live/L**j for j in range(3)]
        h,hp,rho=cm.angular(u,m.na,m.order);c=self.c[:,:-1];tau=self.c[:,-1]
        prod=lambda l,a:np.einsum('ij,ij->i',l@c,a)
        B0,B1,B2,B3,B4,B5=B
        g=1-b@tau;gz=-d@tau;gzz=-e@tau
        return np.stack((g*B0+prod(b,h),g*B1+gz*B0+prod(d,h),
          g*B2+2*gz*B1+gzz*B0+prod(e,h),g*B3+prod(b,hp),
          g*B4+gz*B3+prod(d,hp),g*B5+prod(b,rho)))

class Cruise:
    def __init__(self,pair,cfg,mode):
        self.p=pair;self.cfg=cfg;self.lo=pair.lo;self.hi=pair.hi;D=self.hi-self.lo
        n=cfg['native_angles'];u=2*np.pi*np.arange(n)/n
        A=pair.left.section(np.full(n,self.lo),u);B=pair.right.section(np.full(n,self.hi),u)
        v0=A[1]/np.hypot(1,A[1]);v1=B[1]/np.hypot(1,B[1])
        a0=A[2]/np.hypot(1,A[1])**3;a1=B[2]/np.hypot(1,B[1])**3
        v=np.sin(u)**2;w0,w1=[D*(s*(1-v)+t*v) for s,t in (mode[:2],mode[2:])]
        if min(w0.min(),w1.min(),(D-w0-w1).min())<=0:raise ValueError('Cruise windows overlap')
        self.mode=mode;t,wt=leggauss(cfg['quadrature']);nodes=(1+t)/2;weights=wt/2
        def parts(y,c,side):
            s,ds=ramp(y)
            if side==0:
                h,dh=toe(y)
                return (1-s)*v0+s*c+w0*a0*h,(c-v0)*ds/w0+a0*dh
            h,dh=toe(1-y)
            return (1-s)*c+s*v1-w1*a1*h,(v1-c)*ds/w1+a1*dh
        def slope(v):
            if np.max(abs(v))>=1:raise ValueError('A proposed signed speed leaves the graph')
            return v/np.sqrt((1-v)*(1+v))
        def I(y,c,side):
            return y*(weights@slope(parts(nodes[:,None]*y,c,side)[0]))
        def displacement(c):
            return w0*I(1.,c,0)+(D-w0-w1)*slope(c)+w1*I(1.,c,1)
        target=B[0]-A[0];left=np.full(n,-.992);right=-left
        if min(np.min(target-displacement(left)),np.min(displacement(right)-target))<=0:raise ValueError('Signed-speed bracket misses an actual port')
        for _ in range(53):
            middle=(left+right)/2;above=displacement(middle)>target
            right=np.where(above,middle,right);left=np.where(above,left,middle)
        c=(left+right)/2
        self.m=np.arange(0,cfg['degree']+1,2)
        self.radii=np.unique(np.r_[np.linspace(0,1,cfg['radial']),np.arange(1,20)/2000,1-np.arange(1,20)/2000])
        vals=[];peak=-np.inf;bottom=np.inf
        Lint=w0*I(1.,c,0);gap=D-w0-w1
        for x in self.radii:
            y=x*D;l=np.clip(y/w0,0,1);h=np.clip((y-D+w1)/w1,0,1)
            a0s,k0=parts(l,c,0);a1s,k1=parts(h,c,1)
            speed=np.where(y<w0,a0s,np.where(y>D-w1,a1s,c))
            speed_z=np.where(y<w0,k0,np.where(y>D-w1,k1,0.))
            H=A[0]+w0*I(l,c,0)+np.clip(y-w0,0.,gap)*slope(c)+w1*I(h,c,1)
            sharp=[H,slope(speed),speed_z/(1-speed**2)**1.5]
            vals.append(np.fft.rfft(sharp,axis=1).real[:,self.m]/n)
            peak=max(peak,speed_z.max());bottom=min(bottom,speed_z.min())
        vals=np.array(vals)
        for ix,jet in ((0,A),(-1,B)):
            co=np.fft.rfft(jet,axis=1)/n;freq=self.m
            vals[ix,0]=co[5,freq].real/(1-freq*freq)
            vals[ix,1,0]=co[1,0].real
            vals[ix,1,1:]=(co[4,freq[1:]]/(1j*freq[1:])).real
            vals[ix,2]=co[2,freq].real
        vals[:,:,1:]*=2
        # The finite registered model is the integral twice clamped through every station.
        # Its own derivatives are evaluated after the angular truncation and the native correction.
        z=self.lo+D*self.radii;self.curve=BPoly.from_derivatives(z,vals)
        self.data=dict(c=[c.min(),c.max()],port_displacement_error=float(abs(displacement(c)-target).max()),
                       ideal_positive_turn=peak,ideal_negative_turn=bottom)
    def finite(self,z,u):
        co,ds,dd=[self.curve(z,j) for j in range(3)];m=self.m
        th=u[:,None]*m;cs=np.cos(th);sn=-np.sin(th)*m
        d=lambda v,a:np.sum(v*a,axis=1)
        return np.stack((d(co,cs),d(ds,cs),d(dd,cs),d(co,sn),d(ds,sn),d(co,cs*(1-m*m))))
    def support(self,z,u):
        z=np.asarray(z);u=np.asarray(u);D=self.hi-self.lo;B=np.empty((6,len(u)))
        g=self.cfg['link'];el=min(g,.60*self.p.reserve);er=min(g,.0085)
        left=z<self.lo+el;right=z>self.hi-er;inside=~(left|right)
        if inside.any():B[:,inside]=self.finite(z[inside],u[inside])
        for mask,end,width,sg,obj in ((left,self.lo,el,1,self.p.left),(right,self.hi,er,-1,self.p.right)):
            if not mask.any():continue
            zz=z[mask];ph=u[mask];h=obj.section(zz,ph);y=sg*(zz-end)/width
            move=y>.08
            if move.any():
                old=h[:,move].copy();new=self.finite(zz[move],ph[move]);delta=new-old
                x,dx,dd=step((y[move]-.08)/.92);dx*=sg/(.92*width);dd/=(.92*width)**2
                h[:,move]=old+x*delta
                h[1,move]+=dx*delta[0];h[2,move]+=2*dx*delta[1]+dd*delta[0];h[4,move]+=dx*delta[3]
            B[:,mask]=h
        return B
