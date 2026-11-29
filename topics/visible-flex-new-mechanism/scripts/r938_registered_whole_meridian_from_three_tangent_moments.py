"""Evaluate the R938 full saturated meridian on the original R924 material from a public covering result."""
import argparse
from fractions import Fraction as Q
import json
from math import asinh,atan,cos,exp,hypot,log,pi,sin
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
from scipy.special import logsumexp

from r936_geometric_turn_and_registered_Enneper_shoulder import EPS,WIDTH,END,L,HORIZONTAL_SPAN,Shoulder,smooth7

VL=(WIDTH/2)/HORIZONTAL_SPAN
SPAN=1-2*VL
RADIUS=.121


def certificate_window(doc):
    if (not doc.get("whole_box_proved") or doc["unresolved_leaves"] or doc["physical_radius"]!="121/1000"
            or doc["normalized_radius"]!="277/1000" or
            [[Q(a),Q(b)] for a,b in doc["parameters"]]!=[[Q("1.36"),Q("1.55")],[Q("2.26"),Q("3.31")]]):
        raise ValueError("the full parameter-rectangle test is required")
    margins=doc["uniform_positive_lower_numerators"]
    if len(margins)!=5 or min(margins)<=0:raise ValueError("missing strict complete-cover margins")
    g=min(Q(min(margins),int(doc["dyadic_denominator"])),1)
    return float(min(Q(1,100000),g/20000))


