"""A single positive finite meridional chart for the complete R895 registered position."""
from bisect import bisect_right
from fractions import Fraction as Q
from math import comb
import numpy as np
from r859_material_two_jets_with_variations import Jet, bernstein, lift
from r879_registered_full_arclength_material import SPEED, T, TC
from r884_two_full_shoulders_one_registered_position import ends


def middle(value):
    lo,hi=ends(value)
    return (lo+hi)/2


def product(a,b):
    n=len(a)-1;m=len(b)-1
    return [sum(Q(comb(n,j)*comb(m,k-j),comb(n+m,k))*a[j]*b[k-j]
                for j in range(max(0,k-m),min(n,k)+1)) for k in range(n+m+1)]


def primitive(c):
    out=[Q(0)]
    for z in c:out.append(out[-1]+z/len(c))
    return out


class PhysicalClock:
    """Canonical rational polynomial representative. The actual target is still read by material_box."""
    def __init__(self,law):
        self.knots=[*law.speed.knots,Q(1)]
        cut=Q(1,512);scale=Q.from_float(1.02)/Q.from_float(.22)
        rate=scale*cut/(1-TC);w=cut**4/2;wp=2*cut**3;wpp=6*cut**2
        # The three approximations here define fixed shared rational operands on both incident cells.
        norm=Q.from_float(float(1+w*w)**.5)
        m=rate*norm;mp=-rate**2*w*wp/(scale*norm)
        mpp=rate**3/scale**2*(wp**2/norm**3+w*wpp/norm)
        wts=([1]*6,[1,1,1,0,0,0],[0]*6,[0,0,0,1,1,1],[1]*6)
        defs=[];free=[];mass=Q(0);width=Q(0)
        for i,(a,b) in enumerate(zip(self.knots[:5],self.knots[1:6],strict=True)):
            h=b-a
            if i<2:
                f=lambda t:SPEED*(1+(T+SPEED*t)**2)
                d=2*SPEED**2*(T+SPEED*a)
            else:
                f=lambda t:m+mp*(t-TC)+mpp*(t-TC)**2/2
                d=mp+mpp*(a-TC)
            fixed=product([f(a),f(a)+h*d/2,f(b)],wts[i])
            coeff=product([1,1,1],[1-v for v in wts[i]])
            defs.append(fixed);free.append(coeff)
            mass+=h*sum(fixed)/len(fixed);width+=h*sum(coeff)/len(coeff)
        true_length=middle(law.length)
        c=(true_length-mass)/width
        self.controls=[[x+c*y for x,y in zip(a,b,strict=True)] for a,b in zip(defs,free,strict=True)]
        h=1-TC
        self.controls.append([m,m+h*mp/3,rate,rate])
        self.prefix=[Q(0)];self.coeff=[]
        for a,b,row in zip(self.knots[:-1],self.knots[1:],self.controls,strict=True):
            if min(row)<=0:raise ArithmeticError('nonpositive finite material speed control')
            k=primitive(row)
            self.coeff.append(k)
            self.prefix.append(self.prefix[-1]+(b-a)*k[-1])
        if self.prefix[-2]!=true_length:raise ArithmeticError('central mass differs from its selected representative')
        for i,(a,b) in enumerate(zip(self.controls[:-1],self.controls[1:],strict=True)):
            left=(len(a)-1)*(a[-1]-a[-2])/(self.knots[i+1]-self.knots[i])
            right=(len(b)-1)*(b[1]-b[0])/(self.knots[i+2]-self.knots[i+1])
            if a[-1]!=b[0] or left!=right:raise ArithmeticError('inconsistent shared value or derivative of material speed')
        self.right=true_length-Q(2,5);self.left=self.right-Q(1,8)
        self.d0=middle(law.d0)
        self.total=self.prefix[-1]
        self.record=dict(true_chosen_central_mass=str(true_length),covered_central_mass=list(map(str,ends(law.length))),
               free_speed=str(c),true_free_speed=list(map(str,ends(law.speed.c))),original_speed_controls=law.speed.record,
               finite_speed_controls=[[str(x) for x in row] for row in self.controls],
               original_knots=list(map(str,self.knots)),finite_primitive_prefix=list(map(str,self.prefix)),
               finite_whole_length=str(self.total),right_cut=str(self.right),left_cut=str(self.left),
               outer_representation='common cubic speed with actual terminal values and first derivatives; compare full source m on every grid')

    def at(self,t):
        x=lift(t)
        if np.any(x.value<0) or np.any(x.value>1):raise ValueError('material label outside the closed annulus')
        result=Jet(0.)
        for i,(p,q) in enumerate(zip(self.knots[:-1],self.knots[1:],strict=True)):
            a,b=float(p),float(q);use=(x.value>=a)&((x.value<b) if i<len(self.coeff)-1 else (x.value<=b))
            if not np.any(use):continue
            y=(x.where(use,a)-a)/(b-a)
            z=float(self.prefix[i])+float(q-p)*bernstein([float(v) for v in self.coeff[i]],y)
            # The common physical endpoint and all material derivatives belong to the same primitive.
            value=np.where(x.value==a,float(self.prefix[i]),
                           np.where(x.value==b,float(self.prefix[i+1]),z.value))
            z=Jet(coefficients={**z.c,(0,0,0):value})
            result=z.where(use,result)
        return result
