"""Directed one-meridian and one-rim proof for the returned expanding polar donor.

The archived radial shoot only proposes two nearby shooting brackets. All
enclosures below use the true binary64 target V,tau and the true hitting
condition. The normalized material rim radius is P=1.
"""
import argparse
import hashlib
import json
import math
import time
import traceback
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb, ctx


def ar(x):
    v = Q(x)
    return arb(v.numerator) / v.denominator


def hull(a, b):
    return a.union(b)


def finite(label, *vals):
    if any(not x.is_finite() for x in vals):
        raise ArithmeticError("nonfinite " + label)


def checked(path, size, sha):
    data = path.read_bytes()
    if len(data) != size or hashlib.sha256(data).hexdigest() != sha:
        raise ValueError("different received " + path.name)


def span(a):
    return hull(arb(0), a)


def square(x):
    return (abs(x))**2


def dot(a, b):
    return sum((v*w for v,w in zip(a,b,strict=True)), arb(0))


def cross(a, b):
    return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]


def coth(w):
    return w.cosh()/w.sinh()


def report_ball(x):
    finite("reported enclosure",x)
    return str(x)


def begin(W, h):
    # Here x=-s w_s increases from zero, H=J/x, y=coth(w).
    # w>=W-x on this cell follows by a first exit from H>=1.
    h=ar(h)
    a,c=coth(W),coth(W-h)
    if not (W-h>0 and 2-h*c/2>1):
        raise ArithmeticError("initial regular neighborhood")
    def integrated(q):
        return W+2*(1-h*q/4).log()/q
    w=hull(integrated(c),integrated(a))
    end=(coth(w),2*h-h*h*hull(a,c)/2)
    return end,(hull(a,c),hull(arb(2),2-h*c/2))


def coeff(x,y,J,order):
    # y'=(y^2-1)x/J, J'=2-xy. Taylor coefficients are derivatives/n!.
    a=[y];b=[J];z=[];ysq=[]
    for i in range(order):
        num=(x if i==0 else arb(int(i==1)))-sum(
            (b[j]*z[i-j] for j in range(1,i+1)),arb(0))
        z.append(num/b[0])
        ysq.append(sum((a[j]*a[i-j] for j in range(i+1)),arb(0))-int(i==0))
        a.append(sum((ysq[j]*z[i-j] for j in range(i+1)),arb(0))/(i+1))
        b.append((2*int(i==0)-x*a[i]-(a[i-1] if i else 0))/(i+1))
    return a,b


def horner(a,x):
    y=a[-1]
    for v in reversed(a[:-1]):
        y=v+x*y
    return y


def point_step(x0,dx,state,order):
    x,h=ar(x0),ar(dx)
    Y,J=state;xx=x+span(h)
    # An inflated upper state remains a strict Picard box until the
    # endpoint. This bound on J includes both signs of J'.
    bound=Y.upper()+arb(1)/1000+4*h*(square(Y.upper()+1))*(x+h)/J.lower()
    jr=J+span(h)*hull(arb(2),2-(x+h)*bound)
    if not (jr>0 and Y.upper()+h*(square(bound)-1)*(x+h)/jr.lower()<bound):
        raise ArithmeticError("radial enclosure needs a shorter cell")
    yr=hull(Y.lower(),bound)
    # Sharpen the whole cell with its monotonicity and the differential equation.
    yr=hull(Y.lower(),Y.upper()+h*(square(bound)-1)*(x+h)/jr.lower())
    jr=J+span(h)*(2-xx*yr)
    if not (yr>1 and jr>0):
        raise ArithmeticError("positive-level branch lost")
    am,bm=coeff(x,Y,J,order-1);aa,bb=coeff(xx,yr,jr,order)
    yend=horner(am+[aa[-1]],h);jend=horner(bm+[bb[-1]],h)
    finite("radial step",yend,jend)
    # J(x)/x is a weighted mean of its lower-end value and
    # 2-mean(t*y(t)), the latter mean weighted by t over the subcell.
    h0=J/x
    H=h0+span(h/(x+h))*(2-(x+xx)*yr/2-h0)
    if not H>0:
        raise ArithmeticError("nonpositive J/x enclosure")
    return (yend,jend),(yr,H)


def radial_grid(B,n):
    x=Q(1,2**20)
    yield Q(0),x
    while x<B:
        y=min(B,x+min(x/32,B/n))
        yield x,y
        x=y


