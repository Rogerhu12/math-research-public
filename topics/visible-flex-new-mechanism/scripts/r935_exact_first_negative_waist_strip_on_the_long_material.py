"""Exact checks on the original central coefficients; no refitting or new geometric objective."""
from fractions import Fraction as Q
import json
import time
from r935_long_shoulder_and_shallow_cap_material_for_reach_one_tenth import Material
from r935_actual_broad_shoulder_and_shared_closed_material import WAIST,CENTRAL,PORT,Z0

def q(x):
    return Q.from_float(float(x))

def main():
    started_ns=time.perf_counter_ns()
    F=Material(None,96)
    ident='65f8d5855a2c9e46e74911412c1c4fc540ebf95dcc1837c794c5b57a099ae75d'
    t=Q(1,32);h=q(F.dz);d=q(float(F.r1-WAIST));r0=q(WAIST);C=q(CENTRAL);e=q(PORT)
    # Include the unrounded subtraction convention for the smooth binary-constant target as well.
    differences=sorted(set([d,q(F.r1)-r0]));hulls=[]
    f=t**3*(10-15*t+6*t*t);fp=30*t*t*(1-t)**2;fpp=60*t*(1-t)*(1-2*t)
    low=r0-Q(11,2)*e;high=r0+Q(11,2)*e;T=Q(2);tau=Q(37,125)
    clocks=list(map(q,F.height.c[:,0]));checks=dict(identity=F.tag()[1]==ident,positive_source=h>0 and low>0,
        exact_start=clocks[0]==q(Z0),first_clock_increasing=all(b>a for a,b in zip(clocks,clocks[1:])),
        inside_first_cell=clocks[-1]-clocks[0]>t*h,diameter_lower=Q(3,5)*(10*tau)**2+Q(47,50)*10*tau<Q(3233,400))
    for d in differences:
        k2=d*h*h*fpp/((r0+d*f)*(h*h+C*C*fp*fp)**2)
        a1=30*t*t;a2=60*t;a3=60*(1-6*t)
        mono=a3-d*a1*a2/r0-4*C*C*a1*a2*a2/(h*h)
        barrier=T-high-T*(1+k2*T*T)*d*f/r0
        deficit=tau*k2*low-1
        batch=dict(positive_radial_change=d>0,monotonicity=mono>0,strict_upper_budget=barrier>0,
                   strict_curvature_contradiction=deficit>0)
        checks.update({key+'_'+str(len(hulls)):val for key,val in batch.items()})
        hulls.append(dict(d=str(d),negative_gauss_magnitude=str(k2),monotonicity_slack=str(mono),
                          upper_comparison_slack=str(barrier),curvature_radius_excess=str(deficit)))
    result=dict(material=F.tag(),t=str(t),physical_radius_bounds=[str(low),str(high)],h=str(h),
                checks=checks,all_passed=all(checks.values()),budgets=hulls,
                exclusive_science_ns=time.perf_counter_ns()-started_ns)
    print(json.dumps(result,sort_keys=True),flush=True)
    if not result['all_passed']:raise SystemExit('one or more strict conclusions were not certified')

if __name__=='__main__':main()
