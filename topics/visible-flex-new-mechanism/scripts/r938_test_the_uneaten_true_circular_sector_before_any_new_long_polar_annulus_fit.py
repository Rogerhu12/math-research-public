"""Directed rational continuation of the surviving true circular sector into the new polar clock."""
import hashlib
import json
from fractions import Fraction as F
from math import comb,isqrt
from pathlib import Path
import time


def trim(a):
    a=list(a)
    while len(a)>1 and not a[-1]:a.pop()
    return a


def add(a,b):
    c=[F(0)]*max(len(a),len(b))
    for j,v in enumerate(a):c[j]+=v
    for j,v in enumerate(b):c[j]+=v
    return trim(c)


def product(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b):c[i+j]+=v*w
    return trim(c)


def derivative(a,scale):
    return [(i+1)*v/scale for i,v in enumerate(a[1:])] or [F(0)]


def bounds(a,l,r):
    n=len(a)-1;d=r-l
    powers=[d**k*sum((a[j]*comb(j,k)*l**(j-k) for j in range(k,n+1)),F(0)) for k in range(n+1)]
    bern=[sum((powers[k]*F(comb(i,k),comb(n,k)) for k in range(i+1)),F(0)) for i in range(n+1)]
    return min(bern),max(bern)


def supabs(pair):
    return max(abs(pair[0]),abs(pair[1]))


def quotient(a,b):
    if b[0]<=0:raise ValueError('A positive denominator was not certified')
    v=[x/y for x in a for y in b]
    return min(v),max(v)


