"""Advance only the still-possible exterior 4D locations using the true material length and source-side balls."""
import argparse
from collections import Counter,deque
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import time
from r938_four_dimensional_hard_piece_empty_ball_locations import (
 S,iv,ad,sub,absiv,mul,neg,scale,sq,sqrtv,d2,d3,mid,targets,test,RI,RB,ZT,HEIGHT)

def root():
    a=Q(1,2);b=Q(505,1000);target=Q(1,2)+Q(1,24)+Q(1,200)
    for _ in range(70):
        m=(a+b)/2
        if m+m**3/3<target:a=m
        else:b=m
    return iv(a)[0],iv(b)[1]
R=root();R2=sq(R);R3=scale(mul(R,R2),1,3);B0=iv(RB-Q(1,32));Z=iv(ZT)
RING_L=iv(Q(15,4));LHI=iv(Q(3750004,1000000))
def circle(a,b):
    # rational angle 2 atan(a/b) on a semicircle, evaluated monotonically by components below
    return Q(b*b-a*a,b*b+a*a),Q(2*a*b,b*b+a*a)
def hull(a,b):return min(a[0],b[0]),max(a[1],b[1])
def angle_range(a,b):
    c0,s0=a;c1,s1=b
    sn=hull(iv(s0),iv(s1));co=hull(iv(c0),iv(c1))
    if c0>=0>=c1:sn=sn[0],S
    return co,sn
def transforms(c,s):
    c2=sub(scale(sq(c),2),iv(1));s2=scale(mul(c,s),2)
    return sub(R,mul(R3,sub(scale(sq(c2),2),iv(1)))),mul(R3,scale(mul(c2,s2),2)),mul(R2,c2)
angles=[circle(i,12) for i in range(13)]
Apts=[transforms(iv(c),iv(s)) for c,s in angles]
Aspan=[transforms(*angle_range(a,b)) for a,b in zip(angles,angles[1:])]
def yaw_samples():
    # Only the arc from angle zero to the horizontal angle of A can minimize the two-chord sum.
    # |A_y/A_x|<.044/.45<.10, so tan(chi/2) belongs to (-1/16,1/16).
    seq=[]
    for j in range(-4,5):
        c,s=circle(j,64);seq.append((iv(c),iv(s)))
    pieces=[]
    for o,v in zip(seq,seq[1:]):
        c=hull(o[0],v[0])
        if o[1][0]<=0<=v[1][1]:c=c[0],S
        pieces.append((c,hull(o[1],v[1])))
    return seq,pieces
Y,Yboxes=yaw_samples()
normal_knots=[circle(i,24-i) for i in range(25)]
UR=[(iv(s),iv(c)) for c,s in normal_knots]
Uboxes=[tuple(reversed(angle_range(a,b))) for a,b in zip(normal_knots,normal_knots[1:])]
def chords(Rw,z):
    def value(cs,a):
        cc,ss=cs;wx=mul(Rw,cc);wy=mul(Rw,ss)
        return ad(sqrtv(d3(sub(wx,a[0]),sub(wy,a[1]),sub(z,a[2]))),
                  sqrtv(d3(sub(wx,B0),wy,sub(z,Z))))
    # A true common angle/azimuth choice suffices for the appropriate existential upper test.
    for j in (0,12,6,3,9):
        for k in (4,2,6):
            v=value(Y[k],Apts[j])
            if v[1]<RING_L[0]:return -1,(j,k),RING_L[0]-v[1]
    for a in Aspan:
        for cs in Yboxes:
            if value(cs,a)[0]<=LHI[1]:return 0,None,0
    return 1,None,1
@lru_cache(maxsize=256)
def center_inputs(D):
    entries=targets(D)[0];tau=scale(D,1,10);dplus=ad(D,iv(2*HEIGHT))
    rad=sq(sub(dplus,scale(tau,2)))
    order=sorted(entries,key=lambda x:0 if x[0] in ('16','0','8','12','4','bottom 5/4') else 1)
    C=[(x[0],x[2]) for x in order]
    # Same body contains both true opposite high-axis hard-disk inward balls. Average their squares
    # to eliminate their unknown azimuth. This stays valid for all relative source angles.
    # The exact radius r=1/2 suffices for these two actual disk points (not the open collar radius).
    rh=ad(iv(Q(11,24)),scale(tau,4,5))
    zh=sub(iv(Q(1,4)),scale(tau,3,5))
    return tau,rad,C,rh,zh
