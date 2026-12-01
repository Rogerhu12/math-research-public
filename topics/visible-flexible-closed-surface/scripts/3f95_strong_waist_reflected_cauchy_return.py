"""Extend an actual two-sided Cauchy front into a closed six-chart family."""
import argparse
from importlib import import_module
import json
from pathlib import Path

import numpy as np

E = import_module('3f95_strong_waist_explicit_space_closed')
W = E.W
P = W.P


class ReflectedReturn:
    def __init__(self, incoming, left, edge):
        self.incoming = incoming
        self.base = incoming.base
        for key in ('original','m','rb','flat','rf','width','bs','gamma','times','k','v'):
            setattr(self,key,getattr(incoming,key))
        if not 0 <= left < edge < 1 or edge < self.v[0]:
            raise ValueError('return needs a supported Cauchy edge and a positive return width')
        self.end, self.full = float(left), float(edge)
        self.identity = dict(source=P.C.D.C.sha(__file__), incoming=incoming.identity,
                             target=self.original.metric_id, exterior=self.base.physical,
                             left=self.end.hex(),edge=self.full.hex())
        self.physical=P.C.D.S.identity(self.identity)

    def jets(self,j,v,u,h):
        x = 1-v if j==0 else v
        z = self.incoming.cauchy.six(j,x,u,h)
        q = W.F.physical_six(self.incoming.curves(float(h))[j],v,u)
        if j==0:q[[1,4]] *= -1
        q[:,v==1] = 0
        return z+q

    def six(self,j,x,u,h=0.):
        x,u = np.atleast_1d(x),np.atleast_1d(u)
        if len(x)>5:
            return np.concatenate([self.six(j,x[n:n+5],u,h) for n in range(0,len(x),5)],axis=1)
        z = self.base.six(j,x,u,h)
        if j not in (0,5):return z
        sign = -1 if j==0 else 1
        v = 1-x if j==0 else x
        keep = v>=self.full
        if keep.any():z[:,keep] = self.jets(j,v[keep],u,h)
        ret = (self.end<v)&~keep
        if not ret.any():return z
        y = v[ret]
        scale = (1-self.full)/3
        tau = np.tanh((self.full-y)/scale)
        speed = 1-tau**2
        delta = np.zeros_like(z[:,ret])
        # Reflection weights match the value, first derivative and second derivative
        # since sum(a*(-d)**k)=1 for k=0,1,2. The bounded map has zero 2nd derivative at 0.
        for d,a in ((1,6),(2,-8),(3,3)):
            arg=self.full+d*scale*tau
            qq=self.jets(j,arg,u,h)-self.base.six(j,(1-arg if j==0 else arg),u,h)
            s=(-d*speed)[:,None,None]
            ss=(-2*sign*d*speed*tau/scale)[:,None,None]
            qq[3] = qq[3]*s*s+qq[1]*ss
            qq[[1,4]] *= s
            delta+=a*qq
        L=self.full-self.end
        t=(y-self.end)/L
        w=np.stack((t**3*(10+t*(-15+6*t)),sign*30*t**2*(1-t)**2/L,
                    60*t*(1-t)*(1-2*t)/L**2))
        z[:,ret]+=P.C.D.S.multiply(delta,w)
        return z


def build(kind,inputs):
    if kind=='explicit':
        if len(inputs)!=1:raise ValueError('provide the explicit space front directory')
        return E.load_family(*inputs,degree=64,nt=5,full=.94)
    if len(inputs)!=5:raise ValueError('provide the original four inputs and the fitted front directory')
    return E.D.load_family(*inputs,degree=96,nt=9,full=.973)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('kind',choices=('explicit','reaction'))
    p.add_argument('inputs',nargs='+',type=Path)
    p.add_argument('--left',type=float,default=0.)
    p.add_argument('--edges',nargs='+',type=float,required=True)
    p.add_argument('--grid',type=int,nargs=3,default=(26,41,11))
    o=p.parse_args()
    front=build(o.kind,o.inputs)
    for edge in o.edges:
        f=ReflectedReturn(front,o.left,edge)
        print(json.dumps(E.whole(f,o.grid)),flush=True)
