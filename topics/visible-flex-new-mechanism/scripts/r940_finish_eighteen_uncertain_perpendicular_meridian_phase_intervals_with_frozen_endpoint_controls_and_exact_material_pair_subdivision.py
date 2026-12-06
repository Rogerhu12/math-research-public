"""Verify only the unresolved eighteen cells, preserving all earlier canonical interpolation nodes."""
import json
import math
import os
import sys
import time
from fractions import Fraction as F
from pathlib import Path

from flint import arb_mat, ctx
import r940_resolve_only_the_850_remaining_meridian_phase_cells_by_cancellation_free_arc_chords_and_pairwise_material_subdivision as parent

probe=parent.probe;arc=parent.arc;Q=parent.Q;band=parent.band;r=parent.r


def turn(a,b):
    old=legacy_turn(a,b)
    stages=parent.pieces(a,b)
    points=[parent.point(D,h,kind,Q(1)) for D,h,kind in stages]
    return old[0],sum(z[0] for z in points),sum(z[1] for z in points),old[3]


legacy_turn=probe.positive_turn


def body(k,p,lo,hi,origin,cfg,cache):
    origin_lo,origin_hi=origin
    v=band.interval((lo-origin_lo)/(origin_hi-origin_lo),(hi-origin_lo)/(origin_hi-origin_lo))
    A,B,H,C=probe.constants(lo,hi,k,p,cfg)
    za,La=cache[p,origin_lo];zb,Lb=cache[p,origin_hi]
    Z=arb_mat([[parent.linear(i,j,v)] for i,j in zip(za,zb)])
    right=arb_mat([[parent.linear(i,j,v) for i,j in zip(a,b)] for a,b in zip(La,Lb)])
    mat=arb_mat(A)
    corrected=Z+right*(mat*right).solve(arb_mat([[x] for x in B])-mat*Z)
    D=[corrected[j,0] for j in range(5)]
    margin=min(z.lower() for z in D)
    margin=min(margin,min((c+sum(h*d for h,d in zip(row,D))).lower() for c,row in zip(C,H)))
    if not margin>0:raise ArithmeticError(('fiber',str(margin),[str(x) for x in D]))
    row0,row1=cfg['paths'][p][k:k+2]
    t=(Q(row0[0])-band.interval(lo,hi))/(Q(row0[0])-Q(row1[0]))
    x,y,g=probe.heading_frame(lo,hi,p)
    a=parent.linear(row0[2],row1[2],t);b=parent.linear(row0[3],row1[3],t)
    hs=[g,a,(a+b)/2,b,arc.gEnd+arc.bw/(2*arc.S)]
    pieces=[]
    for i,z in enumerate(hs):
        stages=[(D[i],lambda t,z=z:z,'straight',Q(0))]
        if i<4:
            kt=arc.clipped((hs[i+1]-z)/arc.bw,-arc.K,arc.K)
            for duration,head,kind in parent.pieces(z,hs[i+1]):
                curve=kt if kind=='mid' else band.box(min(Q(0),kt.lower()),max(Q(0),kt.upper()))
                stages.append((duration,head,kind,curve))
        else:
            stages.append((arc.bw,lambda t,z=z:z-arc.bw/arc.S*arc.quart(t),'ramp',band.box(-1/arc.S,Q(0))))
        for duration,head,kind,curvature in stages:
            if duration==0:continue
            pieces.append((x,y,duration,head,kind,curvature))
            dx,dy=parent.point(duration,head,kind,Q(1));x+=dx;y+=dy
    return pieces,str(margin)


def material_box(piece,lo,hi,sign):
    x,y,D,h,kind,k=piece
    t=(lo+hi)/2;dx,dy=parent.point(D,h,kind,Q(t));m=h(Q(t))
    hset=h(band.interval(lo,hi));pad=abs(D*(1-sign*r*k)).upper()*Q((hi-lo)/2)
    ax=pad*abs(hset.cos()).upper();ay=pad*abs(hset.sin()).upper()
    return x+dx-sign*r*m.sin()+band.box(-ax,ax), y+dy+sign*r*m.cos()+band.box(-ay,ay)


