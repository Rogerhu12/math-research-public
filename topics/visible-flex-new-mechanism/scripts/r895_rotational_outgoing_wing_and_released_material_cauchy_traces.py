"""R895 stored right-turn primitives, the complete finite outer shoulder and its interior trace controls."""
from fractions import Fraction as Q
from math import comb
import numpy as np
from scipy.interpolate import BPoly
from r859_material_two_jets_with_variations import Jet,lift,variable,material_partial
from r879_registered_full_arclength_material import TC,RIGHT

CUT=Q(1,512)
RB=Q.from_float(1.02)
SIM=RB/Q.from_float(.22)
ZB=Q.from_float(-.61)
TE=float(TC)


def coefficients(polynomials):
    controls=[];debts=[]
    for p in polynomials:
        n=len(p)-1
        exact=[sum((p[j]*Q(comb(k,j),comb(n,j)) for j in range(k+1)),Q(0)) for k in range(n+1)]
        binary=[float(v) for v in exact]
        err=[Q.from_float(x)-a for x,a in zip(binary,exact,strict=True)]
        bound=[]
        for degree in (n,n-1,n-2):
            bound.append(str(max(map(abs,err))))
            err=[degree*(y-x) for x,y in zip(err,err[1:])]
        controls.append(binary);debts.append(bound)
    return dict(controls=controls,absolute_coefficient_conversion_by_derivative=debts,
                unreleased_exact_outer_radial_Gram_relative_bound=str(64*CUT**6),
                unreleased_exact_outer_height_error=str(2*SIM*CUT**4),
                floating_point_evaluation_included_in_bounds=False)


def radial_jet(polynomial,x):
    if any(j or k for i,j,k in x.c):
        raise ValueError('the fixed radius primitive requires a purely radial material argument')
    v=x.value;dx=x-v
    return lift(polynomial(v))+dx*polynomial(v,1)+.5*dx*dx*polynomial(v,2)


def components(r,z,phi):
    sn,cs=phi.sincos()
    return r*cs,r*sn,z


def exterior(t,phi):
    d=float(CUT/(1-TC))*(1-t)
    return components(float(RB)-float(SIM)*d,float(ZB)+float(SIM/10)*d**5,phi)


def traces(field):
    return tuple(tuple(material_partial(v,j) for v in field) for j in range(3))


def differences(desired,base):
    return tuple(tuple(a-b for a,b in zip(h,k,strict=True))
                 for h,k in zip(desired,base,strict=True))


def measure(delta):
    return [max(float(np.max(np.abs(v.value))) for v in row) for row in delta]


def smooth(z):
    u=z.where((z.value>=0)&(z.value<=1),np.where(z.value<0,0.,1.))
    return u**3*(10+u*(-15+6*u))


def released_controls(t,y,phi,names,values,variations):
    sn,cs=phi.sincos()
    axes=((cs,sn,Jet(0.)),(-sn,cs,Jet(0.)),(Jet(0.),Jet(0.),Jet(1.)))
    join=t.value<=TE
    u=y.where((y.value>=0)&(y.value<=1),0.)
    middle=64*u**3*(1-u)**3
    boundary=smooth(2*y-1).where(join,1-smooth((t-TE)/(1-TE)))
    distance=t-TE
    time=(boundary,boundary*distance,.5*boundary*distance**2)
    directions=[Jet(0.) for _ in axes]
    for (side,kind,order,j,n,si),q,dq in zip(names,values,variations,strict=True):
        if side!='outer':continue
        if n not in (0,1,2) or si not in (0,1) or (not n and si) or j not in (0,1,2):
            raise ValueError('unknown right-shoulder spatial mode')
        if kind=='middle' and order==0:weight=middle
        elif kind=='trace' and order in (0,1,2):weight=time[order]
        else:raise ValueError('unknown interior Cauchy trace order')
        if q==0. and dq==0.:continue
        wave=(n*phi).sincos()[0 if si else 1]
        directions[j]+=Jet(coefficients={(0,0,0):q,(0,0,1):dq})*wave*weight
    return tuple(sum((c*a[j] for c,a in zip(directions,axes,strict=True)),Jet(0.)) for j in range(3))


class OuterWing:
    def __init__(self,world):
        self.clock=world.clock
        law=world.law
        key=[law.terminal['new_material'],str(law.turn.error),world.clock.record]
        self.record=world.book.unit('R895_stored_outgoing_turn_Bernstein_and_conversion_debts',key,
                                    lambda:coefficients(law.turn.primitive))
        self.integrals=[BPoly(np.asarray(p,dtype=float)[:,None],[0.,1.],extrapolate=False)
                        for p in self.record['controls']]
        self.left=float(self.clock.right)
        self.right=float(self.clock.prefix[-2])
        self.h=self.right-self.left
        if self.h<=0 or self.clock.prefix[-2]-self.clock.right!=RIGHT:
            raise ArithmeticError('different original right-turn material endpoints')
        self.rend=float(RB-SIM*CUT)
        self.zend=float(ZB+SIM*CUT**5/10)
        self.total=[float(p(1.)) for p in self.integrals]

    def base(self,s,phi):
        y=(s-self.left)/self.h
        r=self.rend+float(RIGHT)*(radial_jet(self.integrals[0],y)-self.total[0])
        z=self.zend+float(RIGHT)*(self.total[1]-radial_jet(self.integrals[1],y))
        return components(r,z,phi)

    def evaluate(self,t,s,phi,edge,names,values,variations,hermite):
        seed=variable(TE,(1,0,0))
        cut_clock=self.clock.at(seed);m=float(cut_clock.at(1,0));mt=float(cut_clock.at(2,0))
        if m<=0:raise ArithmeticError('nonpositive common clock at the deep join')
        p,pt,ptt=traces(exterior(seed,phi))
        ps=tuple(v/m for v in pt)
        pss=tuple((a-mt*b)/(m*m) for a,b in zip(ptt,ps,strict=True))
        right=(p,ps,pss)
        left_delta=differences(edge,traces(self.base(variable(self.left,(1,0,0)),phi)))
        right_delta=differences(right,traces(self.base(variable(self.right,(1,0,0)),phi)))
        within=(s.value>=self.left)&(t.value<=TE)
        actual=s.where(within,self.left)
        y=(actual-self.left)/self.h
        v=self.base(actual,phi)
        adjust=hermite(left_delta,right_delta,self.h,y)
        tail=exterior(t,phi)
        disp=released_controls(t,(s-self.left)/self.h,phi,names,values,variations)
        body=tuple((a+b).where(t.value<=TE,c)+d for a,b,c,d in zip(v,adjust,tail,disp,strict=True))
        return body,dict(left_position_speed_bend_component_maxima=measure(left_delta),
                         right_position_speed_bend_component_maxima=measure(right_delta),
                         deep_cut_material_speed=m,deep_cut_material_acceleration=mt,
                         exact_unreleased_polynomial_tail_bound=self.record['unreleased_exact_outer_radial_Gram_relative_bound'],
                         finite_cell_and_released_material_scored_on_original_target=True)
