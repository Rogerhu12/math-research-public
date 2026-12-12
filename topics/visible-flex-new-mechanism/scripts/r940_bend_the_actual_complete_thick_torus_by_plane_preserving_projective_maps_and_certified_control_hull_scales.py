"""Projectively bend a certified physical torus. Both convex-hull maxima keep its true rolling radius."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
import reach_preserving_registered_affine_parent as parent
from actual_affine_physical_family_before_the_projective_change import AFFINE_RUN,AFFINE_ZIP

DEN=1<<28
OUT='projective_changes_of_the_returned_positive_physical_torus_with_a_certified_rolling_radius.json'
PAR='continuous_projective_poles_and_scales_on_the_actual_certified_affine_torus.npz'


def extrema(T):
    G=T@T.swapaxes(1,2);a=G[:,0,0];b=G[:,1,1];z=np.hypot(a-b,2*G[:,0,1])
    return float(np.min(a+b-z)/2),float(np.max(a+b+z)/2)


def safe_scale(V,c):
    w=1.+V@c
    if np.min(w)<=0:raise ValueError('projective pole inside control hull')
    a=np.linalg.norm(V,axis=1)*np.linalg.norm(c)
    s=.5*(np.sqrt(4*w+a*a)+a)
    return float(w.max()*np.max(s**3/w))


def push(x,T,c):
    w=1.+x@c
    return T/w[:,None,None]-(T@c)[:,:,None]*x[:,None,:]/w[:,None,None]**2


def metric_cost(x,W,V,c,target):
    lo,hi=extrema(push(x,W,c));floor=safe_scale(V,c)
    scale=max(floor,np.sqrt(2*target/(lo+hi)))
    return max(1.-scale**2*lo/target,scale**2*hi/target-1.),scale/floor


def choose(x,W,V,target,limit,start):
    directions=np.array([(a,b,c) for a in (-1,0,1) for b in (-1,0,1) for c in (-1,0,1) if (a,b,c)!=(0,0,0)],float)
    directions/=np.linalg.norm(directions,axis=1)[:,None]
    c=np.zeros(3);score,h=metric_cost(x,W,V,c,target)
    if np.linalg.norm(start)<=limit:
        val,v=metric_cost(x,W,V,start,target)
        if val<score:c=start.copy();score=val;h=v
    for step in (.5,.25,.125,.0625,.03125,.015625):
        base=c.copy()
        for d in directions:
            trial=base+limit*step*d
            if np.linalg.norm(trial)>limit:continue
            val,v=metric_cost(x,W,V,trial,target)
            if val<score-1e-11:score,h,c=val,v,trial
    return c,h,score


def affine_at(T,A,t):
    j,w=parent.at(t,T);l=A[j].astype(float)/parent.DEN;r=A[j+1].astype(float)/parent.DEN
    return np.linalg.cholesky((1-w)*(l@l.T)+w*(r@r.T))


def frame(K,tk,den,layers,nodes,q,t,T,A):
    j,w=parent.at(t,tk);B=parent.clock.physical(K,tk,den,q,t,layers,nodes)
    ck=(((1-w)*K[j]+w*K[j+1])/den).reshape(-1,3)
    L=affine_at(T,A,t);center=ck.mean(axis=0)
    return (B[:,0]-center)@L,B[:,1:3]@L,(ck-center)@L


def recover(p):
    link=json.loads((p/'bound_complete_physical_parent.json').read_text())
    if (link['run'],link['sha256'])!=(parent.RUN,parent.HASH):raise ValueError('different retained physical source')
    source=json.loads((p/parent.OUT).read_text())
    with np.load(p/parent.PAR,allow_pickle=False) as z:
        if not source['finished'] or int(z['world'])!=parent.RUN or int(z['denominator'])!=parent.DEN:
            raise ValueError('incompatible physical clock')
        choice=source['selected'] if source['selected'] is not None else 0
        A=z['triangular'][choice].copy();t=z['nodes'].copy();u=z['positive_transfer'][choice]
    K,tk,den,ep,c,nodes,guards,tube=parent.load_inputs(p)
    if (source['world'],source['source_sha'],source['chart'])!=(parent.RUN,parent.HASH,parent.CHART_RUN):raise ValueError('affine choices do not belong to this registered physical input')
    I=np.eye(3,dtype=int).astype(object);unit=parent.DEN**2
    if not np.array_equal(A[0],np.eye(3,dtype=np.int64)*parent.DEN):raise ValueError('new initial image')
    for B,v in zip(A,u):
        G=B.astype(object)@B.astype(object).T;e=int(v)
        if e<unit or not parent.psd(G-e*I) or not parent.psd((2*e-unit)*I-G):raise ValueError('uncertified actual affine shape')
    return K,tk,den,ep,c,nodes,guards,t,A,choice,source


def rd(x,d):
    return F(int(x),int(d))


def arbq(q):
    return arb(q.numerator)/q.denominator


def endpoints(K,den,A,c,h,layers,guards,ep):
    n,m=K.shape[1:3];N=n*m
    AA=A.astype(object);D=K[-1].reshape(-1,3).astype(object);center=D.sum(axis=0)
    V=(N*D-center)@AA
    vd=N*den*parent.DEN
    ctx.prec=140;csum=sum(int(y)**2 for y in c);cc=[rd(v,DEN) for v in c];highw=F(0)
    lb=ub=0.
    for row in V:
        w=1+rd(sum(int(y)*int(z) for y,z in zip(row,c)),vd*DEN);highw=max(highw,w)
        if w<=0:raise ValueError('terminal denominator')
        a2=rd(sum(int(y)**2 for y in row)*csum,vd**2*DEN**2)
        av=arbq(a2);ww=arbq(w);ss=((4*ww+av).sqrt()+av.sqrt())/2
        rr=ss**3/ww
        lb=max(lb,np.nextafter(float(rr.lower()),-np.inf));ub=max(ub,np.nextafter(float(rr.upper()),np.inf))
    sl=F(float(lb))*highw*rd(h,DEN);su=F(float(ub))*highw*rd(h,DEN);sm=(sl+su)/2
    L=np.asarray([[rd(v,parent.DEN) for v in r] for r in A],dtype=object)
    bar=np.asarray([rd(v,den*N) for v in center],dtype=object)
    def project(xx):
        v=(np.asarray(xx,dtype=object)-bar)@L
        w=1+sum(x*y for x,y in zip(v,cc))
        return v/w
    o=parent.clock.old;o.cert.DEN=den
    Lb=max(max(sum(abs(v) for v in row) for row in L),max(sum(abs(v) for v in row) for row in L.T))
    dm=min(1+rd(sum(int(y)*int(z) for y,z in zip(row,c)),vd*DEN) for row in V)
    # Since sigma_plus^3/w<=ub and w<=highw, max(1,ub*highw) also bounds sigma_plus.
    lip=su*Lb*max(F(1),F(float(ub))*highw)/dm**2*o.world_lip(K[-1],den)
    cap=F(*ep['D_rational']);signs=[]
    for item in guards:
        q=item['q'];pq,e=parent.clock.endpoint(q,layers,parent.chart.DEN)
        x=[o.cert.exact_point(K[0],v) for v in q]
        y=[project(o.cert.exact_point(K[-1],v)) for v in pq]
        er=lip*max(e,default=F(0))+(su-sl)/2*max(sum(map(abs,v)) for v in y)
        v=max(F(0),o.macros.rigorous(x,[sm*z for z in y],np.asarray(item['weights'],np.int64),item['sign'])-er)/cap
        signs.append([int(item['sign']),v.numerator,v.denominator])
    a,b=[project(o.cert.exact_point(K[-1],q)) for q in ep['terminal_pair']]
    ds=sum((a-b)**2)*sl**2;t=10**12
    image=(F(isqrt(ds.numerator*t*t//ds.denominator),t)-cap)/2
    return dict(valid=bool(image>0 and all(10*n>3*d for _,n,d in signs)),signed=signs,
                image=[image.numerator,image.denominator],scale=[float(sl),float(su)])


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    K,tk,den,ep,layers,nodes,guards,T,A,choice,old=recover(p)
    # All space/time control hulls, including the positive interpolated affine matrix.
    diam=[int(K[...,j].max())-int(K[...,j].min()) for j in range(3)]
    r2=sum(rd(v,den)**2 for v in diam)*max(sum(rd(v,parent.DEN)**2 for v in b.ravel()) for b in A)
    limit=.47/np.sqrt(float(r2));knots=np.unique(np.r_[np.linspace(0,1,41),T,tk[::17]])
    q=parent.core.parent.points
    Q=np.vstack((q((35,39),.367),q((31,37),.693),*(np.asarray(g['q']) for g in guards),[a['q'] for a in layers.patches]))
    _,z,_=frame(K,tk,den,layers,nodes,Q,0.,T,A);W=np.linalg.inv(np.linalg.cholesky(z@z.swapaxes(1,2)))
    old_b=old['b_numerator'][choice]/old['b_denominator'];C=[np.zeros((len(knots),3),np.int64)];H=[np.full(len(knots),DEN,np.int64)]
    proposal=[]
    for ratio in (1.,1.065,1.14):
        target=ratio/old_b;c=np.zeros((len(knots),3),np.int64);h=np.full(len(knots),DEN,np.int64);pure=h.copy()
        for i,t in enumerate(knots[1:],1):
            x,z,v=frame(K,tk,den,layers,nodes,Q,t,T,A);z=W@z
            ri,hi,score=choose(x,z,v,target,limit,c[i-1]/DEN)
            c[i]=np.rint(DEN*ri).astype(np.int64)
            score,hi=metric_cost(x,z,v,c[i]/DEN,target);h[i]=max(DEN,round(DEN*hi))
            _,oldh=metric_cost(x,z,v,np.zeros(3),target);pure[i]=max(DEN,round(DEN*oldh))
        for k in (0,1,2):
            if k==0:cp=np.zeros_like(c);hp=pure
            elif k==1:cp=c;hp=h
            else:cp=np.rint(c/2).astype(np.int64);hp=np.rint((h+DEN)/2).astype(np.int64)
            if not any(np.array_equal(cp,yy) and np.array_equal(hp,zz) for yy,zz in zip(C,H)):
                C.append(cp.copy());H.append(hp.copy());proposal.append([ratio,k])
    if any(r2*max(sum(rd(v,DEN)**2 for v in row) for row in c)>=1 for c in C):
        raise ArithmeticError('inconclusive uniform positivity of the projective denominator')
    ends=[endpoints(K,den,A[-1],c[-1],h[-1],layers,guards,ep) for c,h in zip(C,H)]
    norm2=max(r2*max(sum(rd(v,DEN)**2 for v in row) for row in c) for c in C)
    np.savez_compressed(out/PAR,source=AFFINE_RUN,physical_choice=choice,pole=np.stack(C),factor=np.stack(H),denominator=DEN,nodes=knots)
    Qf=np.vstack((Q,q((61,67),.147),q((59,63),.715),q((43,47),.421)))
    th=2*np.pi*(np.arange(17)+.321)/17;unit=np.c_[np.cos(th),np.sin(th)]
    if layers.patches:Qf=np.vstack((Qf,*((a['q']+unit*k*a['radius'])%1. for a in layers.patches for k in (.27,.65,.91))))
    times=np.unique(np.r_[knots,tk,(tk[1:]+tk[:-1])/2,(np.arange(123)+.591)/123,(np.arange(97)+.841)/97])
    _,z,_=frame(K,tk,den,layers,nodes,Qf,0.,T,A);W=np.linalg.inv(np.linalg.cholesky(z@z.swapaxes(1,2)))
    small=np.full(len(C),np.inf);big=np.zeros(len(C))
    S=dict(input=AFFINE_RUN,input_zip=AFFINE_ZIP,actual_affine_choice=choice,grid=[len(times),len(Qf)],physics=proposal,
           original_initial_D=ep['D_rational'],endpoint=ends,uniform_pole_product_squared=[norm2.numerator,norm2.denominator],finished=False)
    for i,t in enumerate(times):
        x,z,v=frame(K,tk,den,layers,nodes,Qf,t,T,A);z=W@z
        j,w=parent.at(t,knots)
        for k,(cp,hp) in enumerate(zip(C,H)):
            c=((1-w)*cp[j]+w*cp[j+1])/DEN;h=((1-w)*hp[j]+w*hp[j+1])/DEN
            s=safe_scale(v,c)*h;lo,hi=extrema(push(x,z,c))
            small[k]=min(small[k],s*s*lo);big[k]=max(big[k],s*s*hi)
        if (i+1)%140==0:S.update(priced=i+1,lower=small.tolist(),upper=big.tolist());(out/OUT).write_text(json.dumps(S))
    b=np.rint(2/(small+big)*(1<<30)).astype(np.int64);balance=b/(1<<30)
    prices=[parent.values(m,M,z) for m,M,z in zip(small,big,balance)]
    base=[parent.values(small[0],big[0],z) for z in balance]
    signed=[j for j in range(1,len(C)) if ends[j]['valid'] and max(prices[j])+1e-8<min(max(prices[0]),max(base[j]))]
    pure=[j for j in [0,*signed] if not np.any(C[j])]
    chosen=min(signed,key=lambda j:max(prices[j]),default=None)
    S.update(finished=True,selected=chosen,best_scaling=min(pure,key=lambda j:max(prices[j])),
             lower=small.tolist(),upper=big.tolist(),b_numerator=b.tolist(),b_denominator=1<<30,
             common_tensor=prices,same_frozen_target_on_parent=base,initial_metric=[parent.values(m,M,1.) for m,M in zip(small,big)])
    (out/OUT).write_text(json.dumps(S))
    print('finite projective physical changes with continuous tube transfer',S['grid'],chosen,S['best_scaling'],
          [(i,prices[i],base[i],np.max(abs(C[i])),[(s,n/d) for s,n,d in ends[i]['signed']]) for i in dict.fromkeys([0,S['best_scaling'],*([chosen] if chosen is not None else [])])],flush=True)


if __name__=='__main__':main()
