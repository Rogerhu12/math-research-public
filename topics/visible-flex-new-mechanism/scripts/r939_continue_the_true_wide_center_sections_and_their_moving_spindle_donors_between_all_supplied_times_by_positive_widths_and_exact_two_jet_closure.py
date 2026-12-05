"""Continuous positive rolling-center sections with changing true hard cuts and their marked angular clocks."""
import copy

import numpy as np
from scipy.interpolate import BPoly

import r939_differentiate_positive_center_curvature_densities_the_physical_height_primitive_and_both_material_markings_with_a_rigidly_moving_polar_cap as response

yaw=response.yaw
pacing=response.pacing


def flat(t):
    return t**3*(10+t*(-15+6*t))


def logjet(j):
    y,dy,ddy=j
    if np.min(y)<=0:raise ValueError('Logarithmic interpolation needs a positive section width')
    f=dy/y
    return np.stack((np.log(y),f,ddy/y-f*f))


class JoinedWidths:
    """Two positive spatial widths. Each end gets the three true derivatives of its own cap."""
    def __init__(self,live,snapshots,weights):
        self.start,self.end=live.zl,live.zr
        self.length=self.end-self.start;self.groups=snapshots;self.weights=weights
        if len(weights)!=len(snapshots) or min(weights)<0 or abs(sum(weights)-1)>5e-14:
            raise ValueError('Two time states must be a positive partition')
        phi=np.array([0.,np.pi/2])
        self.x=self.start+self.length*np.unique(np.concatenate([(v.curve.x-v.zl)/(v.zr-v.zl) for v in snapshots]))
        discrepancy=[]
        for x,z,rim in ((0.,self.start,live.left),(1.,self.end,live.right)):
            val=rim.section(np.full_like(phi,z),phi)[:3]*np.array([1.,self.length,self.length**2])[:,None]
            real=logjet(val);old=self.candidate(np.array([x]))[:,0,:]
            discrepancy.append(real-old)
        self.endpoint_log_jet_error=np.stack(discrepancy)
        self.scale=.0015+np.sqrt(1.e-24+np.sum(self.endpoint_log_jet_error[:,0]**2,axis=0))
        self.correct=BPoly.from_derivatives([0.,1.],discrepancy)
    def candidate(self,x):
        out=np.zeros((3,len(x),2))
        for q,beta in zip(self.groups,self.weights):
            L=q.zr-q.zl;z=q.zl+L*x
            j=np.stack([q.curve(z,nu=k)*L**k for k in (0,1,2)])
            out+=beta*logjet(j)
        return out
    def __call__(self,z,nu=0):
        z=np.asarray(z);x=(z.ravel()-self.start)/self.length
        log=self.candidate(x)
        a,b,k=[self.correct(x,nu=i) for i in range(3)]
        # Saturate only beyond both true end discrepancies. The edge jets are untouched.
        u=a/self.scale;v=np.clip(abs(u)-1.,0.,1.);sgn=np.sign(u)
        fun=np.where(abs(u)<=1.,u,sgn*(1.+v-v**4*(2.5+v*(-3.+v))))
        dp=np.where(abs(u)<=1.,1.,1.-flat(v))
        dd=-sgn*30*v*v*(1.-v)**2/self.scale
        log[0]+=self.scale*fun;log[1]+=dp*b;log[2]+=dp*k+dd*b*b
        y=np.exp(log[0]);v=(y,y*log[1]/self.length,y*(log[2]+log[1]**2)/self.length**2)[nu]
        return v.reshape(z.shape+(2,))


class Path:
    def __init__(self,states,physical_family,source_times):
        self.states=states;self.F=physical_family
        self.times=np.array(source_times)
        if len(self.times)<2 or min(np.diff(self.times))<=0:raise ValueError("Strictly ordered physical anchor times required")
    def actual(self,t):
        k=int(np.clip(np.searchsorted(self.times,t,side='right')-1,0,len(self.times)-2))
        q=(t-self.times[k])/(self.times[k+1]-self.times[k])
        if not 0<=q<=1:raise ValueError('Time outside the closed physical path')
        b=float(np.clip(flat(q),0.,1.));weights=[1-b,b]
        pairs=[self.states(s) for s in self.times[k:k+2]]
        # Original physical caps at the current time, including their full material chart and pose.
        field,_,_=self.F.field(t);body=field.body
        old=[v['body'] for v in pairs];s=copy.copy(old[0]);s.time=t;s.body=body
        s.receiver=yaw.receiver.Uniform(body.S,body.h,body.H,body.q)
        s.right=yaw.receiver.Uniform(body.S,body.h,body.H,body.q,rolling=s.r)
        s.zr=s.receiver.O+(body.S*body.h-s.r)*np.cos(body.q/body.h+.006)-.003
        s.zl=sum(w*v.zl for w,v in zip(weights,old))
        if not s.zr>s.zl:raise ValueError('The two new true center cuts changed order')
        s.d=min(s.settings['stop'],.50*(s.zr-s.right.O),.15*(s.zr-s.zl))
        s.curve=JoinedWidths(s,old,weights)
        s.weights=sum(w*v.weights for w,v in zip(weights,old))
        angle=-.25*t*t*(3-2*t);m=yaw.Center(s,angle)
        m.co=sum(w*v['yaw'] for w,v in zip(weights,pairs))
        pos=response.PositiveSections(m)
        pos.co=sum(w*v['density'] for w,v in zip(weights,pairs))
        law=pacing.Law(pos);law.c=sum(w*v['height'] for w,v in zip(weights,pairs))
        labels=yaw.reg.Labels();labels.co=sum(w*v['labels'] for w,v in zip(weights,pairs))
        if min(s.weights.min(),m.co.min(),pos.co.min())<-1e-10 or pos.co.sum(axis=1).max()>.69000001:
            raise ArithmeticError('A positive spatial time control missed its stored box')
        if labels.jac_bound(labels.co).max()>=1:raise ArithmeticError('Additional material labels lack their global derivative margin')
        return law,labels,s
