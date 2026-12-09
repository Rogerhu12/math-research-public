"""Price the actual nonlinear image of the original closed surface. Lift its
diameter bound to the entire convex hull via the two-endpoint variance sum."""
from pathlib import Path
from fractions import Fraction
import json
import numpy as np
from flint import arb,ctx
from forward_bounds import I,isum,stack,down,up
from adaptive_actual_accepted_diameter import ReturnedEndpoint,Patches,sqrt_upper
from canonical_joint_normal import report


def ar(x):
    q=x if isinstance(x,Fraction) else Fraction(float(x))
    return arb(q.numerator)/q.denominator
def lower(a):
    v=float(a.lower());v=float(np.nextafter(v,-np.inf))
    if not ar(v)<=a:raise ArithmeticError('lower binary enclosure')
    return v
def upper(a):
    v=float(a.upper());v=float(np.nextafter(v,np.inf))
    if not ar(v)>=a:raise ArithmeticError('upper binary enclosure')
    return v


class Smooth:
    def __init__(self):
        self.n=512;self.R=16;self.L=self.R*self.n
        a=[(arb(j)/self.n).tanh() for j in range(-self.L,self.L+1)]
        self.tab=I([lower(x) for x in a],[upper(x) for x in a])
        if not 1-a[-1]<ar(2.**-44):raise ArithmeticError('saturated tail')
    def val(self,x):
        y=np.clip(x,-self.R,self.R)
        j=np.clip(np.floor(y*self.n).astype(int),-self.L,self.L-1)
        t=I(y)*self.n-j
        r=(1-t)*self.tab[j+self.L]+t*self.tab[j+self.L+1]
        return r.expand(2.**-44+1/(8*self.n**2))
    def at(self,x):return I(self.val(x.l).l,self.val(x.h).h)


class ActualStrain:
    def __init__(self,old,data,A):
        self.old=old;self.z=Smooth()
        vc=data['control'][0,0]-data['control'][1,0]
        ids=np.flatnonzero(vc)
        self.c=vc[ids];self.N=data['normals'][ids];self.b=data['levels'][ids];self.h=data['widths'][ids]
        if min(self.c)<0 or sum(ar(x) for x in self.c)>=1:raise ArithmeticError('non-contractive initial strain')
        if any(sum(ar(x)**2 for x in n)>1 for n in self.N):raise ArithmeticError('normal is longer than one')
        self.H=(arb(4)/(3*arb(3).sqrt())*sum(ar(c)/ar(h) for c,h in zip(self.c,self.h))).upper()
        # A centered secant on either periodic material line gives |F_i|^2 <=
        # A H_i whenever |F_ii|<=H_i and diam(F)<=A.
        self.hess=[upper(ar(b)*(1+self.H*A)) for b in old.hess]
    def at(self,x):
        Y=self.old.at(x);D=I(np.zeros_like(Y.l))
        for c,n,b,h in zip(self.c,self.N,self.b,self.h):
            p=(isum(Y[:,j]*n[j] for j in range(3))-b)/h
            v=self.z.at(p)*h*c;D=D+v[:,None]*I(n)
        return Y-D


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=144
    frames=np.load(p/'complete-physical-forward-parameter-frames-at-all-newly-validated-torus-times.npz')
    orig=np.load(p/'new-common-density-and-returned-physical-torus-direction.npz')
    base=dict(np.load(p/'forward-coordinates-and-all-composed-physical-endpoint-fields-0.npz'))
    index=json.loads((p/'dense-interpolated-torus-contact-witnesses.json').read_text())['index']
    h=np.load(p/'complete-three-eighths-torus-after-actual-compact-world-and-density-steps.npz')
    if frames['steps'][index]!=.375 or np.any(h['physical'][0]):raise ArithmeticError('wrong original convex support surface')
    old=ReturnedEndpoint(frames,orig,base,index,0);q=np.load(p/'coupled-nonuniform-world-strains-on-both-registered-torus-endpoints.npz')
    A=arb(2634864521179)/10**12;cap=arb(2634433801231)/10**12
    F=ActualStrain(old,q,A);plan=Patches(F)
    surface=float(plan.evaluate());d=ar(surface);H=F.H
    # If x,y are barycenters of independent original points then
    # Var(X)+Var(Y) <= A^2-|x-y|^2 <= A^2-|R(x)-R(y)|^2.
    # The first-order terms in both Jensen remainders vanish exactly.
    ub=((2*d+H*A*A)/(1+(1+2*H*d+H*H*A*A).sqrt())).upper()
    true=min(cap.upper(),ub);rounded=int(np.ceil(float(true)*1e12+.1))
    while arb(rounded-1)/10**12>=true:rounded-=1
    if not arb(rounded)/10**12>=true:raise ArithmeticError('decimal upper bound')
    z=np.load(p/'broad_moving_world_fields_and_the_registered_common_positive_density_after_contact_recovery.npz')
    held=z['independent'];s=rounded/2634433801231
    answer=dict(original_support_diameter=str(A),nonexpanding_strain_global_hessian=str(H),original_coordinate_hessian=old.hess,
        transformed_coordinate_hessian=F.hess,directed_diameter_of_the_transformed_support_surface=str(d),
        certified_transformed_convex_hull_bound=str(ub),common_initial_diameter_decimal_upper=str(Fraction(rounded,10**12)),
        pair_levels=plan.levels,node_count=len(plan.cache),old_certified_cap=str(cap),cap_ratio=s,
        four_step_independent_focal_at_repriced_radius=float(held[:,3].max()*s),four_step_independent_ball_at_repriced_radius=float(held[:,4].max()*s),
        sphere_projections_repeated=0,scope='same five-step initial surface and later movies with that identical initial state')
    report(o,'diameter_of_the_actual_convex_support_after_the_nonlinear_world_map_with_jensen_control.json',answer)
    print('quantitative transformed convex hull diameter',answer,flush=True)
if __name__=='__main__':main()