class WholeTurn:
    def __init__(self,phi,amount,window,order=32):
        if not 0<=amount<=1 or order<12:raise ValueError("invalid deformation or quadrature order")
        self.base=Shoulder(phi,0.)
        self.angle=self.base.phi
        self.blend=amount*smooth7((.12-abs(cos(self.angle)))/.06) if sin(self.angle)>0 else 0.
        self.order=order
        self.window=window
        self.error=0.
        if self.blend==0.:return
        A,B,_,_,_,_=self.base.profiles(L/2)
        chord=B-A
        h=hypot(*chord[:2])
        self.horizontal=chord[:2]/h
        self.H=h*SPAN
        self.m=chord[2]/h
        self.k=4*self.base.b*SPAN/h
        if not 1.36<self.m<1.55 or not 2.26<self.k<3.31:raise ValueError("different physical curve")
        self.r=RADIUS/self.H
        a,b=self.k-self.m,self.k+self.m
        self.alpha=-atan(a);self.beta=atan(b)
        self.p0=self.base.original(EPS+WIDTH,self.base.b)[0]
        self.p1=self.base.original(L-EPS-WIDTH,self.base.b)[0]
        g0=self.base.raw_edges.index(EPS+WIDTH);g1=self.base.raw_edges.index(L-EPS-WIDTH)
        self.s0=self.base.cumulative[g0];self.s1=self.base.cumulative[g1]
        self.L0=(a*hypot(1,a)+asinh(a)+b*hypot(1,b)+asinh(b))/(4*self.k)
        if abs(self.s1-self.s0-self.H*self.L0)>1.e-9:raise ArithmeticError("different physical endpoint arclength")
        self.nodes,self.weights=leggauss(order)
        edges=[self.alpha,self.alpha+window,self.alpha+2*window,*np.linspace(self.alpha+2*window,self.beta-2*window,13)[1:-1],
               self.beta-2*window,self.beta-window,self.beta]
        if min(np.diff(edges))<=0:raise ArithmeticError("increase quadrature coordinate precision for the certified end windows")
        self.edges=np.asarray(edges)
        theta,weights=self.samples(self.alpha,self.beta)
        U=np.stack((np.cos(theta),np.sin(theta)),axis=1)
        w=self.mask(theta)
        fixed=self.r+w*(self.rho0(theta)-self.r)
        want=np.array([self.L0,1.,self.m])-np.r_[weights@fixed,(weights*fixed)@U]
        usable=(1-w)*weights>0.
        T=U[usable];log_measure=np.log((1-w[usable])*weights[usable])
        mass=want[0];target=want[1:]/mass
        eta=np.zeros(2)
        if mass<=0:raise ArithmeticError("nonpositive residual mass")
        def state(e):
            dots=log_measure+T@e
            norm=logsumexp(dots)
            probability=np.exp(dots-norm)
            mean=probability@T;center=T-mean
            return norm,target-mean,(center.T*probability)@center
        for _ in range(80):
            norm,err,cov=state(eta)
            if max(abs(err))<2.e-13:break
            direction=np.linalg.solve(cov,err)
            # Follow the dual Newton direction; near machine precision use the residual as well.
            if not np.isfinite(direction).all():raise ArithmeticError("nonfinite physical moment solve")
            for j in range(30):
                candidate=eta+direction*2.**(-j)
                newnorm,newerr,_=state(candidate)
                if (np.linalg.norm(newerr)<np.linalg.norm(err)
                    or newnorm-candidate@target < norm-eta@target-1.e-4*2.**(-j)*(err@direction)):
                    eta=candidate;break
            else:raise ArithmeticError("finite moment iteration stalled")
        norm,err,_=state(eta)
        if max(abs(err))>2.e-11:raise ArithmeticError("finite moment target missed")
        self.eta=eta;self.logscale=log(mass)-norm
        measured=self.integrals(self.beta)
        self.error=float(np.max(abs(measured-np.array([self.L0,1.,self.m]))))
        if self.error>3.e-10:raise ArithmeticError("three computed physical moments disagree")

    def rho0(self,t):return 1/(2*self.k*np.cos(t)**3)

    def mask(self,t):
        distance=np.minimum(t-self.alpha,self.beta-t)
        u=np.clip((distance-self.window)/self.window,0.,1.)
        return 1-u**4*(35+u*(-84+u*(70-20*u)))

    def density(self,t):
        U=np.stack((np.cos(t),np.sin(t)),axis=-1)
        w=self.mask(t)
        positive=np.exp(self.logscale+U@self.eta)
        nearest=self.r+w*(self.rho0(t)-self.r)+(1-w)*positive
        return (1-self.blend)*self.rho0(t)+self.blend*nearest

    def samples(self,lo,hi):
        centers=[];weights=[]
        bounds=[lo,*self.edges[(self.edges>lo)&(self.edges<hi)],hi]
        for left,right in zip(bounds,bounds[1:]):
            if right<=left:continue
            mid=(right+left)/2;half=(right-left)/2
            centers.extend(mid+half*self.nodes);weights.extend(half*self.weights)
        return np.asarray(centers),np.asarray(weights)

    def integrals(self,t):
        if t<=self.alpha:return np.zeros(3)
        u,w=self.samples(self.alpha,t)
        density=self.density(u)
        return np.array([w@density,(w*density)@np.cos(u),(w*density)@np.sin(u)])

    def material(self,s):
        if not 0<=s<=L:raise ValueError("outside the first true physical meridian")
        if self.blend==0 or s<=self.s0 or s>=self.s1:
            return self.base.material(s)
        goal=(s-self.s0)/self.H
        if goal<=0:t=self.alpha
        elif goal>=self.L0:t=self.beta
        else:t=brentq(lambda theta:self.integrals(theta)[0]-goal,self.alpha,self.beta,xtol=2.e-14)
        _,x,z=self.integrals(t)
        pt=self.p0+self.H*np.r_[x*self.horizontal,z]
        tangent=np.r_[cos(t)*self.horizontal,sin(t)]
        return pt,tangent


if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--certificate",type=Path,required=True)
    cli.add_argument("--angle",type=float,default=pi/2)
    cli.add_argument("--amount",type=float,default=1.)
    cli.add_argument("--order",type=int,default=32)
    cli.add_argument("--samples",type=int,default=17)
    x=cli.parse_args()
    if x.samples<2:cli.error("two or more material samples are required")
    cert=json.loads(x.certificate.read_bytes())
    surface=WholeTurn(x.angle,x.amount,certificate_window(cert),x.order)
    states=[np.r_[s,*surface.material(float(s))].tolist() for s in np.linspace(0,L,x.samples)]
    print(json.dumps(dict(registered_states=states,angle=surface.angle,blend=surface.blend,
          finite_moment_debit=surface.error,covers_entire_closed_shell=False),allow_nan=False))
