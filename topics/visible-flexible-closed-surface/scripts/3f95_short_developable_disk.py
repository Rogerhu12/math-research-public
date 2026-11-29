"""Exact Euclidean disk with three rolling sectors and its physical two-jet outlet."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial


smooth=Polynomial([0,0,0,0,35,-84,70,-20])
gn,gw=np.polynomial.legendre.leggauss(32)


def profile(q,width,angle):
    t=np.clip(q/width,0,1);interior=(q>0)&(q<width)
    return [angle*smooth(t)]+[angle*smooth.deriv(d)(t)/width**d*interior for d in range(1,4)]


def displacement(q,width,angle,secondary=None):
    pars=[(width,angle)]+list(secondary or [])
    cuts=np.unique([0.]+[w for w,_ in pars])
    clipped=np.maximum(q,0)
    c0=np.zeros_like(q);z0=np.zeros_like(q)
    for l,h in zip(cuts,cuts[1:]):
        delta=np.clip(clipped-l,0,h-l)
        pos=l+delta[:,None]*(1+gn)/2
        theta=sum(amp*smooth(np.clip(pos/w,0,1)) for w,amp in pars)
        c0+=(delta/2)*((np.cos(theta)-1)@gw)
        z0+=(delta/2)*(np.sin(theta)@gw)
    remain=np.maximum(0,clipped-cuts[-1])
    full=sum(amp for w,amp in pars)
    c0+=remain*(np.cos(full)-1);z0+=remain*np.sin(full)
    theta,first,second,third=np.sum([profile(q,w,a) for w,a in pars],axis=0)
    sn,cs=np.sin(theta),np.cos(theta)
    c=[c0,cs-1,-sn*first,-cs*first**2-sn*second,sn*first**3-3*cs*first*second-sn*third]
    z=[z0,sn,cs*first,-sn*first**2+cs*second,-cs*first**3-3*sn*first*second+cs*third]
    return np.array(c),np.array(z)


def endpoint(config,u,displacer=displacement,extrapolate=False):
    R,b,d,ang,z0,axis=[config[k] for k in ('radius','chord','width','angle','height','axis')]
    if (2*b<=R and not extrapolate) or d<=0 or sum(abs(v) for _,v in [(d,ang)]+list(config.get('secondary',[])))>=np.pi/2:
        raise ValueError('Overlapping or nonmonotone projected cylindrical sectors')
    u=np.asarray(u)
    out=np.zeros((3,3,len(u),3))
    out[0,0,:,0]=R;out[0,0,:,2]=z0;out[0,1,:,1]=R;out[0,2,:,0]=-R
    out[1,0,:,0]=1;out[1,1,:,1]=1;out[1,2,:,0]=-1
    for sector in range(3):
        phi=u-axis-sector*2*np.pi/3
        c,s=np.cos(phi),np.sin(phi)
        q=R*c-b;qu=-R*s;quu=-R*c
        cc,zz=displacer(q,d,ang,config.get('secondary'))
        for a in range(3):
            v=c**a
            v1=-s*a*c**max(0,a-1)
            v2=a*(a-1)*c**max(0,a-2)*s*s-a*c**a
            for j,h in enumerate((cc,zz)):
                terms=(h[a]*v,h[a+1]*qu*v+h[a]*v1,
                       (h[a+2]*qu*qu+h[a+1]*quu)*v+2*h[a+1]*qu*v1+h[a]*v2)
                for b0,val in enumerate(terms):
                    if j==0:
                        out[a,b0,:,0]+=val*c;out[a,b0,:,1]-=val*s
                    else:out[a,b0,:,2]+=val
    return out


def make_ends(parent):
    class DevelopableEndpoints(parent):
        def right(self,u):
            return endpoint(self.port,u)
    return DevelopableEndpoints


def make(config_path,angle,height,radius,axis,chord=.68,width=.35):
    con=dict(schema='three-disjoint-S7-cylindrical-caps',radius=radius,chord=chord,width=width,
             angle=angle,height=height,axis=axis,cylindricalRadialPVA=[[[0.]]*3]*3)
    config_path.write_text(json.dumps(con,separators=(',',':'))+'\n')
    u=np.arange(8192)*2*np.pi/8192
    jet=endpoint(con,u)
    return dict(configSHA=hashlib.sha256(config_path.read_bytes()).hexdigest(),
                verticalThird=2*np.mean(jet[0,0,:,2]*np.cos(3*u)),
                verticalRange=[float(jet[0,0,:,2].min()),float(jet[0,0,:,2].max())],
                maxPrincipalBound=abs(angle)*2.1875/width,minimumHorizontalSecant=np.cos(angle))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('out',type=Path);p.add_argument('--angle',type=float,default=-.90)
    p.add_argument('--height',type=float,default=.94);p.add_argument('--radius',type=float,default=1.04)
    p.add_argument('--axis',type=float,default=np.pi/3);p.add_argument('--chord',type=float,default=.68)
    p.add_argument('--width',type=float,default=.35)
    a=p.parse_args();print(json.dumps(make(a.out,a.angle,a.height,a.radius,a.axis,a.chord,a.width),indent=2))