def normal_ok(Rw,z,D):
    tau,rad,C,rh,zh=center_inputs(D)
    def evaluate(choice):
        nr,nz=choice;ri=absiv(sub(Rw,mul(tau,nr)));zz=sub(z,mul(tau,nz))
        v=sub(ad(d2(ri,sub(zz,zh)),sq(rh)),rad);high=v[1]
        if v[0]>0:return 1,'opposite high disk',v[0]
        for tag,(r0,z0) in C:
            v=sub(d2(ad(ri,r0),sub(zz,z0)),rad);high=max(high,v[1])
            if v[0]>0:return 1,tag,v[0]
        return -1 if high<0 else 0,'',-high
    for j in (8,6,4,10,12,2,14,16,18,20,22,0,24):
        sign,_,v=evaluate(UR[j])
        if sign<0:return -1,j,v
    failed=[]
    for i,u in enumerate(Uboxes):
        sign,k,v=evaluate(u)
        if sign<=0:return 0,None,0
        failed.append((i,k,v))
    return 1,failed,1

def newer(box):
    x,y,z,D=box;t=scale(D,1,10);rw=sqrtv(d2(x,y))
    top=ad(scale(sub(iv(Q(3750004,1000000)+Q(256,1000)-Q(12999,10000)),scale(t,174,100)),1,2),iv(Q(2,1000)))
    low=neg(ad(scale(sub(iv(Q(3750004,1000000)+Q(256,1000)+Q(13001,10000)),scale(t,174,100)),1,2),iv(Q(2,1000))))
    if z[0]>top[1]:return 'excluded','actual upper support',z[0]-top[1]
    if z[1]<low[0]:return 'excluded','actual lower support',low[0]-z[1]
    # Cheap radial relaxation, prior to the joint two-angle test.
    ar=(sub(R,R3)[0],ad(R,R3)[1]);az=(-R2[1],R2[1])
    length=ad(sqrtv(d2(sub(rw,ar),sub(z,az))),sqrtv(d2(sub(rw,B0),sub(z,Z))))
    if length[0]>LHI[1]:return 'excluded','two-end chord relaxation',length[0]-LHI[1]
    nos,kn,nv=normal_ok(rw,z,D)
    if nos>0:return 'excluded','no common source inward normal',kn
    ch,kc,cv=chords(rw,z)
    if ch>0:return 'excluded','no common pair of endpoint angles',1
    strict=(z[1]<top[0] and z[0]>low[1] and nos<0 and ch<0)
    return ('strict' if strict else 'open'),[kc,kn],min(nv,cv,z[0]-low[1],top[0]-z[1])
