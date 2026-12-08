"""Directed material-disc comparison for a fixed Fourier metric and an arbitrary nearby tensor."""
import math
from fractions import Fraction as F
from flint import arb
import r940_test_the_intrinsic_curvature_of_the_actual_frozen_spatial_metric_against_both_fixed_and_free_diameter_torus_thickness as fixed

ALPHAS=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]


def data(c,point):
    n,m=c.shape[:2];a,b=fixed.freqs(n),fixed.freqs(m)
    dx=arb(point[0])/2**30;dy=arb(point[1])/2**30
    powers=[(i,j) for i in range(6) for j in range(6-i)]
    val={v:[arb(0) for _ in range(3)] for v in powers}
    absolute={v:[arb(0) for _ in range(3)] for v in powers}
    for i,k in enumerate(a):
        u=2*arb.pi()*int(k)
        for j,l in enumerate(b):
            v=2*arb.pi()*int(l);arg=u*dx+v*dy;co=arg.cos();si=arg.sin()
            z=c[i,j]
            for h in range(3):
                x=fixed.number(z[h].real);y=fixed.number(z[h].imag)
                pair=[x*co-y*si,-x*si-y*co,-x*co+y*si,x*si+y*co]
                for (p,q) in powers:
                    f=u**p*v**q
                    val[p,q][h]+=f*pair[(p+q)%4]
                    absolute[p,q][h]+=abs(f)*(abs(x)+abs(y))
    return val,absolute


def fraction_number(r):return arb(r.numerator)/r.denominator


def box(data,delta):
    dx,dy=[fraction_number(k) for k in delta]
    val,sums=data
    dd=[]
    for i,j in ALPHAS:
        row=[]
        for v in range(3):
            radius=arb(0)
            for h in range(1,4):
                for k in range(h+1):
                    d=val if h<3 else sums
                    radius+=abs(d[i+k,j+h-k][v])*dx**k*dy**(h-k)/(math.factorial(k)*math.factorial(h-k))
            row.append(val[i,j][v]+arb(0,radius))
        dd.append(row)
    a=dd[0][0].exp();b=dd[0][1];c=dd[0][2].exp()
    ac=a*c
    if not (a>0 and c>0 and ac>0):return arb(0),F(0)
    K=fixed.krange(dd,lambda x:x.exp())
    if not K.is_finite():return arb(0),F(0)
    # Only an upper bound is required for each inverse diagonal. Squaring
    # a wide ball with both signs can lose positivity in its midpoint-radius hull.
    reciprocal=1/a;cross=abs(b/ac);vertical=1/c
    if not all(x.is_finite() for x in (reciprocal,cross,vertical)):return arb(0),F(0)
    r=fixed.number(fixed.float_bound(reciprocal,True))
    w=fixed.number(fixed.float_bound(cross,True))
    v=fixed.number(fixed.float_bound(vertical,True))
    lower0=fixed.float_bound(dx/(r*r+w*w).sqrt(),False)
    lower1=fixed.float_bound(dy/v,False)
    return K,F(math.floor(min(lower0,lower1)*10**10),10**10)


def defect(k,a,area,positive,e,scale_free):
    epsilon=fraction_number(e)
    R=((1-epsilon)*area/(144*arb.pi())).sqrt() if scale_free else arb(948)/1000
    if positive:
        if not (k.sqrt()*a<arb.pi() and (1-epsilon).sqrt()*a/R<arb.pi()):return arb(-1)
        return R**2*(1-((1-epsilon).sqrt()*a/R).cos())-(1+epsilon)*(1-(k.sqrt()*a).cos())/k
    return (1-epsilon)*((k.sqrt()*a).cosh()-1)/k-R**2*(((1+epsilon).sqrt()*a/R).cosh()-1)


def inspect(c,sites,area):
    all_boxes=[];best=[None,None]
    for s in sites:
        point=s['numerators']
        dat=data(c,point);raw=dat[0][0,0]
        a0,b0,c0=raw[0].exp(),raw[1],raw[2].exp()
        ix=fixed.float_bound(((1/a0)**2+(b0/(a0*c0))**2).sqrt(),True)
        iy=fixed.float_bound(1/c0,True)
        for physical_trial in [.0015,.0025,.004,.006,.009,.013,.018,.025,.035,.05,.07,.1,.14,.19]:
            delta=[F(math.ceil(physical_trial*t*2**39),2**39) for t in (ix,iy)]
            if max(delta)>=F(1,2):continue
            K,a=box(dat,delta)
            if not a>0 or not (K>0 or K<0):continue
            plus=bool(K>0);k=fixed.number(fixed.float_bound(K if plus else -K,False))
            if not k>0:continue
            rr=dict(point=point,halfwidth=[str(v) for v in delta],inner_radius=str(a),
                curvature_sign=1 if plus else -1,magnitude_lower=fixed.float_bound(k,False))
            for mode in (0,1):
                ar=fixed.number(area)
                passed=lambda eps:bool(defect(k,fraction_number(a),ar,plus,eps,mode)>0)
                if not passed(F(0)):continue
                lo=0;hi=10000000
                while lo<hi:
                    mid=(lo+hi+1)//2
                    if passed(F(mid,10**9)):lo=mid
                    else:hi=mid-1
                rr['free_initial_diameter_ppb' if mode else 'fixed_work_radius_ppb']=lo
                if best[mode] is None or lo>best[mode]['bound_ppb']:
                    best[mode]=dict(bound_ppb=lo,box=rr.copy())
            all_boxes.append(rr)
    return dict(best=best,boxes=all_boxes)
