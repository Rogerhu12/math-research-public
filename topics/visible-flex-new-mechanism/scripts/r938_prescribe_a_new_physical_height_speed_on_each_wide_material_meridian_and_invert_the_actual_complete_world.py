"""Prescribe the complete material height on the reference arclength and invert the actual accepted image."""
import numpy as np
from math import comb
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import BPoly
import r938_release_the_excluded_material_height_and_azimuth_by_one_ordered_three_component_wide_deformation as move
P=move.P;G=P.G;build=P.build

def hermite(c,t,lo,hi):
    length=hi-lo;y=(t-lo)/length
    return np.stack([factor*np.einsum('ni,in->n',G.basis(y,5,i),c[:,j])/length**i
                     for i,j,factor in ((0,0,1),(1,0,1),(0,1,1),(2,0,1),(1,1,1),(0,2,2))])

class Travel:
    def __init__(self,profile,stored,order):
        self.knots=profile.x;self.nodes,self.weight=leggauss(order)
        c=np.stack([b@stored[0] for b in profile.B],axis=1)
        self.alpha=BPoly(c,self.knots);self.prefix=np.r_[0.,np.cumsum(self.integrate(self.knots[:-1],self.knots[1:]))]
    def integrate(self,lo,hi):
        h=(hi-lo)/2
        values=self.alpha((lo+hi)[:,None]/2+h[:,None]*self.nodes)
        return h*((1/np.sqrt(values))@self.weight)
    def read(self,t):
        t=np.asarray(t);i=np.clip(np.searchsorted(self.knots,t,side='right')-1,0,len(self.knots)-2)
        a=self.alpha(t)
        return self.prefix[i]+self.integrate(self.knots[i],t),1/np.sqrt(a),-.5*self.alpha(t,nu=1)/a**1.5

def cutoff(s,width):
    t=np.clip(s/width,0,1)
    # C2 compact cutoff and its two moment primitives, integrated in the physical arclength.
    v=1-10*t**3+15*t**4-6*t**5
    vp=(-30*t**2+60*t**3-30*t**4)/width
    i0=width*(t-2.5*t**4+3*t**5-t**6)
    i1=width**2*(t**2/2-2*t**5+2.5*t**6-(6/7)*t**7)
    return v,vp,i0,i1

