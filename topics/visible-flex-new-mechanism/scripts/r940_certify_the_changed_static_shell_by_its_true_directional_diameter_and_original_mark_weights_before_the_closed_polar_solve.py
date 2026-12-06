"""Outward re-evaluation of a saved physical sphere and finitely supported rigid-motion witness."""
import importlib
import json
import math
import sys
from pathlib import Path

import numpy as np
from flint import arb,ctx
import closed
import inclined
import marks

old=importlib.import_module('r940_enclose_the_entire_initial_diameter_and_the_true_marked_and_unmarked_motion_of_a_long_handle_with_a_fixed_eccentric_base_plate')
a0=old.base
rat=a0.binary


def tail_fraction():
    gamma=arb(1)/8;total=arb(0);one=arb(1)
    def smooth(s):
        return s**3*(10-15*s+6*s*s)
    for j in range(11):
        ell=one/(8*2**j);low=ell**2/128
        for typ,start,width in [(0,0,3),(1,3,1),(2,4,3),(3,7,1)]:
            def Q(v):
                if typ==0:return one
                if typ==2:return low
                high=arb(1 if typ==1 else 4);w=smooth(1-v if typ==1 else v)
                d=(2*w-1)*(high-low);return (d+(d*d+4*high*low).sqrt())/2
            n=256 if typ in (0,2) else 1024
            last=Q(arb(0))
            for i in range(n):
                u=arb(i+1)/n;running=Q(u)
                v=(arb(start)+width*arb(i).union(arb(i+1))/n)/8
                total+=gamma*ell**3*(-ell*(1+v)).exp()*last.union(running)*width/(8*n)
                last=running
    # The omitted lower dyadic levels have Q<=4 and exp(-sigma)<=1.
    ell=one/(8*2**10)
    return total+arb(0).union(4*gamma*ell**3/7)


def samples(cfg):
    n=cfg['stations'];p=arb.pi();quad=cfg['quadrature'];q=arb(1)/128
    if n%52:raise ValueError('stored hard radial stations must belong to directed grid')
    A,B,G,L=a0.turn(p/2,n,quad);U,V,_,Lo=a0.turn(p,n,quad)
    x,y,_,fl=a0.turn(p/2-q.atan(),n,quad)
    c=(1+q*q).sqrt();fa=[(W-q*Z)/c for W,Z in zip(x,y)]
    fb=[(q*W+Z)/c for W,Z in zip(x,y)]
    return dict(n=n,A=A,B=B,G=G,L=L,U=U,V=V,Lo=Lo,fa=fa,fb=fb,fl=fl,q=q,
                tail=tail_fraction(),directions=old.directions(cfg['directions']))


