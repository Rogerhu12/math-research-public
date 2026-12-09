"""Exact interior times and material anchor enclosures for contiguous restrictions of the released 80/256 world."""
from fractions import Fraction as F
import numpy as np
from flint import arb
from endpoint_conformal_proof import endpoint_area,initial_cap,transformed
from forward_bounds import I
from time_dependent_material_clocks_of_frozen_section import at,DEN,SH,fr
from registered_harmonic_balanced import points
from geometry import Basis

def combine(knots,t,smooth):
    i=int(np.clip(np.searchsorted(knots,t,side='right')-1,0,len(knots)-2))
    u=(F(float(t))-F(float(knots[i])))/(F(float(knots[i+1]))-F(float(knots[i])))
    if not 0<=u<=1:raise ValueError('time outside the two bounding knots')
    return i,u*u*(3-2*u) if smooth else u

def exact_parameter(maps,t):
    i,f=combine(maps['knots'],t,False);q=maps['centers'];den=int(maps['denominator'])
    return [(int(x)*(1-f)+int(y)*f)/den for x,y in zip(q[i],q[i+1])]

def coefficient_enclosure(chart,old,ix,registered,t):
    cs=[];Q=2**40
    for knots,z,d in ([(chart['nodes'],c,chart['denominator']) for c in chart['layers']]
                     +[(old['time'],old['chart'][ix],int(old['chart_denominator']))]):
        i,h=combine(knots,t,True)
        a,b=h.numerator,h.denominator
        Z=(z[i].astype(object)*(b-a)+z[i+1].astype(object)*a)*Q
        vd=int(d)*b
        c=np.asarray((2*Z+vd)//(2*vd),np.int64)
        # Each coefficient differs by at most 1/(2Q). For gradient transfer we
        # use the exact convex hull of the adjacent original control differences.
        lip=[]
        for k in (0,1):
            lip.append([arb(c.shape[j])*max(int(abs(np.roll(v[...,k],-1,axis=j)-v[...,k]).max())
                         for v in (z[i],z[i+1]))/int(d) for j in (0,1)])
        cs.append((c,Q,lip))
    i,h=combine(registered['shift_time'],t,True)
    beta=[(1-h)*F(float(x))+h*F(float(y)) for x,y in zip(registered['registered_shift'][i],registered['registered_shift'][i+1])]
    return cs,beta

def marked(P,q,cs,beta,b):
    y=np.asarray(q,float).copy();err=[arb(0),arb(0)]
    for c,den,L in cs:
        for k in range(2):
            V=np.zeros((*c.shape[:2],3),np.int64);V[...,0]=c[...,k]
            exact=fr(F(float(y[k])))+at(V,y,den)[0]
            mid=float(exact.mid());rad=abs(exact-fr(F(mid)))
            err[k]=(err[k]+sum(e*l for e,l in zip(err,L[k]))+arb(1)/(2*den)+rad).upper()
            y[k]=mid
    for k in range(2):
        exact=fr(F(float(y[k])))+fr(beta[k]);y[k]=float(exact.mid())
        err[k]=(err[k]+abs(exact-fr(F(float(y[k]))))).upper()
    pos=at(P,y,DEN)
    for k in range(3):
        rad=sum(err[j]*SH[j]*int(abs(np.roll(P[...,k],-1,axis=j)-P[...,k]).max())/DEN for j in range(2))
        pos[k]+=arb(0,rad.upper())
    return transformed(pos,[fr(q) for q in b])

def bound_end(P,b):
    v=np.array([float(x) for x in b]);bb=I(np.nextafter(v,-np.inf),np.nextafter(v,np.inf))
    d,tr=initial_cap(P,bb);area=endpoint_area(P,bb,sub=3)
    q=points((103,113),.341);X=Basis(q,*SH,0).jets(P/DEN)[:,0]
    w=1-2*(X@v)+(v@v)*(X*X).sum(axis=1);Y=(X-(X*X).sum(1)[:,None]*v)/w[:,None]
    lo=arb(0)
    for i in np.linspace(0,len(q)-1,12,dtype=int):
        for _ in range(5):
            j=int(np.argmax(((Y-Y[i])**2).sum(1)))
            z=np.array(transformed(at(P,q[i],DEN),[fr(x) for x in b]),object)
            h=z-np.array(transformed(at(P,q[j],DEN),[fr(x) for x in b]),object)
            dist=(h@h).sqrt().lower()
            if dist>lo:lo=dist
            i=j
    return d,tr,area,lo