def anchored(params, W, width, n, order):
    tau,V,sign=params
    B=2*(1+V)
    ww=(ar(W-width),ar(W+width))
    beta=arb(0);X=arb(0);Z=arb(1)
    states=None;count=0
    for x,e in radial_grid(B,n):
        dy=e-x
        data=([begin(w,e) for w in ww] if states is None else
              [point_step(x,dy,st,order) for st in states])
        states=[o[0] for o in data]
        yy=hull(data[0][1][0],data[1][1][0])
        H=hull(data[0][1][1],data[1][1][1])
        # The cooperative order in (w,J) encloses all intermediate W.
        delta=(ar(e).sqrt()-ar(x).sqrt())
        speed=((yy+1)/H).sqrt()
        turn=speed-sign*((yy-1)/H).sqrt()
        theta=beta+span(delta)*turn
        X+=delta*speed*theta.cos()
        Z-=delta*speed*theta.sin()
        beta+=delta*turn
        count+=1
    target=coth(ar(tau))
    if not (states[0][0]>target and states[1][0]<target):
        raise ArithmeticError("shoot signs unresolved at fixed target B: "+
                              str((states[0][0],target,states[1][0])))
    JJ=hull(states[0][1],states[1][1])
    c=(JJ*(target+1)).sqrt()/2   # P=1, (2cP)^2=J(1+coth tau)
    finite("radial anchor",c,X,Z,beta)
    return c,beta,X/c,Z/c,dict(radial_cells=count,
        center_parameter_bracket=[str(W-width),str(W+width)],
        left_shoot_y=report_ball(states[0][0]),target_y=report_ball(target),
        right_shoot_y=report_ball(states[1][0]),normalized_c=report_ball(c),
        meridian_bending_angle=report_ball(beta),
        rim_label_zero_from_center=[report_ball(X/c),"0",report_ball(Z/c)])


def angular_jet(U,x,omega,order):
    F=[U];P=[x]
    for n in range(order):
        B=[]
        for i in range(3):
            terms=[cross(F[j][i],omega[n-j]) for j in range(n+1)]
            B.append([sum((row[k] for row in terms),arb(0))/(n+1) for k in range(3)])
        F.append(B)
        P.append([F[n][i][0]/(n+1) for i in range(3)])
    return F,P


def matvec(a,x):
    return [dot(v,x) for v in a]


def col(M,k):
    return [r[k] for r in M]


def apply_jet(F,P,x,tailF,tailP):
    m=len(F)
    ff=[[horner([F[n][i][j] for n in range(m)],x)+tailF
              for j in range(3)] for i in range(3)]
    pp=[horner([P[n][i] for n in range(m)],x)+tailP for i in range(3)]
    return ff,pp


def emin(x):
    finite("lower bound",x)
    return float(np.nextafter(float(x.lower()),-np.inf))


def emax(x):
    finite("upper bound",x)
    return float(np.nextafter(float(x.upper()),np.inf))


