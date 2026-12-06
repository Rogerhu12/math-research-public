"""Support-function lower tests using every positive duration, in both true source orders."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
import math
import sys
import time

import numpy as np
from flint import arb,ctx
import r940_resolve_only_the_850_remaining_meridian_phase_cells_by_cancellation_free_arc_chords_and_pairwise_material_subdivision as physical

probe=physical.probe;arc=physical.arc;band=physical.band;Q=physical.Q;r=physical.r
RAYS=[(1,0,1),(0,1,1),(3,4,5),(4,3,5),(5,12,13),(12,5,13),(20,21,29),(21,20,29)]
TRIPLES=list(combinations(range(5),3))


def dual_data(A,B):
    mid=np.array([[float(u.mid()) for u in row] for row in A]);u=np.array([float(x.mid()) for x in B])
    candidates=[]
    for js in TRIPLES:
        M=mid[:,js]
        if abs(np.linalg.det(M))>1e-10:
            J=np.array(js)
            inv=np.linalg.inv(M)
            candidates.append((J,inv,inv@u))
    return mid,u,candidates


def certified_support(M,tar,duals,co):
    # The preliminary double arithmetic only chooses a dual vector. Its correction is
    # tested against all five actual outward interval costs and the true length bound.
    A,B,options=duals
    v=np.array([float(x.mid()) for x in co])
    best=0.;mu=np.zeros(3)
    best=float(np.min(v))*6.44 if np.min(v)<0 else 0.
    for J,inv,t in options:
        y=v[J]@inv
        pred=float(y@B+6.44*min(0.,np.min(v-y@A)))
        if pred>best:best=pred;mu=y
    y=[Q(float(u)) for u in mu]
    reduced=min([Q(0)]+[(co[j]-sum((y[i]*M[i][j] for i in range(3)),Q(0))).lower() for j in range(5)])
    return sum((y[i]*tar[i] for i in range(3)),Q(0))+Q(F(161,25))*reduced


def side_supports(k,lo,hi,cfg,refine):
    A,B,_,_=probe.constants(lo,hi,k,1,cfg);duals=dual_data(A,B)
    d=band.data(lo,hi)
    # This includes both full disks and the straight x collar of width .15.
    xmax=d['ax']+Q(.03)*d['co']+Q(.15)
    nx=abs(d['si']).upper()+Q(0)
    delta=(1-(d['Pmax']*d['qm'])**2).sqrt()
    nx=band.interval(lo,hi)*d['Pmax']/delta
    ny=d['qm']/(band.interval(lo,hi)*delta)
    x0,y0,g=probe.heading_frame(lo,hi,1)
    row0,row1=cfg['paths'][1][k:k+2]
    t=(Q(row0[0])-band.interval(lo,hi))/(Q(row0[0])-Q(row1[0]))
    a=physical.linear(row0[2],row1[2],t);b=physical.linear(row0[3],row1[3],t)
    hs=[g,a,(a+b)/2,b,arc.gEnd+arc.bw/(2*arc.S)]
    rays=[(Q(F(i,l)),Q(F(j,l))) for i,j,l in RAYS]
    coeff=[[u*h.cos()+v*h.sin() for h in hs] for u,v in rays]
    px=x0;py=y0;small=Q(10);count=0
    def check_piece(i,x,y,theta,straight,frac):
        nonlocal small,count
        good=[None,None,None]
        for j,(u,v) in enumerate(rays):
            hh=coeff[j];co=[hh[m] if m<i or (m==i and not straight) else hh[m]*frac if m==i else Q(0) for m in range(5)]
            # Here x,y contain all previous turns and the current partial turn only;
            # the exact dwell prefixes are restored by the three linear endpoint constraints.
            support=u*(x-xmax)+v*(y-1)+certified_support(A,B,duals,co)
            dirnormal=v*theta.cos()-u*theta.sin()
            rows=[support-r*(u*nx+v*ny)-r,support+r*dirnormal-r,support-r*dirnormal-r]
            for m,z in enumerate(rows):
                good[m]=z.lower() if good[m] is None else max(z.lower(),good[m])
            if all(z>0 for z in good):break
        count+=1
        if not all(z>0 for z in good):raise ArithmeticError(('signed disks',i,straight,str(frac),list(map(str,good))))
        small=min(small,min(good))
    for i,h in enumerate(hs):
        for j in range(refine):
            frac=band.interval(F(j,refine),F(j+1,refine))
            check_piece(i,px,py,h,True,frac)
        if i<4:stages=physical.pieces(h,hs[i+1])
        else:stages=[(arc.bw,lambda t:h-arc.bw/arc.S*arc.quart(t),'ramp')]
        for duration,head,kind in stages:
            if duration==0:continue
            n=max(1,math.ceil(float(duration.upper())*refine))
            for j in range(n):
                m=Q(F(2*j+1,2*n));dx,dy=physical.point(duration,head,kind,m)
                f=band.interval(F(j,n),F(j+1,n));hset=head(f)
                pad=duration.upper()/(2*n)
                dx+=band.box(-pad*abs(hset.cos()).upper(),pad*abs(hset.cos()).upper())
                dy+=band.box(-pad*abs(hset.sin()).upper(),pad*abs(hset.sin()).upper())
                check_piece(i,px+dx,py+dy,hset,False,Q(1))
            dx,dy=physical.point(duration,head,kind,Q(1));px+=dx;py+=dy
    return str(small),count


def front_hardware(lo,hi):
    d=band.data(lo,hi)
    reach=Q(F(4578,1000))+(2-Q(F(15,10000)))*Q(.26).cos()-2*r
    small=reach-(d['ax']+Q(.03)*d['co']+Q(.15))
    for kind in (0,1,2):
        for j in range(8):
            for i in range(2):
                X,_,_=band.state(d,kind,band.interval(F(j,8),F(j+1,8)),band.interval(F(3*i,40),F(3*(i+1),40)),8)
                small=min(small,reach-X[0])
    if not small>0:raise ArithmeticError(('front_x',str(small)))
    return str(small.lower())


def main(cfg,out):
    ctx.prec=128;out.mkdir(exist_ok=True);start=time.perf_counter()
    assert min(row[1] for row in cfg['paths'][1])>=4.578
    work=[(F(1,50),F(1),0)];front=[];unfront=[]
    while work:
        a,b,depth=work.pop()
        try:front.append([str(a),str(b),front_hardware(a,b)]);continue
        except (ArithmeticError,ValueError,ZeroDivisionError) as error:why=str(error)
        if depth>=13:unfront.append([str(a),str(b),why]);continue
        m=(a+b)/2;work.extend(((a,m,depth+1),(m,b,depth+1)))
    done=[];unproved=[];calls=0
    for k in range(98):
        a,b=F(99-k,100),F(100-k,100);jobs=[(a,b,0)]
        while jobs:
            lo,hi,dep=jobs.pop();calls+=1
            try:
                gap,boxes=side_supports(k,lo,hi,cfg,4 if dep<3 else 8)
                done.append([str(lo),str(hi),k,gap,boxes]);continue
            except (ArithmeticError,ValueError,ZeroDivisionError) as error:why=str(error)
            if dep>=5:unproved.append([str(lo),str(hi),k,why]);continue
            m=(lo+hi)/2;jobs.extend(((lo,m,dep+1),(m,hi,dep+1)))
        if k%10==0:print('TRUE_SIDE_NATIVE_SUPPORTS',k,len(done),len(unproved),flush=True)
    def total(rows):return sum((F(b)-F(a) for a,b,*_ in rows),F(0))
    assert total(done)+total(unproved)==F(49,50) and total(front)+total(unfront)==F(49,50)
    (out/'directed-native-support-and-full-front.json').write_text(json.dumps(dict(side=done,remaining=unproved,front=front,front_remaining=unfront))+'\n')
    row=dict(side_phase=str(total(done)),side_remaining=str(total(unproved)),side_cells=len(done),remaining_cells=len(unproved),
             front_phase=str(total(front)),front_remaining=str(total(unfront)),front_cells=len(front),finest_relative_depth=5,
             scientific_seconds=time.perf_counter()-start,duration_fibers_evaluated=calls)
    (out/'summary.json').write_text(json.dumps(row)+'\n');print('ENTIRE_NATIVE_AND_PRODUCT_SIDES',json.dumps(row),flush=True)


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
