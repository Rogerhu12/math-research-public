"""Bind the two constants used by the finite-tolerance moment inequality to one frozen target."""
from fractions import Fraction as Q
from math import comb
import numpy as np
from c9e73f4a_mobile_embedding import Spline
from c9e73f4a_core_metric_bound import poly,add,mul,diff,spline_piece,gate

def bernstein(p,n):
    return [sum(Q(comb(j,i),comb(n,i))*p[i] for i in range(min(j,len(p)-1)+1)) for j in range(n+1)]

def halve(v):
    lo=[];hi=[]
    while len(v)>1:
        lo.append(v[0]);hi.append(v[-1]);v=[(a+b)/2 for a,b in zip(v,v[1:])]
    return lo+v,v+hi[::-1]

def modulus_rows(a,r,w,depth):
    if depth:
        a0,a1=halve(a);r0,r1=halve(r)
        x=modulus_rows(a0,r0,w/2,depth-1);y=modulus_rows(a1,r1,w/2,depth-1)
        return x[0]+y[0],x[1]+y[1]
    if min(r)<=0 or min(a)<=0:raise ArithmeticError('unable to enclose positive metric')
    ratios=[p/q for p,q in zip(a,r)];return w*min(ratios),w*max(ratios)

def target_bounds(ch,c,physical_radius,depth=4):
    off=ch.nv+ch.nq
    knots=list(map(Q,ch.R.t));C=np.array(ch.R.c,dtype=int)
    if not np.array_equal(C,ch.R.c):raise ValueError('nonintegral spline embedding')
    rx=Spline(knots,C@np.array(list(map(Q,c[off:off+ch.nr])),dtype=object))
    ax=Spline(knots,C@np.array(list(map(Q,c[-ch.nr:])),dtype=object))
    vf,full,base,cut=map(Q,(ch.hard,ch.transition,ch.flat,.91));L,rho=map(Q,(ch.L,ch.rho))
    edges=sorted(set(knots+[vf,full,base,cut]))
    lo=hi=slope=Q(0)
    for l,r in zip(edges,edges[1:]):
        w=r-l;hard=gate(l,r,vf,full);open_gate=add(poly(Q(1)),-hard);smooth=gate(l,r,base,cut)
        a=add(poly(L),mul(open_gate,spline_piece(ax,l,r)));lin=poly(rho+L*(1-l),-L*w)
        spans=[]
        for r0 in set(physical_radius):
            lift=add(r0*smooth,mul(add(poly(Q(1)),-smooth),lin))
            R=add(r0*hard,mul(open_gate,add(lift,spline_piece(rx,l,r))));D=diff(R,w)
            p=max(len(a),len(R))-1;spans.append(modulus_rows(bernstein(a,p),bernstein(R,p),w,depth))
            p=max(len(a),len(D))-1;av=bernstein(a,p);der=bernstein(D,p)
            if min(av)<=0:raise ArithmeticError('unable to enclose radial speed')
            slope=max(slope,2*max(abs(y/x) for x,y in zip(av,der)))
        lo+=min(x[0] for x in spans);hi+=max(x[1] for x in spans)
    return lo,hi,slope

def bounds(lo,hi,slope,eps=Q(1,10**6)):
    # sqrt((1+e)/(1-e))<1/(1-e); -log(1-e)<=e/(1-e).
    gam=eps/(1-eps);span_lo=lo/(1+gam);span_hi=hi*(1+gam);pi_lo=Q(314159,100000);pi_hi=Q(355,113)
    d=2*gam+(18*gam/(1-18*gam))**2
    b=eps/(1-eps)+slope*hi/pi_lo*(1+d)*gam+d+d*d
    return {m:max((pi_hi*pi_hi/t+Q(m*m,2)*t)*b for t in (span_lo,span_hi)) for m in (1,2,4,6,8)}

if __name__=='__main__':
    from pathlib import Path
    from c9e73f4a_transport_parent import reopen
    import sys,json
    a=sys.argv[1:];g,ch,c,_,radius,audit=reopen(*[Path(s) for s in a[:4]],a[4],Path(a[5]),Path(a[6]))
    R=Q(ch.fixed_radius);lo,hi,slope=target_bounds(ch,c,[R])
    t=lambda q:[str(q.numerator),str(q.denominator)]
    approx=lambda q:float(q)
    b=bounds(lo,hi,slope)
    result={'T_bounds':[float(lo),float(hi)],'L_bound':float(slope),'moment_bounds':{k:float(v) for k,v in b.items()},'r0':str(R),'rational_rounded_upper_in_1e-10':{k:(v.numerator*10**10+v.denominator-1)//v.denominator for k,v in b.items()}}
    print(json.dumps(result),flush=True)