def run(cfg,parent,root,out):
    leaves=(root/'disjoint-branch-leaves.jsonl').read_bytes()
    if hashlib.sha256(leaves).hexdigest()!=cfg['parent_leaves_sha256'] or cfg['parent_leaves_sha256']!=parent['leaves_sha256']:
        raise ValueError('different charged outside tree')
    old=parent['branches'][1]
    if not parent['branches'][0]['entire_branch_excluded'] or old['branch']!='outside':raise ValueError('different prior split')
    todo=deque();read=Counter()
    for l in leaves.splitlines():
        branch,kind,box,tag,val=json.loads(l)
        if branch:continue
        read[kind]+=1
        if kind in ('strict for selected hard inequalities','pending','undecided'):
            todo.append((tuple(map(tuple,box)),kind.startswith('strict'),0))
    if len(todo)!=old['fully_strict_for_sampled_hard_conditions']+old['frontier']+old['undecided']:
        raise ValueError('outstanding source boxes do not reconcile')
    cost=0;excluded=passed=unresolved=visited=0;reasons=Counter();points={};maxlevel=0
    def calc(fn,*args):
        nonlocal cost
        stamp=time.perf_counter_ns()
        try:return fn(*args)
        finally:cost+=time.perf_counter_ns()-stamp
    with (out/'outside-refined-leaves.jsonl').open('w') as stream:
        def emit(kind,box,oldpassed,reason,v):stream.write(json.dumps([kind,box,oldpassed,reason,v],separators=(',',':'))+'\n')
        while todo and visited<cfg['maximum_new_nodes']:
            box,oldpassed,lev=todo.popleft();visited+=1;maxlevel=max(maxlevel,lev)
            kind,arg,val=calc(newer,box)
            if kind=='excluded':
                excluded+=1;rs=arg;reasons[rs]+=1;emit(kind,box,oldpassed,rs,val);continue
            if not oldpassed:
                failed,oldpassed,tag,value=calc(test,box,False)
                if failed:
                    excluded+=1;rs='previous hard inequalities on a new cell / '+failed[0];reasons[rs]+=1
                    emit('excluded',box,False,rs,failed[1]);continue
            if oldpassed and kind=='strict':
                passed+=1;emit('strict selected geometry and material',box,True,arg,val)
                pt=tuple(map(mid,box));rk,choice,margin=calc(newer,pt);_,checked,tag,hm=calc(test,pt,False)
                if rk!='strict' or not checked:raise ValueError('directed center inconsistent with its full box')
                rr=isqrt(pt[0][0]**2+pt[1][0]**2)
                key=(rr//(S//8),pt[2][0]//(S//8),pt[3][0]//(S//8))
                sc=min(margin,-hm)
                if key not in points or points[key][0]<sc:points[key]=(sc,pt,choice,tag)
                continue
            if lev>=cfg['maximum_additional_depth']:
                unresolved+=1;emit('undecided',box,oldpassed,arg,0);continue
            width=(1,1,1,2);i=max(range(4),key=lambda k:width[k]*(box[k][1]-box[k][0]))
            a,b=box[i];m=(a+b)//2
            for sides in ((a,m),(m,b)):todo.append((box[:i]+(sides,)+box[i+1:],oldpassed,lev+1))
        for b,flag,lev in todo:emit('pending',b,flag,'budget',lev)
    ranked=sorted(points.values(),reverse=True)
    # Preserve varied radii/heights within the few candidates used to build actual spatial sectors.
    chosen=[]
    for rec in ranked:
        if all(sum((a[0]-b[0])**2 for a,b in zip(rec[1][:3],v[1][:3]))>(S//8)**2 for v in chosen):
            chosen.append(rec)
            if len(chosen)>=100:break
    return dict(branch='outside',previous_counts=dict(read),previous_inside_exclusion_retained=True,
         nodes_charged=visited,excluded=excluded,fully_strict_for_sampled_hard_conditions=passed,
         undecided=unresolved,frontier=len(todo),max_additional_level=maxlevel,exclusive_interval_kernel_ns=cost,
         entire_branch_excluded=not (todo or passed or unresolved),exclusion_counts=dict(reasons),
         examples_satisfying_selected_inequalities=[[sc,pt,tag] for sc,pt,choice,tag in chosen],
         actual_source_normal_and_two_angle_choices=[choice for sc,pt,choice,tag in chosen])
def main():
    ap=argparse.ArgumentParser()
    for arg in ('request','parent','out'):ap.add_argument(arg,type=Path)
    q=ap.parse_args();cfg=json.loads(q.request.read_bytes());root=q.parent;out=q.out;out.mkdir(parents=True,exist_ok=True)
    original=json.loads((root/'result.json').read_bytes())
    br=run(cfg,original,root,out)
    outsha=hashlib.sha256((out/'outside-refined-leaves.jsonl').read_bytes()).hexdigest()
    res=dict(identity=cfg['identity'],scale=S,branches=[original['branches'][0],br],leaves_sha256=outsha,
           parent_leaves_sha256=original['leaves_sha256'],whole_layout_excluded=br['entire_branch_excluded'],
           positive_completed_shell=False,all_phase_differences=True)
    (out/'result.json').write_text(json.dumps(res,sort_keys=True)+'\n')
    print('R938_MACRO_OUTSIDE_REFINED',json.dumps(res,sort_keys=True))
if __name__=='__main__':
    from math import isqrt
    main()
