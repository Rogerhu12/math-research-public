"""Directed cubic time enclosure of the frozen angular border column."""
import base64
import json
from pathlib import Path
import numpy as np
from material_terminal_directed import Point, smooth_step, EPS
from r508_material_scalar import Ball
from r508_material_taylor import Taylor, addcost


def cutoff(x):
    lo,hi=x.rng().hull()
    if hi<=0: return Taylor.const(0.)
    if lo>=1: return Taylor.const(1.)
    if hi<=.025: return Taylor.const(Ball(0.,2e-17))
    if lo>=.975: return Taylor.const(Ball(1.,2e-17))
    if lo>.0225 and hi<.9775:
        return (1+(x.recip()-(1-x).recip()).exp()).recip()
    return Taylor.const(smooth_step(x.rng()))


class FrozenBorder(Point):
    def __init__(self,basis,path):
        self.b=basis
        spec=json.loads(Path(path).read_text())
        self.nm=spec['normalization'];self.knots=np.array(spec['time'])
        self.H=np.frombuffer(base64.b64decode(spec['HBinary64LE']),'<f8').reshape(-1,25)
        slopes=(Ball(self.H[1:])-Ball(self.H[:-1]))/(Ball(self.knots[1:,None])-Ball(self.knots[:-1,None]))
        ends=Ball(np.eye(1,25))
        all_slopes=Ball(np.vstack((ends.c,slopes.c,ends.c)),np.vstack((np.zeros((1,25)),slopes.r,np.zeros((1,25)))))
        self.lips=np.sum(all_slopes.mag(),axis=1)*(1+32*EPS)
        self.jumps=np.sum((all_slopes.at(slice(1,None))-all_slopes.at(slice(None,-1))).mag(),axis=1)*(1+32*EPS)

    def model(self,l,r):
        # The hat slopes convolved with the positive kernel give H'. For
        # H'', H''' and H'''' use the jumps times K, K', K'' respectively.
        if r<=.25 or l>=self.knots[-1]-.25:return Taylor.const(0.)
        left=np.searchsorted(self.knots,l-.00200000000001,side='left')
        right=np.searchsorted(self.knots,r+.00200000000001,side='right')
        h1=max(self.lips[left:right+1]);jumps=sum(self.jumps[left:right])*(1+(right-left+8)*EPS)
        scale=.00199999999999999
        h2=jumps*1.67/scale;h3=jumps*26.72/scale**2;h4=jumps*400.8/scale**3
        d4=(24*h1**4+36*h1*h1*h2+6*h2*h2+8*h1*h3+h4)*(1+64*EPS)
        mid=(Ball(l)+Ball(r))/2;half=(Ball(r)-Ball(l))/2
        samples=[]
        for y in (-1.,-.5,.5,1.):
            t=mid+half*y; a=self.harmonic(float(t.c),raw=True)
            samples.append(Ball(a.c,addcost(a.r,t.r*h1*(1+8*EPS))))
        A,B,C,D=samples
        even=A+D;inside=B+C;odd=D-A;halfodd=C-B
        coeff=[(4*inside-even)/6,(8*halfodd-odd)/6,2*(even-inside)/3,(2*odd-4*halfodd)/3]
        f=Taylor(coeff,d4*half.mag()**4/24*(1+16*EPS)+1e-230)
        t=Taylor.affine(mid,half)
        chi=cutoff((t-.25)*4)*cutoff((self.knots[-1]-.25-t)*4)
        return f*chi*(-.5*Ball(self.nm['A'])/Ball(self.nm['reference']))
