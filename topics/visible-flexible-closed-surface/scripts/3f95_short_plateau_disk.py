"""Evaluate the full physical C4 cap approved by the plateau-disk bound."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial

spec=importlib.util.spec_from_file_location('sector',Path(__file__).with_name('3f95_short_developable_disk.py'))
sector=importlib.util.module_from_spec(spec);spec.loader.exec_module(sector)
P=Polynomial([0,0,0,0,2.5,-3,1])


def angle_jets(q,d,e,a):
    q=np.asarray(q)
    k=a/(d-e);s=np.clip(q/e,0,1);u=np.clip((d-q)/e,0,1)
    left=q<e;right=q>d-e
    zero=np.zeros_like(q)
    theta=np.where(left,k*e*P(s),np.where(right,a-k*e*P(u),k*(q-e/2)))
    first=np.where(left,k*P.deriv()(s),np.where(right,k*P.deriv()(u),k))
    second=np.where(left,k/e*P.deriv(2)(s),np.where(right,-k/e*P.deriv(2)(u),zero))
    third=np.where(left,k/e**2*P.deriv(3)(s),np.where(right,k/e**2*P.deriv(3)(u),zero))
    return theta,first,second,third


def displacement(q,d,e,a):
    qr=np.maximum(q,0)
    c0=np.zeros_like(q);z0=np.zeros_like(q)
    for l,h in zip((0,e,d-e),(e,d-e,d)):
        dx=np.clip(qr-l,0,h-l)
        pos=l+dx[:,None]*(1+sector.gn)/2
        theta=angle_jets(pos,d,e,a)[0]
        c0+=dx/2*((np.cos(theta)-1)@sector.gw);z0+=dx/2*(np.sin(theta)@sector.gw)
    rem=np.maximum(qr-d,0)
    c0+=rem*(np.cos(a)-1);z0+=rem*np.sin(a)
    theta,one,two,three=angle_jets(q,d,e,a)
    cs,sn=np.cos(theta),np.sin(theta)
    return (np.array([c0,cs-1,-sn*one,-cs*one**2-sn*two,sn*one**3-3*cs*one*two-sn*three]),
            np.array([z0,sn,cs*one,-sn*one**2+cs*two,-cs*one**3-3*sn*one*two+cs*three]))


def endpoint(config,u,extrapolate=False):
    e=config['epsilon']
    if not 0<2*e<config['width']:raise ValueError('Empty constant-speed interval')
    return sector.endpoint(config,u,lambda q,d,a,extras: displacement(q,d,e,a),extrapolate)


def make_ends(parent):
    class Plateaus(parent):
        def right(self,u):return endpoint(self.port,u)
    return Plateaus


def configuration(height=1.02,angle=-1.48):
    return dict(schema='three-S5-speed-plateau-sectors',radius=1.04,chord=.523,width=.245,
                epsilon=.012,angle=angle,height=height,axis=np.pi/3,cylindricalRadialPVA=[[[0.]]*3]*3)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('out',type=Path)
    p.add_argument('--height',type=float,default=1.02);p.add_argument('--angle',type=float,default=-1.48)
    a=p.parse_args();conf=configuration(a.height,a.angle)
    a.out.write_text(json.dumps(conf,separators=(',',':'))+'\n')
    u=np.arange(8192)*2*np.pi/8192
    jet=endpoint(conf,u)
    V,U=jet[1,0],jet[0,1]
    print(json.dumps(dict(verticalRange=[float(jet[0,0,:,2].min()),float(jet[0,0,:,2].max())],
        third=float(2*np.mean(jet[0,0,:,2]*np.cos(3*u))),
        E=float(np.max(abs((V*V).sum(axis=1)-1))),F=float(np.max(abs((V*U).sum(axis=1)))),
        G=float(np.max(abs((U*U).sum(axis=1)-conf['radius']**2)))),indent=2))
