"""Directed continuation and full short-chord estimates after the W585 arm surgery."""
import importlib.util
import json
import math
from pathlib import Path
from mpmath import iv
spec=importlib.util.spec_from_file_location('donors',Path(__file__).with_name('3f95_short_rigid_donor_bounds.py'))
donor=importlib.util.module_from_spec(spec);spec.loader.exec_module(donor)


def verify():
    prior=donor.bounds();iv.dps=52;I=iv.mpf
    s=I('.4');d=I('.006');h=I('.04');k=I('.63');p=I('.01')
    f0=1+p*s**4;v0=4*p*s**3;c0=12*p*s*s
    slope=(4-c0)/d
    f1=f0+v0*d+c0*d*d/2+slope*d**3/6;v1=v0+c0*d+slope*d*d/2
    mu=iv.sqrt(4/f1);cs=(iv.exp(mu*h)+iv.exp(-mu*h))/2;sn=(iv.exp(mu*h)-iv.exp(-mu*h))/2
    f=f1*cs+v1*sn/mu;v=f1*mu*sn+v1*cs
    M=f/iv.sqrt(k*k-v*v);K=mu**2*M
    assert slope*f0>4*v1
    dr=(f-1)/k;nv=v/k
    zi=I(prior['dz'][1])+(d+h)*(1-iv.sqrt(1-nv*nv))
    tau=iv.sqrt(I('.12'))*s*s/2+mu*(d+h)
    R=(iv.pi/3)/(iv.sin(iv.pi/3)*iv.cos(iv.pi/6))
    h0=I('.9029')*iv.cos(iv.pi/6)
    support=h0*iv.sqrt(1-tau*tau-nv*nv)-R*tau-(s+d+h)*nv-dr
    assert K<I('6.8') and dr<I('.007') and support>I('.4')
    e=I(prior['offset'][1]);length=I(prior['metric_norm'][1])
    assert dr<e and f<length
    chord=I('.2301');dd=chord+2*e;x=I('6.25')*dd/2
    B=iv.atan2(x,iv.sqrt(1-x*x))/x
    short=length*B*(chord+2*iv.sqrt(e*e+zi*zi))
    assert short<iv.pi/I('8.65')
    rr=R+e;H=s+d+h
    assert rr*rr+H*H<I('1.915')**2 and (I('2.194')+rr)**2+(I('.233')+H)**2<I('3.830')**2
    return {n:[math.nextafter(float(z.a),-math.inf),math.nextafter(float(z.b),math.inf)] for n,z in dict(f=f,fp=v,mu=mu,M=M,curvature=K,dr=dr,heightDeficit=zi,normalZ=nv,support=support,completeShortGeodesic=short).items()}

if __name__=='__main__':print(json.dumps(verify(),indent=2))
