"""Open only the frozen angularly invariant metric on the central interval."""
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.interpolate import BSpline
from c9e73f4a_first_gram import cut

class CentralMetric:
    def __init__(self,folder):
        raw=(folder/'frozen-reference.json').read_bytes()
        METRIC="58e84798d9deebccd08a8730ee0c3e7e1c1ef11b10f4c0dfc09f98e5519ec686"
        if hashlib.sha256(raw).hexdigest()!=METRIC:raise ValueError('reference identity')
        d=json.loads(raw);k=np.array(d['metric_knots'])
        co=np.eye(len(k)-4)[:,2:-3];n=co.shape[1];sp=BSpline(k,co,3)
        v=np.asarray(d['coordinates_and_fixed_metric'])
        self.ch=SimpleNamespace(R=sp,nr=n,hard=d['fixed_flat_reference'],transition=d['gate_end'],flat=k[0],L=d['meridian_scale'],rho=d['cap_rho'],fixed_radius=d['physical_arclength_radius_approximation'])
        self.f=SimpleNamespace(ref=BSpline(k,co@np.stack((v[-2*n:-n],v[-n:]),axis=1),3))
    def newprofiles(self,v):
        c=self.ch;v=np.asarray(v);w,wp,_=cut(v,c.flat,.91);z=self.f.ref(np.clip(v,c.flat,1.));dz=self.f.ref(np.clip(v,c.flat,1.),1)
        z=z*(v>=c.flat)[...,None];dz=dz*(v>=c.flat)[...,None]
        lin=c.rho+c.L*(1-v);r=lin+w*(c.fixed_radius-lin)+z[...,0];rv=-c.L*(1-w)+wp*(c.fixed_radius-lin)+dz[...,0]
        if v.min()<0 or v.max()>.9:raise ValueError('reduced target interval')
        h,hp,_=cut(v,c.hard,c.transition);ah=1.-h
        return c.L+ah*z[...,1],h*c.fixed_radius+ah*r,ah*dz[...,1]-hp*z[...,1],hp*(c.fixed_radius-r)+ah*rv

if __name__=='__main__':
    import argparse,importlib
    p=argparse.ArgumentParser();p.add_argument('metric',type=Path);p.add_argument('out',type=Path);a=p.parse_args()
    m=importlib.import_module('199e704e_normal_waist_sleeve')
    m.pub.gc.base.Collar=CentralMetric
    r,L,profile,d=m.radial(a.metric,.224,40,.8,1.18);d['waist_perimeter_radius']=r
    keys=['arc_start','arc_end','radius_knots','radius_accel','waist_perimeter_radius']
    np.savez_compressed(a.out,**{k:d[k] for k in keys})
    print(hashlib.sha256(a.out.read_bytes()).hexdigest())