def evaluate(row,model,cfg,v):
    inp=cfg['shape'];b,s=map(rat,[row['b'],row['offset']]);L0,lh=map(rat,[row['length'],row['horizontal']])
    R,Rf,rn,ro=map(rat,[inp['bend'],inp['flare'],inp['nose'],inp['outer_roll']])
    A,B,G=v['A'],v['B'],v['G'];U,V=v['U'],v['V'];fa,fb=v['fa'],v['fb'];q=v['q'];n=v['n']
    a=rn*B[-1];xe=R*B[-1];r1=a+Rf*fa[-1];r0=r1*(arb(1)/4).exp()
    ht=r0*v['tail'];zf=ht+Rf*fb[-1];ze=zf+L0;H=ze+xe
    p=row['proposed_pose'];yaw=rat(p['yaw']);phase=rat(p['phase']);dz=rat(p['dz'])
    z=arb(0);ring=old.ring
    rr=[ring(s,-ro*vv,b+ro*uu,z,b+ro*uu) for uu,vv in zip(U,V)]
    rr.extend(ring(z,sup,r0,z,r0) for sup in [z,ht])
    rr.extend(ring(z,ht+Rf*yy,r1-Rf*xx,z,r1-Rf*xx) for xx,yy in zip(fa,fb))
    rr.extend(ring(z,zz,a,z,a) for zz in [zf,ze])
    rr.extend(ring(R*yy,ze+R*xx,a*g.cos(),-a*g.sin(),a) for xx,yy,g in zip(A,B,G))
    rr.append(ring(xe,H,z,-a,a))
    rr.extend(ring(xe+lh+rn*xx,H,z,-a+rn*yy,a-rn*yy) for xx,yy in zip(A,B))
    st=np.array([[a0.approx(x) for x in row] for row in rr],dtype=np.int64)
    if np.max(abs(st))>=8*a0.S:raise ValueError('integer support scale')
    ds=max(old.high(lo/n) for lo in [ro*v['Lo'],Rf*v['fl'],(R+a)*v['L'],rn*v['L']])
    D,di=old.diameter(st,ds,v['directions'])
    def point(index,terminal):
        index=int(index);nu=144;nr=53;radial,u=divmod(index,nu);th=2*arb.pi()*u/nu
        if radial<nr:
            j=radial*n//(nr-1);r=b+ro*U[j]
            return [s+r*th.cos(),r*th.sin(),-ro*V[j]]
        i=radial-nr
        if i:
            j=(i-1)*n//(nr-1);ax=xe+lh+rn*A[j];r=a-rn*B[j]
        else:ax=xe;r=a
        if not terminal:return [ax,r*th.sin(),H-r*th.cos()]
        th+=phase;y=r*th.sin()
        return [ax*yaw.cos()+y*yaw.sin(),-ax*yaw.sin()+y*yaw.cos(),H+dz-r*th.cos()]
    idx=model['active'];w=model['weights'];den=2**36
    ww=np.rint(w*den).astype('int64');ww[np.argmax(ww)]+=den-int(ww.sum())
    if (ww<0).any() or int(ww.sum())!=den:raise ValueError('weights')
    nums=ww.tolist();ww=[arb(int(e))/den for e in ww];X=[point(i,False) for i in idx];Y=[point(i,True) for i in idx]
    mx=[sum(w*x[i] for w,x in zip(ww,X)) for i in range(3)]
    my=[sum(w*x[i] for w,x in zip(ww,Y)) for i in range(3)]
    X=[[x[i]-mx[i] for i in range(3)] for x in X];Y=[[x[i]-my[i] for i in range(3)] for x in Y]
    sums=sum(w*sum(t*t for t in x+y) for x,y,w in zip(X,Y,ww))
    C=[[sum(w*x[i]*y[j] for w,x,y in zip(ww,X,Y)) for j in range(3)] for i in range(3)]
    M=np.array([[float(t.mid()) for t in v] for v in C])
    _,_,Vh=np.linalg.svd(M);P=[[rat(x) for x in line] for line in Vh.T]
    err=arb(0)
    for i in range(3):
        row_error=sum(abs(sum(P[j][i]*P[j][k] for j in range(3))-int(i==k)).upper() for k in range(3))
        err=err.union(row_error).upper()
    if err>=1:raise ValueError('singular witness basis')
    tr=0
    for k in range(3):
        col=[sum(C[i][j]*P[j][k] for j in range(3)) for i in range(3)]
        tr+=sum(abs(t).upper()**2 for t in col).sqrt()
    dm=(sums-2*tr/(1-err).sqrt()).sqrt()
    # Select one pair in stored true material order. Only the subsequent
    # outward recomputation, including the cap world yaw, certifies its chord.
    Ynum=model['terminal'];ns=53*144;ii=np.arange(0,ns,18);jj=np.arange(ns,len(Ynum),18)
    far=(-1.,None,None)
    for j in jj:
        vv=np.linalg.norm(Ynum[ii]-Ynum[j],axis=1);i=int(np.argmax(vv))
        if vv[i]>far[0]:far=(vv[i],int(ii[i]),int(j))
    Xf=point(far[1],True);Yf=point(far[2],True)
    dend=sum((x-y)**2 for x,y in zip(Xf,Yf)).sqrt()
    true_margins=[b-s-r0,r1-arb(15)/8,R-a-1,Rf-1,rn-1,ro-1,a-1,L0+dz,H+dz-a-1-zf]
    if not all(z.lower()>0 for z in true_margins):raise ValueError(('whole rim/tube',list(map(str,true_margins))))
    dm0=old.low(dm);dh=old.low((dend-rat(D))/2)
    return dict(index=row['index'],parent=row['parent'],L=float(L0.mid()),horizontal=float(lh.mid()),
                Dupper=D,marked_lower=dm0,marked_margin=old.low(dm-rat(D)*3/10),haus_lower=dh,
                exact_rim_margin=old.low(true_margins[0]),elbow_reach_room=old.low(R-a-1),
                neck_height_room=old.low(true_margins[-1]),weight_indices=idx.tolist(),
                diameter_direction=di,pair=[far[1],far[2]],meridian_error=ds,
                tail_height=[old.low(ht),old.high(ht)],integer_weights=nums)


def run(cfg,previous,out):
    ctx.prec=128;out.mkdir(exist_ok=True,parents=True)
    data=json.loads(next(previous.rglob('changed.json')).read_text());cases=[w for w in data['cases'] if 'margin' in w]
    selected=sorted(cases,key=lambda w:-w['margin'])[:cfg['retained']]
    vals=[];valid={};v=samples(cfg)
    for w in selected:
        model=np.load(next(previous.rglob(f"full-hard-marks-{w['marked_model']}.npz")))
        res=evaluate(w,model,cfg,v);vals.append(res)
        print('DIRECTED_CHANGED_SHELL',json.dumps(res),flush=True)
        if res['marked_margin']>0 and res['haus_lower']>0 and res['Dupper']<=10:
            p=w['proposed_pose'];valid[p['horizontal'],p['length']]=p
        (out/'directed.json').write_text(json.dumps(vals,indent=1)+'\n')
    c=cfg['shape'];c['initial_angles']=[np.pi/2];c['terminal_angles']=[np.pi/2]
    body=inclined.Sphere(c,inclined.collar())
    # Archive full slab propagators as well as the compressed pencil. The
    # horizontal cylinder length can then be varied by finite matrix algebra.
    original_turn=closed.turn_back
    def archive_turn(m,rad,rc,quarter,spans):
        edges,back=original_turn(m,rad,rc,quarter,spans)
        np.savez_compressed(out/f'elbow-full-transfer-{m[-1]}.npz',m=m,edges=edges,matrices=np.asarray(back))
        return edges,back
    closed.turn_back=archive_turn
    original_entry=closed.entrance
    def archive_entry(m,U,qend,rad,Rf):
        result=original_entry(m,U,qend,rad,Rf);z=result[-1]
        stations=np.unique(np.r_[0.,z.t,.024,.976,1.])
        np.savez_compressed(out/'natural-flare-full-transfer.npz',m=m,U=U,rad=rad,stations=stations,AC=z.sol(stations),qend=qend)
        return result
    closed.entrance=archive_entry
    results=marks.complete_pencils(body,list(valid.values()),cfg,out)
    (out/'pencils.json').write_text(json.dumps(results,indent=1)+'\n')


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
