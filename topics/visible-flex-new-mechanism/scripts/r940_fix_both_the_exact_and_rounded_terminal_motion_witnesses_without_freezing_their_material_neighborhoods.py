"""Periodic material basis fixing each rational motion witness and its sampled representative."""
from fractions import Fraction
from math import isqrt
import numpy as np
from flint import arb
from protect_tensor_peaks_and_move_actual_marked_periods import DEN,jets
from true_fixed_tensor_on_compact_contact_material_charts import d2,wrap
from actual_integrable_bent_cylinder_torus_step import points

R=Fraction(3,16)
ANCHOR_RADIUS=Fraction(1,96)
CENTERS=points((8,8),.5)


def scalar_at(q,c,r):
    return max(Fraction(0),1-d2(q,c)/(r*r))**4


def norm_bound(values):
    z=sum(x*x for x in values)
    return (arb(z.numerator)/z.denominator).sqrt().upper()


class FixedWitnessBasis:
    def __init__(self,B):
        labels=sorted({int(l) for row in B.proof['signed'] for l in row['labels']})
        grid=points((25,29))
        centers=[tuple(map(Fraction,c)) for c in CENTERS]
        self.rows=[];self.labels=labels
        for label in labels:
            i,j=divmod(label,29)
            a=(Fraction(i,25),Fraction(j,29))
            b=tuple(map(Fraction,grid[label]))
            if any(d2(a,other[0])<=(2*ANCHOR_RADIUS)**2 for other in self.rows):
                raise ArithmeticError('anchor neighborhoods meet')
            delta=[(x-y+Fraction(1,2))%1-Fraction(1,2) for x,y in zip(b,a)]
            length=sum(x*x for x in delta)
            weight=scalar_at(b,a,ANCHOR_RADIUS)
            if not weight>Fraction(99,100):raise ArithmeticError('unexpected marker representative')
            values=[scalar_at(a,c,R) for c in centers]
            slopes=[[],[]]
            for c,u in zip(centers,values):
                at_b=scalar_at(b,c,R)
                rise=at_b/weight-u
                for k in range(2):slopes[k].append(rise*delta[k]/length if length else Fraction(0))
                if weight*(u+sum(delta[k]*slopes[k][-1] for k in range(2)))!=at_b:
                    raise ArithmeticError('exact two-representative interpolation')
            self.rows.append((a,b,values,slopes))
        self.float_rows=[(np.array(tuple(map(float,a))),np.asarray(v,float),np.asarray(w,float)) for a,b,v,w in self.rows]

    def at(self,q):
        bank=jets(q,CENTERS,float(R))[:,:3].copy()
        for a,u,S in self.float_rows:
            z=wrap(q-a);ids=np.flatnonzero(np.einsum('ni,ni->n',z,z)<float(ANCHOR_RADIUS)**2)
            if not len(ids):continue
            beta=jets(q[ids],a[None],float(ANCHOR_RADIUS))[:,:3,0]
            h=u+z[ids]@S
            bank[ids,0]-=beta[:,0,None]*h
            bank[ids,1:3]-=beta[:,1:3,None]*h[:,None]+beta[:,0,None,None]*S[None]
        return bank

    def rings(self):
        coords=[]
        for a,_,_ in self.float_rows:
            for radius in (0.,.20,.40,.57,.72,.88,1.,1.15):
                for u in np.arange(16)*np.pi/8:
                    coords.append((a+float(ANCHOR_RADIUS)*radius*np.array([np.cos(u),np.sin(u)]))%1)
        return np.unique(np.asarray(coords),axis=0)

    def lip(self,ticks):
        # At most sixteen of the 8-by-8 compact raw weights meet any point.
        magnitudes=[]
        for c in ticks:
            h=sum(int(x)**2 for x in c);k=isqrt(h);magnitudes.append(Fraction(k+int(k*k<h),DEN))
        raw=sum(sorted(magnitudes,reverse=True)[:16])*2/R
        def product(row):
            return [sum(v*int(c[i]) for v,c in zip(row,ticks))/DEN for i in (0,1)]
        extra=arb(0)
        for _,_,u,S in self.rows:
            x=product(u);Sx=[v for row in S for v in product(row)]
            # The radial derivative of z -> (1-s)^4 z is (1-s)^3(1-9s), whose absolute value is at most one.
            budget=2*norm_bound(x)*96+norm_bound(Sx)
            extra=max(extra,budget.upper())
        return (arb(raw.numerator)/raw.denominator+extra).upper()

    def rounded(self,field):
        c=np.rint(DEN*field).astype(np.int64)
        for _ in range(24):
            bound=self.lip(c)
            if bound<arb(3)/4:return c,bound
            c=np.trunc(c/2).astype(np.int64)
        raise ArithmeticError('finite material inverse bound')
