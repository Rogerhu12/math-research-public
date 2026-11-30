"""Integrated local bending columns with two separated compensating strips and unchanged hard port jets."""
from copy import copy

import numpy as np
from r937_tangent_and_second_form_correction_on_the_six_accepted_shape import Local,delta,ORDERS


def pulse(t,c,h):
    # phi=(1-x²)^3, its first two integrals accumulated from x=-1.
    # Integral phi=32/35 and centroid c exactly. The endpoints are installed
    # from their exact polynomial moments, so the reconstructed far tail is zero.
    x=(t-c)/h;u=np.clip(x,-1.,1.);p=(1-u*u)**3
    i=u-u**3+3*u**5/5-u**7/7+16/35
    j=u*u/2-3*u**4/4+u**6/2-u**8/8-1/8
    integral=np.where(x<=-1.,0.,np.where(x>=1.,h*32/35,h*i))
    second=np.where(x<=-1.,0.,np.where(x>=1.,(t-c)*h*32/35,h*h*(x*i-j)))
    return second,integral,np.where(abs(x)<1.,p,0.)


def radial(t,record):
    c,h,l,hl,r,hr,p,a,scale=record
    left=(r-c)/(r-l)*h/hl;right=(c-l)/(r-l)*h/hr
    m=pulse(t,c,h);low=pulse(t,l,hl);high=pulse(t,r,hr)
    ok=(t>l-hl)&(t<r+hr)
    return [np.where(ok,scale*(v-left*w-right*u),0.) for v,w,u in zip(m,low,high,strict=True)]


def make_sources(d,meta,left,right):
    sources=[]
    for rec in sorted(meta,key=lambda v:v['least_margin']):
        if rec['least_margin']>=0:continue
        i=rec['source'];t,p=rec['peak_label']
        dl=t-left;dr=right-t
        if min(dl,dr)<=2e-5:continue
        dt=abs(rec['source_label'][0]-rec['target_label'][0])
        width=min(.2*min(dl,dr),max(.65*dt,.002/d.m[i]))
        angular=min(.6,max(.065/d.D[i],1.7*abs(delta(rec['source_label'][1],rec['target_label'][1]))))
        for spread in (1.,2.3):
            lo=min(dl*.63,spread*max(width*4,.045/d.m[i]));hi=min(dr*.63,spread*max(width*4,.045/d.m[i]))
            hl=min(.6*(lo-width),.8*(dl-lo));hr=min(.6*(hi-width),.8*(dr-hi))
            if min(hl,hr)<=0:continue
            current=(float(t),width,t-lo,hl,t+hi,hr,float(p),angular,d.m[i]**2/max(d.r,.01))
            if any(abs(t-v[0])<.36*width and abs(delta(p,v[6]))<.36*angular
                   and .7<(lo+hi)/(v[4]-v[2])<1.45 for v in sources):continue
            sources.append(current)
        if len(sources)>=12:break
    return sources


class SupportedBend:
    def __init__(self,parent,local_charts,sources):
        self.cap=parent;self.local=Local(parent,local_charts);self.charts=local_charts;self.sources=sources
        self.q=np.zeros((self.local.q.shape[0]+2*len(sources),3))
    def with_q(self,q):
        result=copy(self);result.q=np.asarray(q).reshape(self.q.shape);return result
    def columns(self,t,p,rec):
        y=delta(p,rec[6])/rec[7];inside=abs(y)<1
        u=np.where(inside,y,0.)
        A=np.where(inside,(1-u*u)**3,0.);B=np.where(inside,-6*u*(1-u*u)**2,0.)
        C=np.where(inside,-6+36*u*u-30*u**4,0.)
        angle=[np.stack((A,u*A),axis=-1),np.stack((B,A+u*B),axis=-1)/rec[7],
               np.stack((C,2*B+u*C),axis=-1)/rec[7]**2]
        r=radial(t,rec)
        return np.stack([r[dt][...,None]*angle[dp] for dt,dp in ORDERS],axis=-2)
    def basis(self,t,p):
        t,p=np.broadcast_arrays(t,p)
        return np.concatenate([self.local.basis(t,p)]+[self.columns(t,p,rec) for rec in self.sources],axis=-1)
    def add(self,t,p,Y):
        t,p=np.broadcast_arrays(t,p);k=self.local.q.shape[0];Z=self.local.with_q(self.q[:k]).add(t,p,Y)
        for j,rec in enumerate(self.sources):
            mask=(t>rec[2]-rec[3])&(t<rec[4]+rec[5])&(abs(delta(p,rec[6]))<rec[7])
            if mask.any():Z[mask]+=self.columns(t[mask],p[mask],rec)@self.q[k+2*j:k+2*j+2]
        return Z
    def field(self,t,p):return self.add(t,p,self.cap.field(t,p))

def rational_radial(t,rec):
    from fractions import Fraction as Q
    c,h,l,hl,r,hr=rec[:6]
    if t<=l-hl or t>=r+hr:return [Q(0)]*3
    def true_pulse(c,h):
        x=(t-c)/h
        if x<=-1:return [Q(0)]*3
        if x>=1:return [(t-c)*h*Q(32,35),h*Q(32,35),Q(0)]
        A=x-x**3+Q(3,5)*x**5-x**7/7+Q(16,35)
        B=x*x/2-Q(3,4)*x**4+x**6/2-x**8/8-Q(1,8)
        return [h*h*(x*A-B),h*A,(1-x*x)**3]
    left=(r-c)/(r-l)*h/hl;right=(c-l)/(r-l)*h/hr
    return [rec[8]*(v-left*w-right*z) for v,w,z in
            zip(true_pulse(c,h),true_pulse(l,hl),true_pulse(r,hr),strict=True)]


class DirectedBend:
    def __init__(self,base,shape):
        from fractions import Fraction as Q
        from r937_recover_the_actual_twenty_steps_and_rejected_witnesses import LocalPoint
        self.base=base;k=shape.local.q.shape[0];self.local=LocalPoint(shape.charts,shape.q[:k])
        self.rec=[tuple(Q.from_float(float(v)) for v in a) for a in shape.sources]
        self.q=[[[Q.from_float(float(v)) for v in vec] for vec in shape.q[k+2*j:k+2*j+2]] for j in range(len(self.rec))]
    def directed(self,t,p):
        from r894_certified_mass_energy_on_registered_tangent_boxes import PI,interval,hull
        Y=[list(z) for z in self.base.directed(t,p)];self.local.add(Y,t,p)
        for rec,q in zip(self.rec,self.q,strict=True):
            R=rational_radial(t,rec)
            if not any(R):continue
            for lift in range(-2,3):
                z=(2*PI*(p-lift)-rec[6])/rec[7]
                if z.hi<=-1 or z.lo>=1:continue
                x=hull(max(-1,z.lo),min(1,z.hi));outside=z.lo<=-1 or z.hi>=1
                v=(1-x.sq());a=v*v*v;b=-6*x*v*v;c=-6+36*x.sq()-30*x.sq().sq()
                ang=((a,x*a),(b/rec[7],(a+x*b)/rec[7]),(c/rec[7]**2,(2*b+x*c)/rec[7]**2))
                for j,(dt,dp) in enumerate(ORDERS):
                    for k in range(3):
                        h=R[dt]*(ang[dp][0]*q[0][k]+ang[dp][1]*q[1][k])
                        Y[j][k]+=hull(min(0,h.lo),max(0,h.hi)) if outside else h
        return Y
