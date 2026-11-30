"""Outward dyadic box tests for an empty macroscopic ball against the two true hard pieces."""
import argparse
from collections import Counter,deque
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
import json
from math import isqrt
from pathlib import Path
import time

S=2**36
def up(a,b):return -((-a)//b)
def iv(x):
    x=Q(x);return x.numerator*S//x.denominator,up(x.numerator*S,x.denominator)
def ad(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def sub(a,b):return ad(a,neg(b))
def absiv(a):return ((0 if a[0]<=0<=a[1] else min(abs(a[0]),abs(a[1]))),max(abs(a[0]),abs(a[1])))
def mul(a,b):
    p=(a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1])
    return min(p)//S,up(max(p),S)
def scale(a,n,d=1):
    if n<0:return neg(scale(a,-n,d))
    return n*a[0]//d,up(n*a[1],d)
def sq(a):
    b=absiv(a);return b[0]**2//S,up(b[1]**2,S)
def sqrtv(a):
    return isqrt(max(0,a[0])*S),isqrt(max(0,a[1])*S)+1
def d2(a,b):return ad(sq(a),sq(b))
def d3(a,b,c):return ad(d2(a,b),sq(c))
def mid(x):
    p=(x[0]+x[1])//2;return p,p
def actual(x):return Q.from_float(x)
RI=actual(1.371);RB=actual(1.37);ROUND=actual(.003);BASE=actual(.4);ZT=actual(-1.30)
DROP=Q(1,32);HEIGHT=actual(.000025)
def hard():
    points=[]
    for r in (Q(0),Q(1,6),Q(1,3),Q(1,2),Q(503,1000)):
        if r>Q(1,2) and r+r**3/3>Q(1,2)+Q(1,24)+Q(1,200):raise ValueError('left the true held open collar')
        for j in range(13 if r else 1):
            t=Q(j,12);c=(1-t*t)/(1+t*t);s=2*t/(1+t*t);g=1+r*r
            P=(r*c-r**3*(4*c**3-3*c)/3,r*s+r**3*(3*s-4*s**3)/3,r*r*(2*c*c-1))
            n=(-2*r*c/g,2*r*s/g,(1-r*r)/g)
            points.append((str(r)+'/'+str(t),tuple(map(iv,P)),tuple(map(iv,n))))
    return points
HARD=hard()
def wall():
    v=[]
    for j in range(17):
        # theta=2 atan(j/(16-j)), including both poles.
        a=16-j;b=j;c=Q(a*a-b*b,a*a+b*b);s=Q(2*a*b,a*a+b*b)
        r=ad(iv(RI+BASE*s),mul(iv(2*ROUND),sqrtv(iv(s))))
        # The equatorial positive radial increment is bounded by 1/1000, and vanishes outside the belt.
        r=ad(r,(0,iv(Q(1,1000))[1])) if abs(c)<Q(1,16) else r
        drop=(iv(DROP) if c<=-Q(1,16) else iv(0) if c>=Q(1,16)
              else iv(DROP/2) if c==0 else (0,iv(DROP)[1]))
        integ=iv(0) if j==0 else (iv(2)[0],iv(Q(22,7))[1]) if j==16 else (0,iv(Q(22,7))[1])
        z=sub(sub(iv(ZT-BASE*(1-c)),drop),mul(iv(ROUND),integ))
        v.append((str(j),r,z,iv(s),iv(c)))
    # Every one of these entire bottom circles is outside the three marks. 
    bottom=v[-1][2]
    for radius in (Q(1,4),Q(1,2),Q(3,4),Q(1),Q(5,4)):
        v.append(('bottom '+str(radius),iv(radius),bottom,iv(0),iv(-1)))
    return v
WALL=wall()
@lru_cache(maxsize=128)
def targets(D):
    tau=scale(D,1,10);rho=scale(D,3,10);Dplus=ad(D,iv(2*HEIGHT))
    parts=[]
    for tag,r,z,nr,nz in WALL:
        ci=(sub(r,mul(tau,nr)),sub(z,mul(tau,nz)));ce=(ad(r,mul(tau,nr)),ad(z,mul(tau,nz)))
        parts.append((tag,(r,z),ci,ce))
    hard=[]
    for tag,p,n in HARD:
        ci=[sub(o,mul(tau,v)) for o,v in zip(p,n)];ce=[ad(o,mul(tau,v)) for o,v in zip(p,n)]
        def reflect(x):return absiv(x[0]),absiv(x[1]),x[2]
        hard.append((tag,reflect(p),reflect(ci),reflect(ce)))
    return parts,hard,sq(sub(Dplus,tau)),sq(ad(tau,rho)),sq(sub(Dplus,rho))
def test(box,inside):
    x,y,z,D=box;wr=sqrtv(d2(x,y))
    wall,hard,sourcecap,minimum,insidecap=targets(D);worst=-10**20;peak=''
    def row(tag,v):
        nonlocal worst,peak
        if v[1]>worst:worst=v[1];peak=tag
        return (tag,v[0]) if v[0]>0 else None
    # Every moving W has its same rotating source point on the target at horizontal chord <=2r.
    # Static W itself is in the target and cannot have positive target distance.
    w=row('orbit of the same physical point',sub(sq(scale(D,3,10)),scale(d2(x,y),4)))
    if w:return w,False,peak,worst
    for tag,(pr,pz),(ir,iz),(er,ez) in wall:
        # RI-tau stays positive on the whole input domain.
        w=row('source inside ball / '+tag,sub(d2(ad(wr,ir),sub(z,iz)),sourcecap))
        if w:return w,False,peak,worst
        rr,zz=(er,ez) if inside else (ir,iz)
        w=row('target '+('exterior' if inside else 'interior')+' balls / '+tag,
              sub(minimum,d2(sub(wr,rr),sub(z,zz))))
        if w:return w,False,peak,worst
        if inside:
            w=row('target far static / '+tag,sub(d2(ad(wr,pr),sub(z,pz)),insidecap))
            if w:return w,False,peak,worst
    for tag,p,ci,ce in hard:
        cc=ce if inside else ci
        w=row('target hard offset / '+tag,sub(minimum,d3(sub(x,cc[0]),sub(y,cc[1]),sub(z,cc[2]))))
        if w:return w,False,peak,worst
        if inside:
            w=row('target far hard / '+tag,sub(d3(ad(x,p[0]),ad(y,p[1]),sub(z,p[2])),insidecap))
            if w:return w,False,peak,worst
    return None,worst<0,peak,worst
def solve(inside,budget,depth,stream):
    initial=(iv(5),iv(5),iv(5),iv(Q(81,20)))
    box=((0,initial[0][1]),(0,initial[1][1]),(iv(-7)[0],initial[2][1]),(iv(Q(177,50))[0],initial[3][1]))
    todo=deque([(0,box)]);seen=unresolved=passing=cut=0;maxlevel=0;evidence=[];fine=[];reasons=Counter();kernel_ns=0
    def record(kind,node,tag,margin):
        stream.write(json.dumps([int(inside),kind,node,tag,margin],separators=(',',':'))+'\n')
    def measured(box):
        nonlocal kernel_ns
        t=time.perf_counter_ns()
        try:return test(box,inside)
        finally:kernel_ns+=time.perf_counter_ns()-t
    while todo and seen<budget:
        level,box=todo.popleft();seen+=1;maxlevel=max(level,maxlevel)
        failed,passed,tag,v=measured(box)
        if failed:
            cut+=1;reasons[failed[0]]+=1;record('excluded',box,*failed);continue
        if passed:
            passing+=1;record('strict for selected hard inequalities',box,tag,-v)
            middle=tuple(map(mid,box));_,ok,which,mv=measured(middle)
            if ok:
                evidence.append([-mv,middle,which]);evidence.sort(reverse=True);del evidence[24:]
            continue
        if level>=depth:
            unresolved+=1;record('undecided',box,tag,v)
            if len(fine)<12:fine.append(box)
            continue
        weights=(1,1,1,2)
        i=max(range(4),key=lambda k:weights[k]*(box[k][1]-box[k][0]));a,b=box[i];m=(a+b)//2
        for ab in ((a,m),(m,b)):todo.append((level+1,box[:i]+(ab,)+box[i+1:]))
    for level,b in todo:record('pending',b,'budget',0)
    return dict(branch='inside' if inside else 'outside',nodes_charged=seen,excluded=cut,
         fully_strict_for_sampled_hard_conditions=passing,undecided=unresolved,
         exclusive_interval_kernel_ns=kernel_ns,frontier=len(todo),maxlevel=maxlevel,entire_branch_excluded=not (todo or passing or unresolved),
         examples_satisfying_selected_inequalities=evidence,examples_undecided=fine,exclusion_counts=dict(reasons))
def main():
    p=argparse.ArgumentParser();p.add_argument('parameters',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();cfg=json.loads(a.parameters.read_bytes());out=a.out;out.mkdir(exist_ok=True,parents=True)
    # Only algebra on the exact binary input. The curvature bound uses sqrt(2)<3/2.
    assert 10*(BASE+ROUND*Q(3,2))<Q(81,20) and 2*(RI+BASE+2*ROUND)>Q(177,50)
    assert Q(3,5)*Q(81,20)<2*(RI+BASE+2*ROUND)
    hh=Q(1,16);b=35*DROP/(32*hh)
    assert b*hh**2*(Q(201,100))/(Q(19,10)**4)<Q(1,1000)
    begin=time.perf_counter_ns()
    with (out/'disjoint-branch-leaves.jsonl').open('w') as f:
        data=[solve(k,cfg['nodes_per_branch'],cfg['maximum_depth'],f) for k in (True,False)]
    elapsed=time.perf_counter_ns()-begin
    result=dict(identity=cfg['identity'],scale=S,branches=data,wall_circles=len(WALL),disk_nodes=len(HARD),
          elapsed_with_leaf_logging_ns=elapsed,exclusive_interval_kernel_ns=sum(v['exclusive_interval_kernel_ns'] for v in data),all_directions_and_phases=True,
          whole_layout_excluded=all(v['entire_branch_excluded'] for v in data),
          positive_completed_shell=False,leaves_sha256=hashlib.sha256((out/'disjoint-branch-leaves.jsonl').read_bytes()).hexdigest())
    (out/'result.json').write_text(json.dumps(result,sort_keys=True)+'\n')
    print('R938_HARD_MACRO_REGION',json.dumps(result,sort_keys=True))
if __name__=='__main__':main()