class Labels:
    def __init__(self,shape,coeff,travel,u):
        self.shape=shape;self.coeff=coeff;self.travel=travel;self.u=u
        self.lo,self.hi=travel.knots[[0,-1]];self.length=travel.prefix[-1]
        A,Z=shape.world.P.material(u);B,W=shape.world.Q.material(u)
        self.pc=build.marking.controls(A,B,self.hi-self.lo);self.zc=build.marking.controls(Z,W,self.hi-self.lo)
        self.ends=[]
        for t,F in ((self.lo,Z),(self.hi,W)):
            _,st,stt=travel.read(np.array([t]))
            val,vt,vtt=F[0],F[1],2*F[2]
            vel=vt/st[0];acc=(vtt-vel*stt[0])/st[0]**2
            self.ends.append((val,vel,acc))
    def actual(self,t):
        z=hermite(self.zc,t,self.lo,self.hi);phi=hermite(self.pc,t,self.lo,self.hi)
        # Compute the vertical part of the three-component map in the independent coordinates (z,phi).
        q=np.zeros_like(z);q[0]=z[0];q[1]=1
        b=self.shape.scalar_jets(q,phi[0])
        d=self.shape.span*np.tensordot(b,self.coeff[-self.shape.n:],axes=(1,0))
        d[0]+=z[0];d[1]+=1
        # pull accepts a consistent Cartesian last dimension; this single scalar is its z component.
        return P.pull(d[:,:,None],z,phi)[:,:,0]
    def target(self,t,widths):
        s,st,stt=self.travel.read(t);L=self.length
        (z0,v0,a0),(z1,v1,a1)=self.ends;w0,w1=np.array(widths)*L
        if w0<=0 or w1<=0 or w0+w1>=L:raise ValueError('Overlapping velocity collars')
        h0,hp0,i0,j0=cutoff(s,w0);h1,hp1,i1,j1=cutoff(L-s,w1)
        _,_,b0,c0=cutoff(np.array([w0]),w0);_,_,b1,c1=cutoff(np.array([w1]),w1)
        m=(z1-z0-b0*v0-c0*a0-b1*v1+c1*a1)/(L-b0-b1)
        # The right acceleration is multiplied by s-L on the incoming side.
        val=z0+m*s+(v0-m)*i0+a0*j0+(v1-m)*(b1-i1)-a1*(c1-j1)
        vel=m+(v0-m+a0*s)*h0+(v1-m+a1*(s-L))*h1
        acc=a0*h0+(v0-m+a0*s)*hp0+a1*h1-(v1-m+a1*(s-L))*hp1
        return np.stack((val[0],vel[0]*st,val[1],acc[0]*st**2+vel[0]*stt,vel[1]*st,2*val[2])),m[0]
    def source_order(self):
        # Restrict both degree-four time derivatives to each dyadic radial panel by Bernstein subdivision.
        def parts(c,depth):
            if not depth:return [c]
            levels=[c]
            while len(levels[-1])>1:levels.append((levels[-1][:-1]+levels[-1][1:])/2)
            return parts(np.stack([x[0] for x in levels]),depth-1)+parts(np.stack([x[-1] for x in levels[::-1]]),depth-1)
        d=5/(self.hi-self.lo)
        b0=parts(d*np.diff(self.zc[:,0],axis=0),4);b1=parts(d*np.diff(self.pc[:,0],axis=0),4)
        ratio=float(np.max(abs(self.shape.M@self.coeff)/self.shape.bound))
        _,ds,du=ratio*self.shape.limits[2]
        return min(float(np.min((1-ds)*v.min(axis=0)-self.shape.span*du*abs(w).max(axis=0))) for v,w in zip(b0,b1))
    def source(self,t,u,control):
        a,b=build.material_coordinates(self.shape.world,t,u)
        field=self.shape.out(a[0],b[0],control)
        return P.pull(field,a,b)
    def register(self,t,widths,lock):
        # Exact open collars: only a compact interior difference in height is applied.
        base=self.actual(t);target,center=self.target(t,widths)
        h=self.hi-self.lo;w=lock*h
        left=(t-self.lo)/w;right=(self.hi-t)/w
        arg=np.clip(np.minimum(left,right)-1,0.,1.);sg=np.where(left<right,1.,-1.)
        gate=arg**3*(10+arg*(-15+6*arg));gt=sg*30*arg**2*(1-arg)**2/w
        gtt=60*arg*(1-arg)*(1-2*arg)/w**2
        delta=target-base;want=base+gate[None,:]*delta
        want[1]+=gt*delta[0];want[3]+=2*gt*delta[1]+gtt*delta[0];want[4]+=gt*delta[2]
        lo=np.full_like(t,self.lo);hi=np.full_like(t,self.hi);tau=t.copy()
        for step in range(25):
            f=self.actual(tau);res=f[0]-want[0]
            if np.max(abs(res))<4e-13:break
            if min(f[1])<=0:raise ValueError('The current material height lost radial ordering')
            lo=np.where(res<0,tau,lo);hi=np.where(res>0,tau,hi);candidate=tau-res/f[1]
            update=np.where((lo<candidate)&(candidate<hi),candidate,(lo+hi)/2)
            tau=np.where(abs(res)<5e-14,tau,update)
        f=self.actual(tau);err=float(np.max(abs(f[0]-want[0])))
        if err>2e-11 or min(f[1])<=0:raise ValueError('The true material height inverse failed: '+str(err))
        pt=want[1]/f[1];pu=(want[2]-f[2])/f[1]
        out=np.stack((tau,pt,pu,(want[3]-f[3]*pt**2)/f[1],
                      (want[4]-f[3]*pt*pu-f[4]*pt)/f[1],(want[5]-f[3]*pu**2-2*f[4]*pu-f[5])/f[1]))
        return out,want,dict(root_error=err,minimum_source_speed=float(f[1].min()),
                     minimum_target_speed=float(want[1].min()),minimum_radial_jacobian=float(pt.min()),
                     central_speed_range=[float(center.min()),float(center.max())])
