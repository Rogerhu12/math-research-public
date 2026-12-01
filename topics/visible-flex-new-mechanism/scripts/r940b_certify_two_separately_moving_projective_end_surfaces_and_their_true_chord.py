"""Directed values of both separately deformed projective end surfaces and their material and image separation."""
from fractions import Fraction as Q
from math import atan2,pi,isqrt
import numpy as np
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import (
    I,F,Body,box,SCALE,ceiling_sqrt,squared_lower,true_diameter)
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import edges
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from scipy.spatial.distance import pdist
from r940b_two_independent_physical_legs_from_actual_integrable_projective_trajectories import CROSS


class Endpoint(Body):
    def __init__(self,base,others,co,side):
        self.base=base;self.others=others
        self.maxk=max(1,base.maxk,*(o.maxk for o in others))
        co=np.asarray(co).reshape(2,2,-1)[side,0]
        p=4*len(others)
        self.mix=[[F(z) for z in row] for row in co[:p].reshape(-1,4)]
        self.free=[[F(z) for z in row] for row in co[p:].reshape(10,3)]

    def radial(self,l,r):
        z=I(l,r);length=(1-z.sq()).sqrt()
        return z,length,[b.radial(l,r) for b in (self.base,*self.others)]

    def position(self,rad,trig):
        z,length,rows=rad
        n=[length*trig[1][0],length*trig[1][1],z]
        basis=[I(1),*n,*[n[i].sq() if i==j else n[i]*n[j] for i,j in CROSS]]
        x=self.base.position(rows[0],trig);y=x.copy()
        for coeff,b,r in zip(self.mix,self.others,rows[1:],strict=True):
            a=sum(p*v for p,v in zip(coeff,basis[:4],strict=True))
            if a.a==a.b==0:continue
            dest=b.position(r,trig)
            y=[box((v+a*(w-old)).a,(v+a*(w-old)).b) for v,w,old in zip(y,dest,x,strict=True)]
        for i in range(3):
            v=y[i]+sum(row[i]*w for row,w in zip(self.free,basis,strict=True))
            y[i]=box(v.a,v.b)
        return y


def tag(n):
    z=max(Q(-1),min(Q(1),F(n[2])))
    p=Q(round(atan2(n[1],n[0])*2**30/(2*pi)),2**30)
    return z,p


def certified(pair,body,c,cfg):
    a,b=[x.state(np.pi,c,False) for x in pair];x=a.X[:,0];y=b.X[:,0]
    D,active=true_diameter(body[0],*cfg['diameter_cells'])
    reg=registration(x,y,rounds=cfg['rounds']);reports=[]
    for v in reg['components']:
        w=[F(f) for f in v['weights']];w=[z/sum(w) for z in w]
        xx=[];yy=[];tags=[];error=Q(0)
        for i in v['indices']:
            z,p=tag(a.labels[i])
            A=body[0].point(z,p);B=body[1].point(z,p-Q(1,2));tags.append([str(z),str(p)])
            for arr,pt in ((xx,A),(yy,B)):arr.append([(j.a+j.b)/2 for j in pt])
            error=max(error,sum(ceiling_sqrt(sum(((u.b-u.a)/2)**2 for u in pt)) for pt in (A,B)))
        h=squared_lower(xx,yy,w,v['parity'])
        lower=max(Q(0),Q(isqrt(h.numerator*SCALE**2//h.denominator),SCALE)-error)
        reports.append(dict(parity=v['parity'],lower=str(lower),position_error=str(error),tags=tags,weights=list(map(str,w))))
    ix=edges(np.argmax(pdist(y)),len(y));zz=[tag(b.labels[k]) for k in ix]
    left,right=[body[1].point(z,p) for z,p in zz]
    sq=sum((u-w).sq().a for u,w in zip(left,right,strict=True))
    terminal=Q(isqrt(sq.numerator*SCALE**2//sq.denominator),SCALE)
    gap=max(Q(0),(terminal-D)/2)
    return dict(diameter_upper=str(D),active_initial_cells=active,material_components=reports,
        material_lower_over_true_initial_diameter=str(min(Q(m['lower']) for m in reports)/D),
        terminal_chord=str(terminal),terminal_labels=[[str(a),str(b)] for a,b in zz],unlabelled_gap=str(gap))
