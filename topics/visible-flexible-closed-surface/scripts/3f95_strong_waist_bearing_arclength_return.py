"""Whole physical return response using a cut-off in signed meridian arclength."""
from pathlib import Path
import hashlib
import importlib.util
import json
import numpy as np

_name='3f95_strong_waist_two_bearing_rims_family'
_spec=importlib.util.spec_from_file_location(_name,Path(__file__).with_name(_name+'.py'))
P=importlib.util.module_from_spec(_spec);_spec.loader.exec_module(P)
class Family(P.Family):
    def __init__(self,manifest,width=.6,exponent=3.):
        super().__init__(manifest);self.width=width;self.exponent=exponent
        if not 0<width<self.edges[-1]/2:raise ValueError('the two return windows overlap')
        self.identity=dict(original=self.identity,width=width,exponent=exponent,return_mask='physical-meridian-arclength',
                           source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
        self.physical=hashlib.sha256(json.dumps(self.identity,sort_keys=True).encode()).hexdigest()
    def transported(self,j,x,t):
        top=self.coefficients(-1,t)[-1,0];bottom=self.coefficients(1,t)[-1,0]
        er=np.zeros_like(top);er[0,1]=er[1,2]=1
        ez=np.zeros_like(top);ez[2,0]=1
        A=(top+bottom)/2-self.r0*er;B=(top-bottom)/(2*self.z0)-ez
        r,z=np.moveaxis(self.profile(j,x),1,0)
        return (r[...,None,None]*er+z[...,None,None]*ez+
                P.power(r/self.r0,self.exponent)[...,None,None]*A+P.product(z,r/self.r0)[...,None,None]*B)
    def rows(self,j,x,t):
        out=self.transported(j,x,t)
        fixed=np.zeros(len(x),bool)
        if j in (0,5):
            sign=-1 if j==0 else 1;v=1-x if j==0 else x
            fixed=v>=P.END
            if fixed.any():out[:,fixed]=self.native(sign,v[fixed],t)*np.array([1,sign,1])[:,None,None,None]
        if np.all(fixed):return out
        l=1-P.END if j==0 else 0.;r=P.END if j==5 else 1.
        s=self.edges[j]+self.arcs[j](np.clip(x,l,r))[0]
        profile=self.profile(j,x);speed=np.hypot(*profile[1]);sx=np.sum(profile[1]*profile[2],axis=0)/speed
        for side in (-1,1):
            dist=s if side<0 else self.edges[-1]-s
            use=(~fixed)&(dist<self.width)
            if not use.any():continue
            jj=0 if side<0 else 5;xe=1-P.END if side<0 else P.END
            x0=np.array([xe]);base=self.transported(jj,x0,t)[:,0]*np.array([1,side,1])[:,None,None]
            gap=self.coefficients(side,t)[-1]-base
            p=self.profile(jj,x0)[:,:,0];ws=np.hypot(*p[1]);wss=side*np.dot(p[1],p[2])/ws
            gap[1]/=ws;gap[2]=(gap[2]-wss*gap[1])/ws**2
            z=1-dist[use]/self.width
            z1=side*speed[use];z2=side*sx[use]
            h=[P.hpoly(z,d)*np.array([self.width**(k-d) for k in range(3)])[:,None] for d in range(3)]
            w=[h[0],h[1]*z1,h[2]*z1**2+h[1]*z2]
            for d in range(3):out[d,use]+=np.einsum('ix,ick->xck',w[d],gap)
        return out
