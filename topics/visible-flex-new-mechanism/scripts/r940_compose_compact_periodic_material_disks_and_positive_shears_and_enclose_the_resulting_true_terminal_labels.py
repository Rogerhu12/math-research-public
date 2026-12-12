"""Compose the certified periodic spacetime disk changes and the genuine monotone material shears."""
from fractions import Fraction
from math import isqrt
import numpy as np
import attained_both_positive_material_layers as chart
import certified_changed_label_positions as old
from compact_metric_identity_patches import DEN as PATCH_DEN,observe,valid

Q=2**52
F=Fraction


class Clock(list):
    def __init__(self, layers, patches):
        super().__init__(layers)
        self.patches=patches


def material(q,t,clock,nodes):
    patch=getattr(clock,'patches',())
    y,J=observe(q,t,patch)
    R=chart.material_jet(y,t,clock,nodes,1)
    R[:,1:3]=J@R[:,1:3]
    return R


def physical(K,times,den,q,t,clock,nodes):
    j,w=chart.at(t,times);C=((1-w)*K[j]+w*K[j+1])/den
    R=material(q,t,clock,nodes);jet=chart.parent.geom.Basis(R[:,0]%1,*chart.SH,1).jets(C)
    jet[:,1:3]=R[:,1:3]@jet[:,1:3]
    return jet


def endpoint(q,clock,den):
    points=[[F(float(v)) for v in row] for row in q];err=[F(0)]*len(q)
    for a in getattr(clock,'patches',()):
        if not valid(a,[]):raise ArithmeticError('invalid positive patch specification')
        p=[F(float(x)) for x in a['q']];R=F(float(a['radius']));T=F(float(a['time_radius']))
        t0=F(float(a['time']));w=1-((1-t0)/T)**2
        if w<=0:continue
        w=w**4
        M=[[F(int(x),PATCH_DEN) for x in row] for row in a['matrix']]
        U=1+2*w*sum(abs(v) for row in M for v in row)
        for j,y in enumerate(points):
            d=[v-b for v,b in zip(y,p)];d=[x-round(x) for x in d];h=1-sum(x*x for x in d)/R**2
            loss=F(0)
            if h>0:
                val=[y[i]+w*h**4*sum(x*v for x,v in zip(r,d)) for i,r in enumerate(M)]
                for i,v in enumerate(val):
                    x,e=old.round_near(v,Q);y[i]=x%1;loss=max(loss,e)
            err[j]=U*err[j]+loss
    for layer in clock:
        for dim,c in enumerate(layer[-1]):
            U=1+old.lipschitz(c,den)
            for j,y in enumerate(points):points[j],e=old.shear(y,c,den,dim);err[j]=U*err[j]+e
    return [[float(v) for v in row] for row in points],err


def endpoint_prices(K,den,clock,chart_den,guards,cap):
    old.cert.DEN=den;L=old.world_lip(K[-1],den);out=[]
    for g in guards:
        q=g['q'];p,errors=endpoint(q,clock,chart_den);w=np.asarray(g['weights'],dtype=np.int64)
        X=[old.cert.exact_point(K[0],v) for v in q];Y=[old.cert.exact_point(K[-1],v) for v in p]
        e=L*max(errors,default=F(0));v=max(F(0),old.macros.rigorous(X,Y,w,g['sign'])-e);s=v/cap
        out.append(dict(sign=g['sign'],absolute=[v.numerator,v.denominator],ratio=[s.numerator,s.denominator],maximum_position_error=float(e)))
    return out
