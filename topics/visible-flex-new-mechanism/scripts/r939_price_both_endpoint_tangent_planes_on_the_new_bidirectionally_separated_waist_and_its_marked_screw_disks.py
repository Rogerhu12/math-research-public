"""Directed endpoint-turn losses for actual registered routes joining the new separated hardware."""
import argparse
import json
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb,ctx
import r939_move_the_complete_pitched_polar_rims_agrees_with_the_true_initial_distances_to_the_new_equal_perimeter_waist as price
import r939_enclose_the_two_moving_screw_caps_and_their_rolling_centers_at_every_time_of_the_new_equal_perimeter_waist_motion as hard


def normalize(x):
    return x/np.maximum(np.linalg.norm(x,axis=-1,keepdims=True),1.e-15)


def select(X,N,Y,M,U):
    delta=Y[None]-X[:,None];d=np.linalg.norm(delta,axis=-1)
    valid=np.isfinite(U)&(d>.00001)
    scale=.29627;bound=U*np.sqrt(1.000001/.999999);W=normalize(delta)
    a=np.broadcast_to(N[:,None],W.shape).copy();b=np.broadcast_to(M[None],W.shape).copy()
    a*=np.where(np.sum(W*a,axis=-1)>0,1.,-1.)[:,:,None];b*=np.where(np.sum(W*b,axis=-1)>0,1.,-1.)[:,:,None]
    kept=[]
    for V in (W,a,b,normalize(W+.25*a),normalize(W+.25*b),normalize(W+.25*(a+b))):
        alpha=np.arcsin(np.minimum(1.,np.abs(np.sum(V*a,axis=-1))))
        beta=np.arcsin(np.minimum(1.,np.abs(np.sum(V*b,axis=-1))))
        p=np.minimum(alpha,bound/(2*scale));q=np.minimum(beta,bound/(2*scale))
        score=np.where(valid,np.sum(V*delta,axis=-1)+scale*(p-np.sin(p)+q-np.sin(q))-bound,-np.inf)
        for i in np.argsort(score,axis=None)[-10:]:
            ix,jx=np.unravel_index(i,score.shape)
            if np.isfinite(score[ix,jx]):kept.append((score[ix,jx],int(ix),int(jx),V[ix,jx]))
    return sorted(kept,key=lambda k:k[0],reverse=True)


def arr(A,B):
    return [[hard.interval(float(x),float(y)) for x,y in zip(a,b)] for a,b in zip(A,B)]


def reflect(z):
    return [z[0],z[1],-z[2]]


def midpoint(z):
    return np.asarray([[float(q.mid()) for q in a] for a in z])


def rim(f):
    frame=hard.Time(arb(1),f);a=hard.ar(Q(83,100));X=[];N=[]
    for j in range(48):
        u=2*arb.pi()*j/48;s=a.sin()
        x,n=frame.local(s*u.sin(),-s*u.cos(),a.cos())
        nx=frame.orient([v-p for v,p in zip(x,frame.pole)])
        X.append([v+p for v,p in zip(nx,frame.P)]);N.append(frame.orient(n))
    return X,N


def waist_angle(c,j,V):
    m=len(c);a,b,e=c[(j-1)%m],c[j],c[(j+1)%m]
    proj=[]
    for p,q in ((a,b),(b,e)):
        dx=q[0]-p[0];dy=q[1]-p[1];z=(hard.sq(dx)+hard.sq(dy)).sqrt()
        if not(z>0):return arb(0)
        proj.append((dx*V[1]-dy*V[0])/z)
    if (proj[0]>0 and proj[1]>0) or (proj[0]<0 and proj[1]<0):
        return abs(proj[0]).lower().min(abs(proj[1]).lower())
    return arb(0)


def turn(src,tgt,source_normal,target_normal,direction,U):
    r=hard.ar(Q(29627,100000));k=hard.ar(Q(1000001,999999)).sqrt()
    V=[hard.ar(float(x)) for x in direction];nv=sum(hard.sq(x) for x in V).sqrt()
    if not(nv>0):return None
    V=[x/nv for x in V]
    cap=k*hard.ar(float(U));p=sum((b-a)*w for a,b,w in zip(src,tgt,V));charge=[]
    for fn in (source_normal,target_normal):
        s=fn(V).lower().max(arb(0)).min(arb(1))
        angle=s.asin().min(cap/(2*r))
        charge.append(r*(angle-angle.sin()))
    gap=p+sum(charge)-cap
    return dict(gap_lower=hard.lo(gap),projected_lower=hard.lo(p),charges_lower=[hard.lo(z) for z in charge],
                initial_cost_upper=hard.hi(cap/k),allowed_upper=hard.hi(cap),direction=direction.tolist())


def main(a,cfg):
    ctx.prec=144;start=time.perf_counter();out=[]
    with np.load(a.input/'graph_return'/cfg['graph_return']['vertices']['name']) as f:L,H,marks=[f[k] for k in ('lo','hi','marks')]
    with np.load(a.input/'graph_return'/cfg['graph_return']['paths']['name']) as f:U=f['upper']/int(f['scale'])
    lim,upper,*_=price.source_bounds(L,H,marks,U)
    np.savez_compressed(a.out/'registered-initial-upper-bounds.npz',waist=lim,cap=upper)
    opp=upper[:48,48:];same=upper[:48,:48]
    # A regional load is compared only with its own true geometry.
    poses=json.loads((a.input/'saved_cap'/'summary.json').read_bytes())['fits']
    with np.load(a.input/'waist_partial'/'new-waist-certified-fields.npz') as f:
        for pose in poses:
            ph=Q(pose['phase']);key=f"{pose['template']}_{ph.numerator}_{ph.denominator}"
            waist=arr(f['lo_'+key],f['hi_'+key]);m=len(waist)
            cap,norm=rim(pose['fit']);bottom=[reflect(z) for z in cap];botnorm=[reflect(z) for z in norm]
            C=waist[::4];X=C+[reflect(z) for z in C];xx=midpoint(waist)
            tan=normalize(np.roll(xx,-1,axis=0)-np.roll(xx,1,axis=0))[::4]
            N=np.c_[-tan[:,1],tan[:,0],np.zeros(len(tan))];N=np.r_[N,N]
            def dots(n):return lambda v:abs(sum(a*b for a,b in zip(n,v)))
            rec=[]
            for mode,A,NA,B,NB,bounds in (
                ('waist-to-cap',X,N,cap+bottom,midpoint(norm+botnorm),lim),
                ('cap-to-opposite',cap,midpoint(norm),bottom,midpoint(botnorm),opp),
                ('same-cap',cap,midpoint(norm),cap,midpoint(norm),same)):
                trials=select(midpoint(A),NA,midpoint(B),NB,bounds);best=None
                for _,i,j,v in trials:
                    if mode=='waist-to-cap':
                        s0=lambda w:waist_angle(waist,4*(i%48),w);s1=dots((norm+botnorm)[j])
                    else:s0=dots(norm[i]);s1=dots((botnorm if mode=='cap-to-opposite' else norm)[j])
                    t=turn(A[i],B[j],s0,s1,v,bounds[i,j])
                    if t is not None and (best is None or t['gap_lower']>best['gap_lower']):
                        best=dict(i=i,j=j,**t)
                rec.append(dict(kind=mode,actual=best))
            out.append(dict(template=pose['template'],phase=pose['phase'],h=pose['fit']['h'],pitch=pose['fit']['pitch'],tests=rec))
    (a.out/'summary.json').write_text(json.dumps(dict(rows=out,seconds=time.perf_counter()-start),allow_nan=False)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for v in ('input','out','config'):p.add_argument('--'+v,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
