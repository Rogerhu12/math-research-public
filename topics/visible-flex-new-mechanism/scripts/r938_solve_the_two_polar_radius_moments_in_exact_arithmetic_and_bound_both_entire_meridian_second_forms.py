"""Correct two radius weights against the analytic polar endpoint and bound the entire longitudinal curvature on both meridians."""
from fractions import Fraction as F
from math import comb
import numpy as np
from flint import arb,fmpq,ctx

def A(x):
    q=F(x);return arb(fmpq(q.numerator,q.denominator))
def coeff(x,i,knots,c):
    n=len(c);k=min(n-1,sum(v<=x for v in knots)-1);a=c[k-2:k+1].copy()
    for depth in (1,2):
        for j in range(2,depth-1,-1):
            p=k-2+j;f=(x-knots[p])/(knots[p+3-depth]-knots[p]);a[j]=(1-f)*a[j-1]+f*a[j]
    return a[2]
def product(a,b):
    R=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):R[i+j]+=x*y
    return R
def controls(poly,n):
    return [sum(a*comb(i,j)/comb(n,j) for j,a in enumerate(poly) if j<=i) for i in range(n+1)]
def refine(c):
    if len(c)==1:return c,c
    v=c[:];l=[v[0]];r=[v[-1]]
    while len(v)>1:
        v=[(a+b)/2 for a,b in zip(v,v[1:])];l.append(v[0]);r.append(v[-1])
    return l,r[::-1]
def bounds(c,depth=3):
    if depth:
        f,g=refine(c);return [*bounds(f,depth-1),*bounds(g,depth-1)]
    return [min(float(v.lower()) for v in c),max(float(v.upper()) for v in c)]
def certify(data,C,w,o):
    ctx.prec=160;knots=list(map(lambda x:F(float(x)),data['knots']));wn=list(map(lambda x:F(float(x)),C.knots))
    L=F(float(data['parameters'][4]));r=F(344,1000);B=A(1/r)
    knots_all=sorted(set(knots+wn));cd=[]
    for row in data['controls']:
        t=[F(float(x)) for x in row];cd.append([-3*(t[i+1]-t[i])/(L*(knots[i+4]-knots[i+1])) for i in range(len(t)-1)])
    spans=[];e0=[F(0)]*len(w);e1=e0.copy()
    for a,b in zip(knots_all,knots_all[1:]):
        h=L*(b-a);m=(a+b)/2;j=min(len(wn)-2,sum(t<=m for t in wn)-1);alpha=(a-wn[j])/(wn[j+1]-wn[j]);beta=(b-a)/(wn[j+1]-wn[j])
        cp=[]
        for row in cd:
            u,v,z=[coeff(t,0,knots[1:-1],row) for t in (a,m,b)];cp.append([u,4*v-3*u-z,2*(u+z-2*v)])
        n=product(*cp)
        for k,pol in [(j,[1-alpha,-beta]),(j+1,[alpha,beta])]:
            hcoef=product(n,pol);mass=sum(v/(i+1) for i,v in enumerate(hcoef));moment=sum(v/(i+2) for i,v in enumerate(hcoef))
            e0[k]-=h*mass;e1[k]-=L*h*((1-a)*mass-(b-a)*moment)
        spans.append((h,j,alpha,beta,cp))
    wf=list(map(lambda a:A(float(a)),w));b,q,h,H=[A(float(u)) for u in data['parameters'][:4]];p1=b/h*(h*q).sin();v1=-(h*q).cos()
    p0,v0,_=[A(float(k)) for k in o['left']];dp=p1-p0-A(L)*v0-sum(A(a)*z for a,z in zip(e1,wf));dv=v1-v0-sum(A(a)*z for a,z in zip(e0,wf))
    choices=[j for j in range(1,len(w)-1) if abs(w[j])>1e-5]
    pairs=[(abs(e1[i]*e0[j]-e1[j]*e0[i]),i,j) for i in choices for j in choices if i<j]
    _,i,j=max(pairs);det=A(e1[i]*e0[j]-e1[j]*e0[i])
    di=(A(e0[j])*dp-A(e1[j])*dv)/det;dj=(A(e1[i])*dv-A(e0[i])*dp)/det
    wf[i]+=di;wf[j]+=dj;p=p0;v=v0;lo=1e9;left=1e9;right=1e9;unknown=0
    for l,k,alpha,beta,cp in spans:
        h=A(l);ww=[(1-A(alpha))*wf[k]+A(alpha)*wf[k+1],A(beta)*(wf[k+1]-wf[k])]
        ns=[[A(t) for t in row] for row in cp];prod=product(*ns);m=product(ww,prod)
        pp=[p,h*v]+[-h*h*z/((k+1)*(k+2)) for k,z in enumerate(m)]
        p=sum(pp);v-=h*sum(z/(k+1) for k,z in enumerate(m));pb=controls(pp,7)
        bound=bounds(pb);lo=min(lo,min(bound))
        for j0 in range(2):
            mixed=controls(product(ww,ns[1-j0]),7)
            val=min(min(bounds([B*a+s*z for a,z in zip(pb,mixed)])) for s in (-1,1))
            if not j0:left=min(left,val)
            else:right=min(right,val)
        if min(bounds(controls(ww,1)))<0 and min(bounds(controls(prod,4)))<0:unknown+=1
    return dict(pivots=[i,j],correction_bound=max(float(abs(di).upper()),float(abs(dj).upper())),
          P_lower=lo,BP_minus_abs_Wn_lower=[left,right],opposite_sign_unresolved_spans=unknown,total_spans=len(spans),
          endpoint_residual_enclosure=[[float((p-p1).lower()),float((p-p1).upper())],[float((v-v1).lower()),float((v-v1).upper())]],
          exact_definition='Keep the dyadic released heading data, radius knots and all nonpivot W weights. Solve the two linear integral equations for the indicated pivots against the exact b/h*sin(h*q) and -cos(h*q).')
