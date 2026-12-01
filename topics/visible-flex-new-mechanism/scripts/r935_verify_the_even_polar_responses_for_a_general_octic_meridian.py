"""Verify the regular even Green operator for a supplied analytic octic potential."""
from fractions import Fraction as Q

import numpy as np

from r935_directed_meridian_polynomials_and_a_ground_state_comparison import Box, DEN, ONE, ZERO
from r935_validated_chebyshev_inverse_of_the_regular_polar_meridian_equation import (
    PolarInverse, column, global_green, tail_green, upper,
)


def certify_operator(k, potential, n, cut, cap, margin):
    space = potential.g
    rho = space.r
    if k < 2 or n % 2 or not 2 <= cut <= space.degree or not 0 < margin < 1:
        raise ValueError('invalid even analytic operator parameters')
    center = potential.c[:cut+1]
    if any(center[1::2]):
        raise ValueError('the meridian potential must be even')
    while len(center) > 1 and center[-1] == 0:
        center.pop()
    coeff = [Box.exact(Q(x, space.D)) for x in center]
    tail = Q(potential.e, space.D)
    tail += sum(Q(abs(x), space.D)*rho**j for j, x in enumerate(potential.c) if j >= len(center))
    coeff_norm = sum(upper(c)*rho**j for j, c in enumerate(coeff))
    # The full Series goes into subsequent forcing solves. The cut is only for this inverse bound.
    ids = list(range(0,n+1,2))
    finite = {j:column(k,j,coeff) for j in ids}
    matrix = np.array([[float(Q(finite[j][i].a + finite[j][i].b, 2*DEN)*rho**(i-j))
                        if i < len(finite[j]) else 0. for j in ids] for i in ids])
    trial = np.linalg.inv(matrix)
    left = [[Box.exact(Q.from_float(float(trial[i,j]))*rho**(v-u))
             for j,v in enumerate(ids)] for i,u in enumerate(ids)]
    left_norm = max(Q(1), max(sum(upper(left[i][j])*rho**(u-v) for i,u in enumerate(ids))
                              for j,v in enumerate(ids)))
    green_norm = global_green(k,rho)
    common = left_norm*green_norm*tail
    last = n + len(coeff) + 1
    def remainder(j):
        moved = tail_green(k,j-len(coeff)+1,rho)*coeff_norm
        return common + left_norm*(moved+(rho**(-j) if k==3 else 0))
    while last < cap and remainder(last) >= margin:
        last += 32
    defect = remainder(last)
    peak = 'tail'
    for v in range(0,last,2):
        vec = finite[v] if v in finite else column(k,v,coeff)
        if v > n:
            direct = common + left_norm*sum(upper(x-(i==v))*rho**(i-v)
                                            for i,x in enumerate(vec) if i%2==0)
            if direct < margin:
                if direct > defect:
                    defect,peak=direct,v
                continue
        short = [vec[i] if i < len(vec) else ZERO for i in ids]
        bound = common
        for u,row in zip(ids,left):
            value = sum((a*b for a,b in zip(row,short) if a.mag() and b.mag()),ZERO)
            bound += upper(value-(u==v))*rho**(u-v)
        bound += sum(upper(vec[i]-(i==v))*rho**(i-v) for i in range(n+2,len(vec),2))
        if bound > defect:
            defect,peak=bound,v
    def up(value):
        den=1<<108
        return str(Q(-((-value.numerator*den)//value.denominator),den))
    report=dict(harmonic=k,radius=str(rho),size=n,potential_cut=len(coeff)-1,last_finite_index=last-1,
                potential_tail=up(tail),inverse_trial_norm=up(left_norm),left_defect=up(defect),
                peak=str(peak),proved=defect<1)
    if defect<1:
        report['augmented_inverse_bound']=up(left_norm/(1-defect))
    return report,left,green_norm


class OcticInverse(PolarInverse):
    def __init__(self, k, potential, options, emit):
        self.k=k
        self.space=potential.g
        self.V=potential
        self.report=[]
        self.ready=False
        for n in options['sizes']:
            report,left,green_norm=certify_operator(k,potential,n,options['potential_cut'],
                                                   options['max_columns'],Q(options['margin']))
            self.report.append(report)
            emit(report)
            if report['proved']:
                self.R,self.T,self.norm=left,green_norm,Q(report['augmented_inverse_bound'])
                self.ready=True
                break
