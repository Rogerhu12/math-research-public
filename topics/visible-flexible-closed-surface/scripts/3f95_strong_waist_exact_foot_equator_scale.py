"""Enlarge the two-sided equatorial belt by its measured material length deficit."""
import argparse
from functools import lru_cache
from importlib import import_module
import json
from pathlib import Path

import numpy as np

O = import_module('3f95_strong_waist_foot_closed_observer')
D = O.D


class Family:
    def __init__(self, parent, strength=1., width=.66, nodes=384):
        if not 0. < width <= 1. or not 0. < strength <= 1. or nodes < 60 or nodes % 6:
            raise ValueError('correction parameters')
        self.base = parent
        self.original, self.m, self.rb = parent.original, parent.m, parent.rb
        self.flat, self.rf, self.width, self.bs = parent.flat, parent.rf, parent.width, parent.bs
        self.strength, self.belt, self.nodes = strength, width, nodes
        self.identity = dict(parent=parent.physical, parent_identity=parent.identity,
                             metric=self.original.metric_id, source=D.C.sha(__file__),
                             construction='physical latitude scale; uniform circumferential quadrature at equator',
                             strength=strength.hex(), belt=width.hex(), nodes=nodes)
        self.physical = D.S.identity(self.identity)

    @lru_cache(maxsize=80)
    def factor(self, h):
        # The finite equispaced sum defines the actual position for every h.
        x = np.array([0.])
        u = 2*np.pi*np.arange(self.nodes)/self.nodes
        tangent = self.base.six(0,x,u,h)[2,0]
        circle_speed = np.linalg.norm(tangent,axis=-1).mean()
        target = np.sqrt(self.original.geometry(0,x,np.array([0.]))[0][0,0,1,1])
        return self.strength*(target/circle_speed-1.)

    def six(self,j,x,u,h=0.):
        x, u = np.atleast_1d(x), np.atleast_1d(u)
        z = self.base.six(j,x,u,h)
        if j not in (0,5):
            return z
        # Signed x reverses at the same equator on its opposite half.
        # Smootherstep has two zero derivatives on both boundaries.
        v = 1-x if j == 0 else x
        a = np.clip((v-1+self.belt)/self.belt,0.,1.)
        dw = (1 if j == 5 else -1)*30*a**2*(1-a)**2/self.belt
        ddw = 60*a*(1-a)*(1-2*a)/self.belt**2
        scale = self.factor(float(h))*np.stack((a**3*(10+a*(-15+6*a)),dw,ddw))
        return z+D.S.multiply(z,scale)


def run(field, exterior, previous, cache, nr, nu, nt):
    core=O.T.B.Family(field,exterior,cache=cache)
    parent=core
    for archive in previous:
        parent=D.Family(parent,archive)
    bodies=[Family(parent,s,w) for s,w in ((.5,.66),(1.,.66),(1.,.85),(1.,.50))]
    us=2*np.pi*(np.arange(nu)+.413)/nu
    xs=np.unique(np.r_[0.,(np.arange(nr)+.293)/nr,.045,.979,1.])
    hs=np.linspace(0,np.pi/3,nt)
    maxes=np.zeros((len(bodies)+1,2))
    for j in (0,5):
        g=parent.original.geometry(j,xs,us)[0]
        for h in hs:
            z=parent.six(j,xs,us,float(h));m,k=O.measure(z,g)
            maxes[0]=np.maximum(maxes[0],(np.max(m),np.max(abs(k))))
            for i,body in enumerate(bodies):
                z1=body.six(j,xs,us,float(h));m,k=O.measure(z1,g)
                maxes[i+1]=np.maximum(maxes[i+1],(np.max(m),np.max(abs(k))))
    rows=[dict(physical=parent.physical,gram=maxes[0,0],curvature=maxes[0,1])]
    for j,body in enumerate(bodies):
        material=D.W.material(*D.W.witnesses(body))
        rows.append(dict(physical=body.physical,width=body.belt,strength=body.strength,
                         gram=maxes[j+1,0],curvature=maxes[j+1,1],material=material,
                         scales=[body.factor(0.),body.factor(np.pi/3)]))
    print(json.dumps(dict(stage='equatorial-physical-belt',charts=[0,5],grid=[nr,nu,nt],g=parent.original.metric_id,rows=rows)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('field','exterior','cache'):
        p.add_argument(name,type=Path)
    p.add_argument('previous',type=Path,nargs='+')
    p.add_argument('--grid',nargs=3,type=int,default=[39,85,11])
    a=p.parse_args();run(a.field,a.exterior,a.previous,a.cache,*a.grid)
