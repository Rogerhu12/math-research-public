"""Complete physical families with an exact zero initial correction as a separate layer."""
from pathlib import Path
from fractions import Fraction
import hashlib
import importlib.util
import json

import numpy as np


def local(name):
    path=Path(__file__).with_name(name+'.py')
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod


def digest(path):
    with Path(path).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def cut(chart,x,width):
    if chart in (1,4):return np.ones_like(x),np.zeros_like(x),np.zeros_like(x)
    if chart in (0,3):t=(x-1)/width+1;rate=1/width
    elif chart in (2,5):t=1-x/width;rate=-1/width
    else:raise ValueError(chart)
    v=np.clip(t,0.,1.)
    return v**3*(10-15*v+6*v*v),30*v*v*(1-v)**2*rate,60*v*(1-v)*(1-2*v)*rate**2


class Family:
    def __init__(self,parent,layer,alpha,method,width=1.):
        self.parent=parent;self.space=parent.space;self.m=parent.m;self.original=parent.original
        self.alpha=Fraction(alpha);self.method=method;self.width=Fraction(width)
        if self.alpha<0 or self.alpha>1 or self.width<=0 or self.width>1:raise ValueError('invalid physical constants')
        if method not in ('zero-time-Legendre','stationary-shoulders'):raise ValueError(method)
        self.controls=layer
        if method=='zero-time-Legendre' and (layer is None or layer.shape!=parent.controls.shape):
            raise ValueError('same radial, angular and time bases required')
        if method=='stationary-shoulders' and layer is not None:raise ValueError('a shoulder blend has no additional field')
        self.identity=dict(kind=method,native=parent.physical,actual_initial_metric=self.original.metric_id,
            time_and_material_domain=parent.identity['source_time_domain'],coefficients=None if layer is None else
            hashlib.sha256(np.ascontiguousarray(layer,dtype='<f8').tobytes()).hexdigest(),
            alpha=[self.alpha.numerator,self.alpha.denominator],width=[self.width.numerator,self.width.denominator],
            source=digest(__file__))
        self.physical=hashlib.sha256(json.dumps(self.identity,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        for key in ('material_radial_nodes','material_angular_nodes','mark','rf','flat','collar','manifest'):
            if hasattr(parent,key):setattr(self,key,getattr(parent,key))

    def delta(self,j,x,u,h):
        x=np.atleast_1d(np.asarray(x,float));u=np.atleast_1d(np.asarray(u,float))
        d=np.zeros((6,len(x),len(u),3))
        if float(h)==0.:return d
        if self.method=='stationary-shoulders':
            a,b,c=[t[:,None,None] for t in cut(j,x,float(self.width))]
            if not (np.any(a) or np.any(b) or np.any(c)):return d
            difference=self.parent.six(j,x,u,0.)-self.parent.six(j,x,u,h)
            d[:]=a*difference
            d[1]+=b*difference[0]
            d[3]+=2*b*difference[1]+c*difference[0]
            d[4]+=b*difference[2]
            return d
        s=self.space
        phi=self.parent.rate*float(h)
        co,si=np.cos(phi),np.sin(phi)
        rotate=np.array([[co,-si,0.],[si,co,0.],[0.,0.,1.]])
        time=s.time([h])[0]-((-1.)**np.arange(len(self.controls)))
        radial=s.factors(j,x)
        B=self.parent.basis
        angular=[B.angular(u-phi,s.modes,i) for i in range(3)]
        coeff=np.tensordot(time,self.controls,axes=(0,0))
        for k,(a,b) in enumerate(B.JET):
            d[k]=np.einsum('xr,uk,rkc->xuc',radial[a],angular[b],coeff,optimize=True)@rotate.T
        return d

    def six(self,j,x,u,h):
        base=self.parent.six(j,x,u,h)
        if float(h)==0. or not self.alpha:return base
        return base+float(self.alpha)*self.delta(j,x,u,h)


def load_family(definition,original_factory,actual_field,old_reference,old_parent,*native_inputs):
    meta=json.loads(Path(definition).read_bytes())
    parent=local('3f95_r262_frozen_discovery_family').load_family(original_factory,actual_field,old_reference,old_parent,*native_inputs)
    if digest(actual_field)!=meta['parent_archive'] or parent.physical!=meta['parent_physical']:
        raise ValueError('foreign underlying complete surface')
    control=None
    if meta['method']=='zero-time-Legendre':
        price=Path(definition).parent/meta['layer_file']
        if digest(price)!=meta['layer_archive']:raise ValueError('wrong physical layer archive')
        with np.load(price,allow_pickle=False) as z:
            control=z['direction']
            if (str(z['base'])!=parent.identity['full_coefficients'] or
                str(z['direction_sha'])!=hashlib.sha256(control.astype('<f8').tobytes()).hexdigest()):
                raise ValueError('wrong layer parent or controls')
    f=Family(parent,control,Fraction(*meta['alpha']),meta['method'],Fraction(*meta['width']))
    if f.physical!=meta['physical']:raise ValueError('family definition changed')
    return f
