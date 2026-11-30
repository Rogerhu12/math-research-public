"""Directed endpoint noncongruence test for actual periodic waist fields."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
import argparse
import hashlib
import importlib.util
import json
import numpy as np

def load(n):
    spec=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

T=load('3f95_strong_waist_complete_field_tube')
D,S,I,rat=T.D,T.S,T.I,T.rat

def enclosing_sum(v):
    while len(v.l)>1:
        if len(v.l)%2:v=I(np.append(v.l,0.),np.append(v.h,0.))
        v=v[::2]+v[1::2]
    return v[0]

def speed(v,outer,early,second):
    side=1 if outer else -1
    shape=S.box(S.F.lo,S.F.hi) if outer else rat(Q(1,5))
    sw=(2-v.square()).sqrt()
    y=side*v*sw
    d1=side*2*(1-v.square())/sw
    d2=side*(-4*v/sw+2*v*(1-v.square())/S.powi(sw,3))
    ry=rat(S.a)+6*shape*S.powi(y,5)
    r1=ry*d1
    if early:
        x=v/rat(S.d)
        f1=rat(S.d)*S.powi(x,4)*(5-6*x+2*x.square())
        f2=S.powi(x,3)*(20-30*x+12*x.square())
        f3=60*x.square()*(1-x).square()/rat(S.d)
    else:
        f1=2*v-rat(S.d);f2=I(2);f3=I(0)
    z1=-rat(S.c)*f1
    norm=(r1.square()+z1.square()).sqrt()
    if not second:return norm
    d3=side*(I(-4)/sw+(2-10*v.square())/S.powi(sw,3)+6*v.square()*(1-v.square())/S.powi(sw,5))
    r2=ry*d2+30*shape*S.powi(y,4)*d1.square()
    r3=ry*d3+90*shape*S.powi(y,4)*d1*d2+120*shape*S.powi(y,3)*S.powi(d1,3)
    z2=-rat(S.c)*f2;z3=-rat(S.c)*f3
    return ((r2.square()+z2.square()+r1*r3+z1*z3)/norm
              -(r1*r2+z1*z2).square()/S.powi(norm,3))

def length(outer,n):
    total=I(0);idx=I(np.arange(n))
    for start,end,early in ((Q(0),S.d,True),(S.d,Q(1),False)):
        cell=rat((end-start)/n)
        lo=rat(start)+cell*idx
        hi=lo+cell
        box=I(lo.l,hi.h)
        midpoint=lo+cell/2
        # Taylor around the midpoint. Integrating its signed linear part gives zero.
        err=cell.square()*T.mag(speed(box,outer,early,True))/24
        total=total+cell*enclosing_sum(T.wide(speed(midpoint,outer,early,False),err))
    return total

def marker_jet(c,terminal,j,u,q,signed_speed):
    spans=c.shape[1];m=(c.shape[2]-1)//2
    ca,sa=D.trig(u,1),D.trig(u,1,False)
    cos=[D.trig(u,k) for k in range(1,m+1)]
    sin=[D.trig(u,k,False) for k in range(1,m+1)]
    angles=[I(1),*cos,*sin]
    ders=[I(0),*[-(k+1)*b for k,b in enumerate(sin)],*[(k+1)*b for k,b in enumerate(cos)]]
    z=D.time_ctrl(c,terminal)
    controls=D.angular_controls(z,angles)[:,0]
    du=D.angular_controls(z,ders)[:,0]
    ix=(np.arange(spans)+1)%spans
    dc=spans*(controls[ix]-controls);d2=spans*(dc[ix]-dc)
    duq=spans*(du[ix]-du)
    # Binary midpoint is merely a free choice of rational evaluation center.
    center=Q(float(q.l+(q.h-q.l)/2))
    def eval_at(table,der,degree):
        ids,weights=T.basis_values(center,spans,degree)
        value=sum((rat(w)*table[i] for i,w in zip(ids,weights,strict=True)),I(np.zeros(3)))
        lip=I(np.max(D.absmax(der),axis=0))
        return T.wide(value,T.mag(q-rat(center))*lip)
    pos=eval_at(controls,dc,5);v=eval_at(dc,d2,4)*signed_speed;az=eval_at(du,duq,5)
    r=rat(Q(101,100));dr=rat(Q(3,25))
    base=D.stack([r*ca,r*sa,rat((1 if j==1 else -1)*S.c*S.fz)])
    dv=D.stack([dr*ca,dr*sa,I(0)])+v
    dau=D.stack([-r*sa,r*ca,I(0)])+az
    nz=dv[0]*dau[1]-dv[1]*dau[0]
    return base+pos,nz

def bounds(z):return [float(z.l),float(z.h)]

def measure(file,expected,n):
    c,spans,modes,degree=D.read_field(file)
    key=hashlib.sha256(np.asarray(c,dtype='<f8').tobytes()).hexdigest()
    if key!=expected:raise ValueError(('actual field digest mismatch',key,expected))
    outer,inner=length(True,n),length(False,n);L=2*(outer+rat(Q(3,25))+inner)
    upper=(outer+rat(Q(11,100)))/L
    # There are flat meridians on both sides; in normalized arclength the
    # two identical marker radii 1.01 have coordinates q and 1-q.
    poses=[];normals=[]
    for terminal in (False,True):
        points=[]
        for j,u in ((1,Q(0)),(1,Q(1,3)),(1,Q(2,3)),(4,Q(0))):
            point,nz=marker_jet(c,terminal,j,u,upper if j==1 else 1-upper,
                                (-1 if j==1 else 1)*rat(Q(3,25))/L)
            points.append(point);normals.append(bounds(nz))
        poses.append(points)
    results=[]
    for i,j in combinations(range(4),2):
        a,b=(S.norm2([z for z in (p[i]-p[j])]) for p in poses)
        gap=max(float((a-b).l),float((b-a).l))
        results.append(dict(pair=[i+1,j+1],start=bounds(a),end=bounds(b),gap_lower=gap))
    return dict(field=key,space=[spans,modes,degree],outer_length=bounds(outer),inner_length=bounds(inner),
                marker_q=bounds(upper),signed_horizontal_determinants=normals,distances_squared=results,
                distinct_endpoint_images=all(l>0 or h<0 for l,h in normals) and any(z['gap_lower']>0 for z in results))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('field');p.add_argument('--expected',required=True)
    p.add_argument('--cells',type=int,default=4096);o=p.parse_args()
    if o.cells<32:raise ValueError('use at least 32 cells in both smooth intervals')
    out=measure(o.field,o.expected,o.cells);print(json.dumps(out),flush=True)
    if not out['distinct_endpoint_images']:raise SystemExit(1)
