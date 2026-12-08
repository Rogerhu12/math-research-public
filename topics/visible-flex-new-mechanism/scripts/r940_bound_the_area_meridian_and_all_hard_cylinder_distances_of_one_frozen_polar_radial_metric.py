"""Enclose one frozen sphere's area and length; test a simultaneous full-cylinder distance certificate."""
import numpy as np
from flint import arb, ctx
from curvature_radial_weight import CurvatureMetric, bernstein, controls, diff_controls, exact_double


def boundary_comparison(pin, slices=128):
    ctx.prec=160
    R=(arb.pi()-arb(31)/1500-arb(3)/25*(1+arb(1)/300)+arb(31)/5+arb(6)/25)/arb.pi()
    g=arb(144)/10000*5*R*R
    kn=[exact_double(x) for x in pin['knots']]
    cc=[exact_double(x) for x in pin['coeff']]
    cc[-3:]=CurvatureMetric.last(R,kn,lambda x:arb(x).log())
    c1=diff_controls(cc,kn,3); c2=diff_controls(c1,kn[1:-1],2)
    lowL=arb(0);highL=arb(0);lowA=arb(0);highA=arb(0)
    num=0;fail=0;first=None;sturm=True
    ns=0;nm=0;npole=0;gap_min=None;first_sturm_end=None
    def box(x,y,j):
        t=x*x;u=y*y
        pol=[];qq=[]
        for n in range(4):
            z=t+(u-t)*n/3
            pol.append(controls(cc,kn,3,j,z))
            qq.append(controls(c1,kn[1:-1],2,j-1,z)+z*controls(c2,kn[2:-2],1,j-2,z))
        pol=bernstein(pol);qq=bernstein(qq)
        alo=arb(5).log()+2*(1+g*t).log()+min(v.lower() for v in pol)
        ahi=arb(5).log()+2*(1+g*u).log()+max(v.upper() for v in pol)
        qlo=2*g/(1+g*u)**2+min(v.lower() for v in qq)
        # Upper bound for R^2 K = -2 q exp(-a) valid irrespective of sign.
        return alo,ahi,max(arb(0),-2*qlo)/alo.exp()
    for j in reversed(range(3,len(cc))):
        left=kn[j].sqrt();right=kn[j+1].sqrt()
        for n in reversed(range(slices)):
            x=left+(right-left)*n/slices;y=left+(right-left)*(n+1)/slices
            lo,hi,kr2=box(x,y,j)
            if sturm and not kr2<1:
                sturm=False;first_sturm_end=float(y)
            e=(lo/2).exp();E=(hi/2).exp()
            # On this entire x-cell the smallest distance from the rim is at y.
            if lowL>=arb.pi()/2:
                npole+=1
            elif sturm:
                ns+=1
            else:
                dz=x*e-lowL.cos()
                if gap_min is None or dz.lower()<gap_min:gap_min=dz.lower()
                if dz>0:nm+=1
                else:
                    fail+=1
                    if first is None:first=[float(x),float(y),float(dz.lower())]
            lowL+=(y-x)*e;highL+=(y-x)*E
            lowA+=(y*y-x*x)*lo.exp();highA+=(y*y-x*x)*hi.exp()
            num+=1
    tp=kn[3];xp=tp.sqrt()
    if not lowL>arb.pi()/2:fail+=1
    # On the exact central core exp(a)=5(1+g x^2)^2.
    coreL=arb(5).sqrt()*xp*(1+g*tp/3)
    coreA=5*tp*(1+g*tp+g*g*tp*tp/3)
    def pair(low,high):
        return [str(low.lower()),str(high.upper())]
    length=pair(R*(lowL+coreL)+arb(27)/25,R*(highL+coreL)+arb(27)/25)
    halfwaist=2*arb.pi()*R*arb(27)/25
    area=pair(halfwaist+arb.pi()*R*R*(lowA+coreA),halfwaist+arb.pi()*R*R*(highA+coreA))
    return dict(waist_to_pole=length,half_area=area,quadrature_cells=num,sturm_cells=ns,
                direct_cells=nm,collapsed_cells=npole,first_sturm_end=first_sturm_end,
                unproved=fail,first_unproved=first,min_direct_gap=None if gap_min is None else str(gap_min),
                comparison='all intrinsic distances between all open or closed hard-cylinder stations equal their flat product distances when unproved=0')