def minmag(z):
    a=max(Q(0),abs(z).lower());return a*a


def pair_test(A,B,maxdepth=31):
    checks=0;minimum=None;worst=None;cache={}
    def coord(n,i,s,c,d):
        key=n,i,s,c,d
        if key not in cache:cache[key]=material_box((A if n==0 else B)[i],c,d,s)
        return cache[key]
    for n,(src,tar) in enumerate([(A,B),(B,A)]):
        for i,ps in enumerate(src):
            for j,pt in enumerate(tar):
                for sign in (-1,1):
                    queue=[(F(0),F(1),F(0),F(1),0)]
                    while queue:
                        a,b,c,d,dep=queue.pop();checks+=1
                        cx,cy=coord(n,i,sign,a,b);xx,yy=coord(1-n,j,0,c,d)
                        residual=minmag(cx-xx)+minmag(cy)+minmag(yy)-r*r
                        if residual>0:
                            minimum=residual.lower() if minimum is None else min(minimum,residual.lower())
                            continue
                        upper=(abs(cx-xx).upper()**2+abs(cy).upper()**2+abs(yy).upper()**2-r*r).upper()
                        if upper<0 or dep==maxdepth:
                            worst=[n,i,j,sign,str(a),str(b),str(c),str(d),str(residual.lower()),str(upper)]
                            return False,checks,worst
                        if float(ps[2].upper())*float(b-a)>=float(pt[2].upper())*float(d-c):
                            m=(a+b)/2;queue.extend(((a,m,c,d,dep+1),(m,b,c,d,dep+1)))
                        else:
                            m=(c+d)/2;queue.extend(((a,b,c,m,dep+1),(a,b,m,d,dep+1)))
    return True,checks,str(minimum)


def main(cfg,out):
    ctx.prec=144;probe.positive_turn=turn;out.mkdir(exist_ok=True)
    old=json.loads((Path(os.environ['RUNNER_TEMP'])/'registered'/'checked-duration-cells.json').read_text())
    rows=old['left'];assert len(rows)==18 and not old['pending']
    previous=F(400983,409600)+sum((F(b)-F(a) for a,b,*_ in old['done']),F(0))
    assert previous==F(25690103,26214400)
    cache={(p,F(t)):(z,L) for p,t,z,L in old['nodes']}
    done=[];residual=[];checks=0;start=time.perf_counter()
    for a,b,k,d,*why in rows:
        origin=(F(a),F(b));stack=[(*origin,0)]
        while stack:
            lo,hi,level=stack.pop();address=None;count=0
            try:
                (A,ga),(B,gb)=[body(k,p,lo,hi,origin,cfg,cache) for p in (0,1)]
                ok,count,address=pair_test(A,B)
            except (ValueError,ArithmeticError,ZeroDivisionError) as er:
                ok=False;address=str(er)
            checks+=count
            if ok:done.append([str(lo),str(hi),k,a,b,level,ga,gb,count,address])
            elif level<7 and not (isinstance(address,list) and float(address[-1].split()[0].lstrip('['))<0):
                mid=(lo+hi)/2;stack.extend(((lo,mid,level+1),(mid,hi,level+1)))
            else:residual.append([str(lo),str(hi),k,a,b,level,why,address])
        print('ORIGINAL_FROZEN_CELL',a,b,len(done),len(residual),checks,flush=True)
    total=previous+sum((F(b)-F(a) for a,b,*_ in done),F(0))
    missing=sum((F(b)-F(a) for a,b,*_ in residual),F(0))
    assert total+missing==F(49,50)
    result=dict(original_18=len(rows),previous=str(previous),combined=str(total),unresolved=str(missing),remaining_cells=len(residual),new_leaves=len(done),true_material_pair_boxes=checks,seconds=time.perf_counter()-start)
    (out/'final-retained-fiber-and-material-cells.json').write_text(json.dumps(dict(done=done,residual=residual,original=rows,nodes=old['nodes']))+'\n')
    (out/'summary.json').write_text(json.dumps(result)+'\n');print('COMPLETE_FIXED_FIBER_FOOT_CERTIFICATE',json.dumps(result),flush=True)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