def sqrt_upper(v,bits=72):
    if v<0:raise ValueError('Negative square-root input')
    top=v.numerator<<(2*bits);den=v.denominator
    k=isqrt(top//den)
    if k*k*den<top:k+=1
    return F(k,1<<bits)


def dyadic_upper(v,bits=72):
    scale=1<<bits
    return F(-((-v.numerator*scale)//v.denominator),scale)


def certificate(w,out,subdivisions=8192):
    start=time.perf_counter_ns();g=w.g
    a,b,c,k=map(lambda v:F(float(v)),(g.a,g.b,g.cut,g.bump));width=1-c
    co=list(map(lambda v:F(float(v)),g.co))
    q=[a+b*c,b*width,F(0),F(0),F(0),*co,F(0)]
    if len(q)!=9:raise ValueError('The registered polar polynomial is not the pinned degree-eight definition')
    for j,v in enumerate((1,-3,3,-1),5):q[j]+=200*k*v
    dq=derivative(q,width);ddq=derivative(dq,width);x=[c,width]
    K=[4*v for v in add(product(q,add(dq,product(x,ddq))),[-v for v in product(x,product(dq,dq))])]
    vn=add([2*v for v in product(x,dq)],[-v for v in q])
    epsilon=F(1,1<<32);n=len(q)-1
    eq=(n+1)*epsilon;ed=F(n*(n+1),2)*epsilon/width
    edd=F(n*(n+1)*(n-1),3)*epsilon/width**2
    rho_lo,rho_hi=F(9),F(497,50);old_s=F(100501,1000000)
    if F(float(w.sh.s[-1]))>old_s:raise ValueError('This sector preflight is only for the returned early shoulder cut')
    old_payment=sqrt_upper((old_s*F(23,50))**2/(1-(rho_hi*F(21,500))**2))
    if not old_payment<F(51,1000):raise ArithmeticError('The stipulated original shoulder angular bound changed')
    height_lo=F(float(w.height))-epsilon;Dlo=2*height_lo
    data=dict(status='entered',excluded=False,interpretation='Conditional on the exact C2 attachment of this radial continuation to the true retained shoulder; the finite port discrepancies are reported separately.',
        coefficient_box_radius=str(epsilon),polynomial_coordinate='y=(r^2-cut)/(1-cut)',cut=str(c),
        polynomial_y_coefficients=list(map(str,q)),height_lower=str(height_lo),
        true_circular_rho_bounds=[str(rho_lo),str(rho_hi)],original_halfwidth_over_rho='9/100',
        old_shoulder_s_upper=str(old_s),old_angular_payment_over_rho_upper=str(old_payment),
        old_angular_payment_upper_float=float(old_payment),physical_intervals=[],witness=None)
    qend=sum(q);dend=sum(dq);kend=sum(K)
    data['finite_registered_cut_discrepancies']=[float(F(1)/qend-F(float(w.sh.p))),
        float(2*dend/qend-1-F(float(w.sh.v))),float(-kend/qend-F(float(w.sh.acc)))]
    angular=F(0);length=F(0);stop='No strict witness before the constant positive core'
    for i in range(1,subdivisions+1):
        r=F(subdivisions-i+1,subdivisions);l=F(subdivisions-i,subdivisions)
        if l*l<=c:break
        yl=(l*l-c)/width;yr=(r*r-c)/width
        q0=bounds(q,yl,yr);d0=bounds(dq,yl,yr);dd0=bounds(ddq,yl,yr)
        qp=(q0[0]-eq,q0[1]+eq)
        if qp[0]<=0:
            stop='The polynomial box did not certify positive conformal radius';break
        errorK=4*(eq*(supabs(d0)+r*r*supabs(dd0))+(supabs(q0)+eq)*(ed+r*r*edd)+r*r*ed*(2*supabs(d0)+ed))
        k0=bounds(K,yl,yr);kb=(k0[0]-errorK,k0[1]+errorK)
        if kb[1]>=0:
            stop='The certified negative-curvature prefix ended or needed a finer enclosure';break
        vb0=bounds(vn,yl,yr);ev=2*r*r*ed+eq
        vb=quotient((vb0[0]-ev,vb0[1]+ev),qp);vabs=supabs(vb)
        gap=1-rho_hi*rho_hi*vabs*vabs
        if gap<=0:
            stop='The comparison slope denominator was not certified';break
        # Directed common-denominator bounds prevent irrelevant denominator growth
        # when adding a long prefix; every rounded quantity remains an upper bound.
        ds=dyadic_upper((r-l)/qp[0]);dJ=dyadic_upper(ds*sqrt_upper(-kb[0]/gap))
        angular+=dJ;length+=ds
        acc=(-kb[1])*l/qp[1];normal=rho_lo*acc
        row=dict(radial_interval=[str(l),str(r)],q_bounds=list(map(str,qp)),
            K_bounds=list(map(str,kb)),p_s_bounds=list(map(str,vb)),
            comparison_denominator_normalized_lower=str(gap),
            incremental_arclength_upper=str(ds),incremental_J_over_rho_upper=str(dJ),
            accumulated_J_over_rho_upper=str(old_payment+angular),
            p_ss_lower=str(acc),forced_normal_curvature_lower=str(normal),
            diameter_times_forced_curvature_lower=str(Dlo*normal))
        data['physical_intervals'].append(row)
        if old_payment+angular>=F(9,100):
            stop='The angular upper bound exhausted the available circular sector';break
        if Dlo*normal>10:
            data.update(excluded=True,witness=row,status='strict_diameter_relative_curvature_exclusion_on_the_still_forced_true_circular_sector')
            stop='Strict witness found before the circular sector could be exhausted';break
    rows=data.pop('physical_intervals')
    fp=Path(out)/'surviving-circular-sector-rational-intervals.json'
    fp.write_text(json.dumps(dict(definition=data,intervals=rows),sort_keys=True)+'\n')
    data.update(status=data['status'] if data['excluded'] else 'no_exclusion_certified_by_this_preflight',
        stop=stop,physical_intervals_evaluated=len(rows),new_length_upper=str(length),
        final_total_J_over_rho_upper=str(old_payment+angular),
        final_total_J_over_rho_upper_float=float(old_payment+angular),
        inner_ns=time.perf_counter_ns()-start,
        full_interval_record=dict(name=fp.name,bytes=fp.stat().st_size,sha256=hashlib.sha256(fp.read_bytes()).hexdigest()))
    if data['witness'] is not None:
        data['witness_floats']={key:float(F(data['witness'][key])) for key in
            ('p_ss_lower','forced_normal_curvature_lower','diameter_times_forced_curvature_lower','accumulated_J_over_rho_upper')}
    return data
