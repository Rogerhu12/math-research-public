"""Broad registered changes of the long shoulder targeted to the obstructing half-turn image."""
import numpy as np
from r885_complete_named_scientific_operands import aid
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate
from r935_long_shoulder_and_shallow_cap_material_for_reach_one_tenth import A,B,Z0


def step(t):
    return t**3*(10+t*(-15+6*t)),30*t*t*(1-t)**2,60*t*(1-t)*(1-2*t)


def bump(F,y):
    v=np.zeros_like(y);vy=v.copy();vyy=v.copy()
    left=(y>=0.)&(y<=A);x=y[left]
    it=(F.height(x)-Z0)/F.dz
    g,gp,gpp=step(it)
    p=F.height(x,1)/F.dz
    v[left]=g;vy[left]=gp*p;vyy[left]=gpp*p*p+gp*F.height(x,2)/F.dz
    right=(y>A)&(y<B)
    t=(y[right]-A)/(B-A);g,gp,gpp=step(t)
    v[right]=1-g;vy[right]=-gp/(B-A);vyy[right]=-gpp/(B-A)**2
    return v,vy,vyy


class BroadSeed:
    def __init__(self,parent,parameters):
        self.parent=parent;self.base=parent.base;self.book=parent.book
        self.parameters=tuple(float(q) for q in parameters)
        if len(self.parameters)!=4:raise ValueError('four broad shape coefficients are required')
    def tag(self):return [self.parent.tag(),'central and turning C2 spatial displacement with a full flat open outer end',self.parameters]
    def original(self,*args):return self.parent.original(*args)
    def added_displacement(self):return self.parent.added_displacement()+sum(map(abs,self.parameters))
    def orbit(self,y,p,beta):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        if not any(self.parameters):return self.parent.orbit(y,p,beta)
        def read():
            cx,rad,extra,up=self.parameters
            v,vy,vyy=bump(self.base,y)
            t=p+beta;c=np.cos(t);s=np.sin(t);z=np.zeros_like(t)
            h=np.stack((c,s,z),axis=-1);hp=np.stack((-s,c,z),axis=-1)
            q=(1-c)**2/4;qp=(1-c)*s/2;qq=(s*s+(1-c)*c)/2
            gain=rad+extra*q
            W=np.array([cx,0.,up])-gain[...,None]*h
            Wp=-extra*qp[...,None]*h-gain[...,None]*hp
            Wpp=(gain-extra*qq)[...,None]*h-2*extra*qp[...,None]*hp
            six=np.stack((v[...,None]*W,vy[...,None]*W,v[...,None]*Wp,
                vyy[...,None]*W,vy[...,None]*Wp,v[...,None]*Wpp),axis=-2)
            return dict(six=self.parent.orbit(y,p,beta)['six']+rotate(six,beta))
        return self.book.unit('finite broad center/radius/asymmetric indentation/elevation, actual complete jets',
            [self.tag(),aid(y),aid(p),float(beta)],read)
