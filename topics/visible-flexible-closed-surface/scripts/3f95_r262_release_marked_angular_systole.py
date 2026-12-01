"""Release the R461 endpoint systole obstruction by a physical radial graph perturbation."""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from importlib import import_module
from pathlib import Path
import numpy as np

K=import_module('3f95_r262_angular_systole_certificate')
Y=K.Y
S,I,rat=K.S,K.I,K.rat
EXPECTED='93b111b587060a1b09e5738d0c5945dd656b836055b71752f0874fbbff770b87'


class OtherTime:
    """An exact endpoint swap, only for the two physical endpoint consumers."""
    def __init__(self,space):
        self.space=space
        self.ks=space.ks
    def temporal(self,which,count):
        if count or which not in (0,1):raise ValueError('expected an endpoint')
        return self.space.temporal(1-which,0)
    def radial(self,q,ct):
        return self.space.radial(q,ct)


class ReversedComparison:
    """Initial calibration on all charts versus the modified terminal trial circle."""
    def __init__(self,original,amount,x0):
        self.base=original
        self.amount=amount
        self.x0=x0
        self.correct=OtherTime(original.correct)
        self.difference=object()
        self.trial_inner_q=original.mer.pick(original.mer.inner,x0,x0)
    def __getattr__(self,name):return getattr(self.base,name)
    def marker(self,j,sub,half,n,end,points):
        return self.base.marker(j,sub,half,n,1-end,points)
    def correction(self,space,qs,qp,az,which):
        if space is self.correct and which==1:
            return self.base.correction(self.base.correct,qs,qp,az,0)
        # K.run queries the modified source and the end-source tangent
        # difference only at the literal reference circle. The full-grid
        # calibration always uses the unmodified original initial surface.
        q=self.base.mer
        anchor=(q.a+q.flat+self.trial_inner_q)/q.length
        if len(qs)!=1 or qs[0].l!=anchor.l or qs[0].h!=anchor.h:
            raise ValueError('the trial-circle formula only holds at its assigned radial point')
        if space is self.correct and which==0:
            v,u=self.base.correction(self.base.correct,qs,qp,az,1);offset=rat(self.amount)
        elif space is self.difference and which==0:
            v,u=self.base.correction(self.base.difference,qs,qp,az,0)
            v,u=Y.mul(v,-1),Y.mul(u,-1);offset=rat(-self.amount)
        else:raise ValueError('unexpected endpoint role')
        u=list(u);u[1]+=offset
        return v,u


def terminal_rank(shape,amount,n,nr):
    """Uniform immersion throughout the bracket on the sole changed chart."""
    upper_v=rat(abs(amount)*Q(75,4));upper_u=rat(abs(amount))
    lowest=1e100;mass=Q()
    for half in (0,1):
        for k in range(0,nr,8):
            sub=[(Q(1,2)+Q(i,2*nr),Q(1,2)+Q(i+1,2*nr)) for i in range(k,min(k+8,nr))]
            v,u=K.endpoint(shape,2,sub,half,n,1)
            area=S.norm2(S.cross(v,u)).sqrt()
            slack=area-upper_v*S.norm2(u).sqrt()-upper_u*S.norm2(v).sqrt()-upper_v*upper_u
            lowest=min(lowest,float(np.min(slack.l)))
            mass+=sum(b-a for a,b in sub)
    if mass!=1 or lowest<=0:raise ArithmeticError(('own terminal rank',mass,lowest))
    return lowest


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for s in ('factory','field','exterior','reference'):p.add_argument('--'+s,type=Path,required=True)
    p.add_argument('--arc',type=int,default=4096);p.add_argument('--angle-half',type=int,default=256)
    p.add_argument('--latitude',type=Q,default=Q(76447,100000));p.add_argument('--halfwidth',type=Q,default=Q(1,150))
    p.add_argument('--depth',type=int,default=12);p.add_argument('--amount',type=Q,default=Q(-2,10**6))
    args=p.parse_args()
    shape=Y.EndpointShape(args.factory,args.field,args.exterior,args.reference,args.arc)
    if shape.physical!=EXPECTED or not -Q(1,10**5)<=args.amount<0 or not Q(3,5)<args.latitude<Q(9,10):
        raise ValueError('unknown endpoint pair, graph sign or incompatible trial latitude')
    rank=terminal_rank(shape,args.amount,args.angle_half,128)
    print(json.dumps(dict(unmodified_physical=shape.physical,radial_displacement=str(args.amount),
        terminal_rank_lower_in_full_affected_support=rank,source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())),flush=True)
    # Positive length_gain_lower here means original initial marked systole
    # exceeds the modified terminal trial. Both endpoint inequalities are
    # strict, in opposite directions as required by continuity.
    K.run(ReversedComparison(shape,args.amount,args.latitude),args.latitude,args.halfwidth,args.angle_half,args.depth)

