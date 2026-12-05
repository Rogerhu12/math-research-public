"""Enclose separately the widths of the two reflected copies of the original spherical disk and of the terminal noncircular waist. Their independent horizontal translations drop from the two within-group support differences."""
import argparse
import json
import math
import time
from fractions import Fraction as F
from pathlib import Path
from flint import arb,ctx
import numpy as np

import r939_certify_the_direction_independent_width_of_the_new_spinning_caps_and_equal_perimeter_waist_against_the_entire_repaired_initial_spindle as old

ar=old.ar
TAU=2*np.pi


def faces(groups):
    return [np.asarray([[float(v.mid()) for v in p] for p in g]) for g in groups]

def cover(groups,goal):
    M=faces(groups);work=[(i,j,7,28) for i in range(7) for j in range(28)]
    floor=None;levels=[]
    for k in range(11):
        new=[];done=0
        for i,j,n,m in work:
            alpha=arb.pi()*ar(F(2*i+1,4*n));beta=2*arb.pi()*ar(F(2*j+1,2*m))
            midpoint=np.array([float((alpha.cos()*beta.cos()).mid()),float((alpha.cos()*beta.sin()).mid()),float(alpha.sin().mid())])
            # Both chosen points belong to the same independently translated piece.
            take=max(((float(np.ptp(A@midpoint)),group,np.argmin(A@midpoint),np.argmax(A@midpoint)) for group,A in enumerate(M)),key=lambda z:z[0])
            _,g,neg,pos=take
            a=(arb.pi()*ar(F(i,2*n))).union(arb.pi()*ar(F(i+1,2*n)))
            b=(2*arb.pi()*ar(F(j,m))).union(2*arb.pi()*ar(F(j+1,m)))
            direction=(a.cos()*b.cos(),a.cos()*b.sin(),a.sin())
            diff=sum(w*(v-u) for w,v,u in zip(direction,groups[g][pos],groups[g][neg]))
            if diff>goal:
                lo=old.down(diff);floor=lo if floor is None else min(floor,lo);done+=1
            else:new.extend((2*i+di,2*j+dj,2*n,2*m) for di in (0,1) for dj in (0,1))
        levels.append([len(work),done,len(new)]);work=new
        if not work or len(work)>60000:break
    return dict(complete=not work,floor=floor,levels=levels,unresolved=len(work))


def forecast(groups):
    xy=faces(groups)
    a,b=np.meshgrid(np.linspace(0,np.pi/2,65),TAU*np.arange(160)/160,indexing='ij')
    D=np.stack((np.cos(a)*np.cos(b),np.cos(a)*np.sin(b),np.sin(a)),axis=-1).reshape(-1,3)
    return min(np.max(np.stack([np.ptp(d@g.T,axis=1) for g in xy]),axis=0).min() for d in np.array_split(D,32))


def main(a,c):
    ctx.prec=152;start=time.perf_counter();src=old.bridge.original.Source(a,c)
    _,waist=old.wafer(src.wide)
    # Only the changed terminal curve is used. Its first material point is fixed exactly as in the previous certificate.
    waist=[[x,y,ar(F(float(.01)))] for x,y in waist]
    waist+= [[x,y,-z] for x,y,z in waist]
    fit=old.bridge.arc.base.parameters(np.asarray(c['shoulder_refinement']['disk_velocity']))
    P=old.cap_points(F(0),fit,112)
    initial_upper=arb('0.733036756005')
    out=dict(original_slab_halfwidth_upper='0.733036756005',waist_points=len(waist),cap_points=len(P),cases=[])
    for label,angle,decrease in [('original caps',F(0),F(0)),('all small yaws and rigid lifts',F(1,10),F(17,100))]:
        # For elevation >=0 either sign of the vertical displacement is
        # accounted by using a box. Larger positive lifts cannot reduce the
        # complete paired reflected width: it is the max of the within-upper
        # width and of upper/lower support differences with nonnegative |z|.
        theta=ar(-angle).union(ar(angle));co=theta.cos();si=theta.sin()
        top=[[x*co-y*si,x*si+y*co,z-ar(decrease)] for x,y,z in P]
        if min(old.down(z) for x,y,z in top)<=0:raise ArithmeticError('Cap crosses the plane')
        cap=top+[[x,y,-z] for x,y,z in top];groups=[cap,waist]
        estimate=float(forecast(groups));goal=F(math.floor(100*(estimate-(.035 if not angle else .33))),100)
        if goal<=2*F('0.733036756005'):goal=F(147,100)
        result=cover(groups,ar(goal));result.update(label=label,yaw_range=str(angle),lower_vertical_lift=str(-decrease),
             proposed_width=str(goal),forecast=estimate)
        if result['complete']:result['unmarked_lower']=old.down((ar(goal)-2*initial_upper)/2)
        out['cases'].append(result)
        out['seconds']=time.perf_counter()-start;(a.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')
    out['status']='complete';(a.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('input','out','config'):p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
