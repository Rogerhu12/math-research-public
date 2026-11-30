"""Directed comparisons at the retained quarter pair and on the initial mild generator."""
from fractions import Fraction as Q
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import profile,WALLRAD,RAD,MAXANGLE,MUMIN
from math import pi

def controls(P,k,order):
    a=[Q.from_float(float(v)) for v in P.c[:,k]]
    h=Q.from_float(float(P.x[k+1]))-Q.from_float(float(P.x[k]))
    for _ in range(order):a=[(len(a)-1)*(y-x)/h for x,y in zip(a[:-1],a[1:])]
    return a

def at(P,arg):
    xs=[Q.from_float(float(v)) for v in P.x];i=next(i for i in range(len(xs)-1) if xs[i]<=arg<=xs[i+1])
    a=controls(P,i,0);w=(arg-xs[i])/(xs[i+1]-xs[i])
    while len(a)>1:a=[(1-w)*x+w*y for x,y in zip(a[:-1],a[1:])]
    return a[0]-Q.from_float(float(P.c[0,0]))

def checks():
    _,quarter=profile(WALLRAD,pi/2,1.);_,mild=profile(RAD,MAXANGLE,MUMIN)
    c,j=[at(P,Q(5,32)) for P in quarter]
    data=[]
    for P in mild:
        rows=[[z for i in range(len(P.x)-1) for z in controls(P,i,k)] for k in (1,2)]
        data.append((min(rows[0]),max(rows[0]),max(map(abs,rows[1]))))
    (vx,Vx,ax),(vz,Vz,az)=data
    # Under the flattening, curvature in original arclength scales by 1-a.
    kb=(max(abs(vx),abs(Vx))*az+max(abs(vz),abs(Vz))*ax)/vx**3
    return dict(quarter_radius_increment=str(c),quarter_height_increment=str(j),mild_curvature_upper=str(kb),
        comparisons=dict(quarter_horizontal=c>Q(147,1000),quarter_vertical=0<=j<Q(42,1000),
                         horizontal_speed=vx>Q(99999,100000),mild_curvature=kb<Q(1,10)))
