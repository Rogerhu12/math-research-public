"""Construct the two exact material end jets and certify polynomial and additive wide annulus metrics."""
from fractions import Fraction as Q
from math import comb,factorial
from flint import arb
import numpy as np
import r938_enclose_both_terminal_radius_moments_on_the_true_arclengths_of_the_frozen_wide_bezier_pair as moments
import r938_compare_the_certified_terminal_wide_radius_with_the_full_fixed_Fourier_rim_and_analytic_Smyth_disk as rim

ar,hull=moments.ar,moments.hull


def exact(value):
    return hull(ar(Q(value)),ar(Q(float(value))))


def sinjet(a):
    si=[a[0].sin()];co=[a[0].cos()]
    for n in range(1,len(a)):
        si.append(sum(j*a[j]*co[n-j] for j in range(1,n+1))/n)
        co.append(-sum(j*a[j]*si[n-j] for j in range(1,n+1))/n)
    return si


def polyadd(a,b,sg=1):
    return [(a[i] if i<len(a) else 0)+sg*(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))]


def prod(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return out


def shoulder():
    T=exact('.33111583628845487');A=exact('.30131541102249393');peak=exact('.9728883689320554')
    # Polynomial coordinates on each of the original four ramp intervals.
    b=[ar(0),exact('.045'),exact('.09'),exact('.91'),ar(1)]
    S=[0,0,0,0,35,-84,70,-20];complement=polyadd([1],S,-1)
    law=[[0,0,Q(1,4)],polyadd(prod(complement,[Q(1,4),Q(1,2),Q(1,4)]),S),[1],complement]
    gate=[[0],S,[1],[1]]
    I=[[ar(0)]+[ar(z)/(i+1) for i,z in enumerate(q)] for q in law]
    prior=[arb(0)]
    for j,q in enumerate(I):prior.append(prior[-1]+(b[j+1]-b[j])*sum(q))
    scale=peak/prior[-1];local=exact('.21')
    def vel(j,z,n):
        y=moments.polynomial_jet(I[j],z,n);width=b[j+1]-b[j]
        y=[v*width*scale for v in y];y[0]+=prior[j]*scale
        g=moments.polynomial_jet(gate[j],z,n);q=moments.mul(g,[u-v for u,v in zip(sinjet(y),y,strict=True)])
        return [local*(v+h) for v,h in zip(y,q,strict=True)]
    p=arb(1);n=256
    for j in range(3):
        total=arb(0)
        for k in range(n):
            a=ar(Q(k,n));c=ar(Q(k+1,n));z=(a+c)/2
            jet=vel(j,hull(a,c),4)
            err=abs(jet[4])/ar(120*n**5)
            total+=(vel(j,a,0)[0]+4*vel(j,z,0)[0]+vel(j,c,0)[0])/(6*n)+hull(-err,err)
        p+=T*(b[j+1]-b[j])*total
    d=abs(A-b[3]*T);p+=hull(-local*d,local*d)
    # The pre-existing donor estimate |y_t|<3.59 holds on either side of the join.
    y=prior[3]*scale+hull(-4*d,4*d)
    z=d/(T*(b[4]-b[3]))
    rate=hull(ar(1),moments.polynomial_jet(complement,hull(arb(0),z),0)[0])
    return [p,local*y.sin(),local*y.cos()*scale*rate/T]


def disk(bank,op):
    W,c=ar(Q(float(bank['w'][0]))),ar(Q(float(bank['c'])))
    a=exact(op['pole_station'])-exact(op['right_station']);P=exact('.37')
    p,v,row=rim.smyth(W,c,P,a,op['degree'])
    # p=q exp(w/2)/(2c/P), hence exp(-2w)=(q P/(2c p))^4.
    q=hull(ar(Q(row['q'][0])),ar(Q(row['q'][1])))
    K=(c/P)**2*(1-(q*P/(2*c*p))**4)
    return [p,v,-K*p],row


def interval_from_pair(v):
    return hull(ar(Q(float(v[0]))),ar(Q(float(v[1]))))


def endpoint_acc(definition,sign,negative):
    cc=np.asarray(definition['meridians']);w=definition['W'];q=definition['Q']
    def curvature(c,last):
        n=len(c)-1
        x,y=([ar(Q(float(v))) for v in col] for col in zip(*c,strict=True))
        def deriv(z):
            d=[n*(b-a) for a,b in zip(z[:-1],z[1:],strict=True)]
            a=[(n-1)*(v-u) for u,v in zip(d[:-1],d[1:],strict=True)]
            k=-1 if last else 0
            return d[k],a[k]
        dx,ax=deriv(x);dy,ay=deriv(y)
        v2=dx**2+dy**2
        return (dy*ax-dx*ay)/(v2*v2.sqrt())
    def act(x):
        return moments.smooth([x])[0][0]
    out=[]
    for j,t in enumerate((0,-1)):
        fs=[curvature(z,j) for z in cc];F=fs[0]*fs[1]
        e=[ar(Q(float(v))) for v in definition['gate']]
        gamma=act((ar(j)-e[0])/(e[1]-e[0]))*act(-fs[0]/ar(Q(float(negative))))*act(-fs[1]/ar(Q(float(negative))))
        out.append(F*(ar(Q(float(w[t])))*F/(F**2+ar(Q(float(sign)))**2).sqrt()-ar(Q(float(q[t])))*gamma))
    return out


def control(jet,left,L):
    p,v,h=jet
    return [p,p+left*L*v/5,p+2*left*L*v/5+L*L*h/20]


def hermite(left,right,L):
    return control(left,1,L)+control(right,-1,L)[::-1]


def elevate(c,n):
    m=len(c)-1
    return [sum(ar(Q(comb(m,j)*comb(n-m,k-j),comb(n,k)))*c[j]
                for j in range(max(0,k-n+m),min(m,k)+1)) for k in range(n+1)]


def bp(a,b):
    m,n=len(a)-1,len(b)-1
    return [sum(ar(Q(comb(m,j)*comb(n,k-j),comb(m+n,k)))*a[j]*b[k-j]
                for j in range(max(0,k-n),min(m,k)+1)) for k in range(m+n+1)]


def derivative(c,L):
    n=len(c)-1
    return [n*(v-u)/L for u,v in zip(c[:-1],c[1:],strict=True)]


def gauss(A,Qc,L,kmax,depth):
    P1=derivative(Qc,L);P2=derivative(P1,L);A1=derivative(A,L)
    d1=bp(bp(A,Qc),P2);d2=bp(A,bp(P1,P1));d3=bp(bp(Qc,P1),A1)
    num=[2*u-v-w for u,v,w in zip(d1,d2,d3,strict=True)]
    den=[4*v for v in bp(bp(A,A),bp(Qc,Qc))]
    num=elevate(num,len(den)-1)
    def check(groups,st):
        amin,qmin,p,n=[min(moments.old.lower(c) for c in g) for g in groups]
        if min(amin,qmin,p,n)>0:return [amin,qmin,p,n,1]
        if st==depth:return [amin,qmin,p,n,0]
        pairs=[moments.old.split(g) for g in groups]
        left=check([x[0] for x in pairs],st+1)
        right=check([x[1] for x in pairs],st+1)
        return [min(x,y) for x,y in zip(left,right,strict=True)]
    k=ar(Q(kmax))
    return check((A,Qc,[k*v+d for v,d in zip(den,num,strict=True)],
              [k*v-d for v,d in zip(den,num,strict=True)]),0)


def local_repair(left,right,L,field,definition,terminal,oldcells,op):
    acc=endpoint_acc(definition,op['sign_scale'],op['negative_curvature_blend'])
    pv=[ar(Q(float(x))) for x in field['physical'][0,:2]]
    ends=[pv+[acc[0]],[interval_from_pair(terminal['terminal_radius']),interval_from_pair(terminal['terminal_slope']),acc[1]]]
    correction=[[a-b for a,b in zip(t,old,strict=True)] for t,old in zip((left,right),ends,strict=True)]
    base_floor=min(float(x[0]) for x in oldcells['radius'])
    Kmax=max(abs(float(v)) for row in oldcells['gauss'] for v in row)
    sz=L*ar(Q(op['repair_fraction']))
    ds=[];ss=[]
    for a,b,c in correction:
        b0=abs(a)+sz*abs(b)+sz**2*abs(c)/2
        b1=abs(b)+sz*abs(c)
        # |chi'|<=15/8, |chi''|<=6 for the decreasing quintic on [0,1].
        ds.append(b0);ss.append(abs(c)+2*ar(Q(15,8))*b1/sz+6*b0/sz**2)
    d=max(moments.old.upper(v) for v in ds);e=max(moments.old.upper(v) for v in ss)
    floor=ar(Q(base_floor));du=ar(Q(d));eu=ar(Q(e))
    if not floor>du:raise ArithmeticError('The correction could reach zero radius')
    K=(ar(Q(Kmax))+eu/floor)/(1-du/floor)
    return correction,dict(abs_radius_change_upper=d,abs_second_derivative_change_upper=e,
        new_radius_lower=moments.old.lower(floor-du),whole_middle_absolute_K_upper=moments.old.upper(K),
        both_exact_donor_two_jets=True)
