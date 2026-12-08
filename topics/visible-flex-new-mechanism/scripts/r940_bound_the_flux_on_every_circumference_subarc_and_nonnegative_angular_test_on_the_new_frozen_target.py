"""Price every circumference arc and all nonnegative angular weights on one fixed radial target."""
import json
import sys
from fractions import Fraction
from pathlib import Path
import numpy as np
from flint import arb,ctx
from joined_material import member
from curvature_radial_weight import CurvatureMetric,controls,diff_controls,exact_double
from true_radial_curvature import exact,interval,low,high


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True);ctx.prec=160
    with np.load(member(root/str(cfg['parent_archive']),cfg['parent_member'])) as z:
        knots=list(map(exact_double,z['knots']));cc=list(map(exact_double,z['coeff']))
        points=[Fraction(float(t)) for t in z['knots']]
    R=(arb.pi()-arb(31)/1500-arb(3)/25*(1+arb(1)/300)+arb(31)/5+arb(6)/25)/arb.pi()
    gamma=arb(144)/10000*5*R**2
    cc[-3:]=CurvatureMetric.last(R,knots,lambda y:y.log());d=diff_controls(cc,knots,3)
    dd=diff_controls(d,knots[1:-1],2);ddd=diff_controls(dd,knots[2:-2],1)
    def field(t,j):
        base=1+gamma*t
        c=cp=cpp=arb(0)
        if j>=0:
            c=controls(cc,knots,3,j,t);cp=controls(d,knots[1:-1],2,j-1,t);cpp=controls(dd,knots[2:-2],1,j-2,t)
        a=arb(5).log()+2*base.log()+c;ap=2*gamma/base+cp;app=-2*(gamma/base)**2+cpp
        return (a/2).exp(),ap,-2*(-a).exp()*(ap+t*app)/R**2
    # True one-sided derivative of K just after the flat boundary.
    j=len(cc)-1
    a3=4*(gamma/(1+gamma))**3+ddd[j-3]
    waist_slope=4*(2+a3)/R**3
    # At t=1 a'=-1,a''=1 and a=0, dt/dl=-2/R.
    spans=[(Fraction(0),points[0],-1)]+[(points[j],points[j+1],j)
                  for j in range(3,len(cc)) if points[j+1]>points[j]]
    r=arb(24)/25
    dl=arb(0);budget=arb(0);variation=arb(0);n=0;mins=[1.e10,1.e10];worst=[None,None];curv=[]
    for lo,hi,j in reversed(spans):
        count=max(12,int(np.ceil(32768*float(hi-lo))))
        for k in reversed(range(count)):
            l,h=lo+(hi-lo)*k/count,lo+(hi-lo)*(k+1)/count
            t=interval(l,h);wt,ap,K=field(t,j)
            xl,xh=exact(l).sqrt(),exact(h).sqrt()
            x=(xh+xl)/2+arb(0,1)*(xh-xl)/2
            dx=exact(h-l)/(xh+xl);J=x*wt
            # dl/dx, maximum endpoint flux budget and total variation are nonnegative.
            db=R*wt*(1-r*r*K)
            if not db>0:raise ArithmeticError('radius/curvature prerequisite')
            if high(K)>0:
                da=r*r*J*K-variation
                vals=[low(r/R-da),low(r/300+budget/(arb(161)/25)-da)]
                for b,v in enumerate(vals):
                    if v<mins[b]:mins[b]=v;worst[b]=[float(l),float(h),[low(K),high(K)],low(dl),low(variation),low(budget)]
            budget+=dx*db;variation+=dx*abs(wt*(1+t*ap));dl+=dx*R*wt;n+=1
    ans=dict(rectangles=n,radius='24/25',halfperiod_positive_support_upper='161/25',
             full_and_all_arc_reserves=mins,worst_cells=worst,meridian_length=[low(dl),high(dl)],
             total_variation=[low(variation),high(variation)],end_flux_budget=[low(budget),high(budget)],
             signed_initial_K_l=[low(waist_slope),high(waist_slope)],all_pass=bool(min(mins)>0))
    (out/'all-angular-test-functions-on-the-new-frozen-target.json').write_text(json.dumps(ans))
    print('EVERY_ARC_AND_NONNEGATIVE_ANGULAR_WEIGHT_ON_THE_TRUE_WAIST',json.dumps(ans),flush=True)


if __name__=='__main__':main()