def rim(settings,params,c,beta,x,z,save):
    tau,v,sg=params
    n=settings['angular_cells'];nd=settings['offset_cells'];order=settings['angular_order']
    vmax=ar(Q(3,10))
    a=c*sg*(-ar(tau)).exp()
    zero=arb(0);one=arb(1)
    # Columns are e, inward T and inward N. Outward N=-column 2.
    cb,sb=beta.cos(),beta.sin()
    R0=[[zero,-cb,-sb],[one,zero,zero],[zero,sb,-cb]]
    y0=[x,zero,z]
    U=[[arb(int(i==j)) for j in range(3)] for i in range(3)]
    p=[arb(0) for _ in range(3)]
    h=arb.pi()/(2*n)
    # Uniform Taylor remainder of the orthogonal relative frame in operator norm.
    oms=[c+abs(a)+abs(ar(v))]+[abs(a)*2**i/math.factorial(i) for i in range(1,order)]
    bound=[one]
    for j in range(order):
        bound.append(sum((bound[k]*oms[j-k] for k in range(j+1)),arb(0))/(j+1))
    tailF=hull(-one,one)*bound[order]*h**order
    tailP=hull(-one,one)*bound[order-1]*h**order/order
    report=dict(proved_angle_cells=0,offset_cells_each=nd,physical_rim_radius_normalized=1,
        minimum_horizontal_squared=None,minimum_azimuth_rate=None,maximum_azimuth_rate=None,
        minimum_radius_rate_fixed_azimuth=None,first_unresolved=None)
    offsets=[hull(-vmax+2*vmax*j/nd,-vmax+2*vmax*(j+1)/nd) for j in range(nd)]
    limits=[None]*4
    def update(i,g,upper=False):
        w=emax(g) if upper else emin(g)
        if limits[i] is None or (w>limits[i] if upper else w<limits[i]):limits[i]=w
    for j in range(n):
        start=arb.pi()*j/(2*n);cs=(2*start).cos();sn=(2*start).sin()
        omega=[]
        for k in range(order-1):
            omega.append([-a*sn*(2**k)/math.factorial(k),
              -a*cs*(2**k)/math.factorial(k)-(c if k==0 else 0),
              -ar(v) if k==0 else zero])
            sn,cs=cs,-sn
        F,P=angular_jet(U,p,omega,order-1)
        uu,pp=apply_jet(F,P,span(h),tailF,tailP)
        U,p=apply_jet(F,P,h,tailF,tailP)
        E,T,Nin=(matvec(R0,col(uu,k)) for k in range(3));N=[-a for a in Nin]
        yy=[s+t for s,t in zip(y0,matvec(R0,pp),strict=True)]
        A=2*(start+span(h));l=c+a*A.cos();m=-a*A.sin()
        for k,d in enumerate(offsets):
            Y=[s+d*v0 for s,v0 in zip(yy,N,strict=True)]
            Yu=[(1+d*l)*ee+d*m*tt for ee,tt in zip(E,T,strict=True)]
            dist2=sum((square(e) for e in Y),zero);h2=square(Y[0])+square(Y[1])
            az=Y[0]*Yu[1]-Y[1]*Yu[0];azd=Y[0]*N[1]-Y[1]*N[0]
            # At fixed azimuth, u_d=-azd/az. These inequalities avoid
            # division in the pass gate and are valid on the whole offset cell.
            rr=az*dot(Y,N)-azd*dot(Y,Yu)
            finite("physical rim signs",h2,dist2,az,rr)
            if not (h2>0 and az>0 and 4*h2-az>0 and rr>0):
                report['first_unresolved']=dict(quarter=j,offset=k,horizontal=str(h2),
                    azimuth_numerator=str(az),four_minus_numerator=str(4*h2-az),
                    radial_rate_numerator=str(rr));return report
            update(0,h2);update(1,az/h2);update(2,az/h2,True);update(3,rr/(az*dist2.sqrt()))
        report['proved_angle_cells']=j+1
        if (j+1)%64==0:
            for key,lm in zip(('minimum_horizontal_squared','minimum_azimuth_rate','maximum_azimuth_rate',
                'minimum_radius_rate_fixed_azimuth'),limits,strict=True):report[key]=lm
            save(report)
    for key,lm in zip(('minimum_horizontal_squared','minimum_azimuth_rate','maximum_azimuth_rate',
        'minimum_radius_rate_fixed_azimuth'),limits,strict=True):report[key]=lm
    # Both material mirror rays are fixed by the exact disk frame. Use
    # enclosures only to select their signed half-axes, uniformly in d.
    fend=matvec(R0,col(U,2));yend=[q+r for q,r in zip(y0,matvec(R0,p),strict=True)]
    d=hull(-vmax,vmax)
    report['positive_axis_x']=emin(x+d*sb)
    report['positive_axis_y']=emin(yend[1]-d*fend[1])
    report['single_winding_and_offsets']=report['positive_axis_x']>0 and report['positive_axis_y']>0
    return report


def main():
    parser=argparse.ArgumentParser()
    for key in ('config','summary','disk','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    o=parser.parse_args();op=json.loads(o.config.read_bytes());o.out.mkdir(parents=True,exist_ok=True)
    tick=time.perf_counter_ns()
    doc=dict(status='entered',source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        old_two_dimensional_developments=0,old_bridge_fits=0,
        claim='one genuine disk and its material normal fibers; closed carrier and boundary normal cone separate')
    def save(report=None):
        if report is not None:doc['rim']=report
        doc['contained_ns']=time.perf_counter_ns()-tick
        out=o.out/'summary.tmp';out.write_text(json.dumps(doc,allow_nan=False,indent=2)+'\n');out.replace(o.out/'summary.json')
    try:
        ctx.prec=op['bits'];p=op['parent']
        checked(o.summary,p['summary_bytes'],p['summary_sha256']);checked(o.disk,p['disk_bytes'],p['disk_sha256'])
        par=json.loads(o.summary.read_bytes());row=par['designs'][op['design']]
        with np.load(o.disk,allow_pickle=False) as d:
            W=float(d['w'][0]);tau=Q.from_float(float(row['parameters'][2]));v=Q.from_float(float(row['parameters'][1]))
            sign=int(row['parameters'][3])
            if (par['source_sha256']!=p['source_sha256'] or row['disk']['file']['sha256']!=p['disk_sha256']
                or int(d['angle_sign'])!=sign or sign!=1 or W!=row['disk']['center_w']
                or tau!=Q.from_float(.29) or v!=Q.from_float(.145) or len(d['s'])!=len(d['w'])):
                raise ValueError("mismatch of returned positive polar disk")
        width=Q(op['initial_half_width'])
        c,beta,x,z,rec=anchored((tau,v,sign),Q.from_float(W),width,op['radial_cells'],op['radial_order'])
        doc.update(radial=rec,exact_tau=str(tau),exact_inward_slope=str(v),input_model=p);save()
        out=rim(op,(tau,v,sign),c,beta,x,z,save)
        doc['status']='certified whole normalized disk and all signed normal fibers' if out.get('single_winding_and_offsets') else 'incomplete directed rim signs'
        save(out)
        print('DIRECTED_REAL_POLAR_RETURN',json.dumps(doc,allow_nan=False,separators=(',',':')),flush=True)
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
