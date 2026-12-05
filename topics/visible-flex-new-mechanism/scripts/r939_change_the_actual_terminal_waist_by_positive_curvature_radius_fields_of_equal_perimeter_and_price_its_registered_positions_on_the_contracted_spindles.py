"""Genuinely different, equal-perimeter terminal waists, as exact common-metric cylindrical material strips."""
import argparse
import json
import math
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.stats import qmc

import r939_enclose_the_optimal_rigid_material_displacement_of_the_certified_waist_including_fractional_shoulder_advances_against_the_old_true_paths as mark
import r939_bound_the_two_free_terminal_material_points_from_only_the_retained_waist_or_early_shoulder_and_the_initial_marked_distances as free

v,I=mark.v,mark.I
old=mark.old
R=Q(31,100)
SCALE=free.SCALE
TWOPI=2*np.pi
DEL=v.f.wrap(Q(1000001,999999))
AR=lambda x:arb(int(Q(x).numerator))/int(Q(x).denominator)


def curve_lengths(w):
    stack=[mark.controls(w,0)];ans=I(np.zeros(w.count))
    for _ in range(2):
        fresh=[]
        for c in stack:
            rows=[c]
            for _ in range(5):rows.append([(l+r)/2 for l,r in zip(rows[-1],rows[-1][1:])])
            fresh.extend(([r[0] for r in rows],[r[-1] for r in reversed(rows)]))
        stack=fresh
    for c in stack:
        z=c[-1]-c[0];lower=v.vdot(z,z).sqrt()
        upper=sum((v.vdot(r-l,r-l).sqrt() for l,r in zip(c,c[1:])),I(np.zeros(w.count)))
        ans+=I(lower.l,upper.h)
    cum=[I(0.)]
    for j in range(w.count):cum.append(cum[-1]+ans[j])
    return I(np.array([a.l for a in cum]),np.array([a.h for a in cum]))


def library():
    # Each template is one nonnegative Fejer polynomial of mean one.
    return [(p,Q(j,nt*p),m) for p,nt,m in ((2,6,6),(3,6,4),(2,4,2)) for j in range(nt)]


def coefficients(weights,P):
    K=12;c=np.zeros(K);s=np.zeros(K)
    for wt,(n,rot,d) in zip(weights,library()):
        for l in range(1,d+1):
            j=n*l;v0=2*(1-l/(d+1))*(P-float(R))*wt
            c[j-1]+=v0*np.cos(TWOPI*float(rot)*j);s[j-1]+=v0*np.sin(TWOPI*float(rot)*j)
    return c,s


def polar(phi,P,c,s):
    n=np.arange(1,len(c)+1);n=n[1:];c=c[1:];s=s[1:]
    k=phi[:,None]*n;co=np.cos(k);si=np.sin(k)
    den=1.-n*n
    h=P+co@(c/den)+si@(s/den)
    dh=si@(-n*c/den)+co@(n*s/den)
    arc=P*phi+si@(c/n)+(1-co)@(s/n)
    rad=P+co@c+si@s
    xy=np.c_[h*np.cos(phi)-dh*np.sin(phi),h*np.sin(phi)+dh*np.cos(phi)]
    return arc,rad,xy


def nominal(cur,P,weights,phase):
    cc,ss=coefficients(weights,P);g=np.linspace(0,TWOPI,1537);a,_,_=polar(g,P,cc,ss)
    arc=cur+phase*(TWOPI*P)
    turns=np.floor(arc/(TWOPI*P));v0=arc-turns*(TWOPI*P)
    pp=np.interp(v0,a,g)+turns*TWOPI
    for _ in range(2):
        val,rate,_=polar(pp,P,cc,ss);pp+=(arc-val)/rate
    return pp,polar(pp,P,cc,ss)[2]


def exact_shape(wts,cum,phase,nominal,ids):
    weights=[Q(int(w),2**28) for w in wts];assert sum(weights)==1 and min(weights)>=0
    L=arb(float(cum.l[-1])).union(arb(float(cum.h[-1])));P=L/(2*arb.pi())
    cc=[arb(0) for _ in range(13)];ss=[arb(0) for _ in range(13)]
    for wt,(n,rot,d) in zip(weights,library()):
        for k in range(1,d+1):
            j=n*k;delta=2*arb.pi()*AR(rot*j);a=2*AR(wt)*(1-AR(Q(k,d+1)))*(P-AR(R))
            cc[j]+=a*delta.cos();ss[j]+=a*delta.sin()
    X=[];N=[];max_err=0.
    for ix,ph in zip(ids,nominal):
        target=arb(float(cum.l[ix])).union(arb(float(cum.h[ix])))+AR(phase)*L
        t=arb(float(ph))
        def field(u,arc):
            a=P*u;h=P;dh=arb(0)
            for n in range(2,13):
                co=(n*u).cos();si=(n*u).sin()
                if arc:a+=(cc[n]*si+ss[n]*(1-co))/n
                else:
                    h+=(cc[n]*co+ss[n]*si)/(1-n*n)
                    dh+=n*(-cc[n]*si+ss[n]*co)/(1-n*n)
            return a if arc else (h,dh)
        err=abs(field(t,True)-target)/AR(R)
        max_err=max(max_err,float(err.upper()))
        u=(t-err).union(t+err);h,dh=field(u,False)
        co,si=u.cos(),u.sin()
        X.append([v.ar.arbI(h*co-dh*si),v.ar.arbI(h*si+dh*co),I(0.)])
        N.append([v.ar.arbI(co),v.ar.arbI(si),I(0.)])
    def pack(q):return v.stack([I(np.array([a[i].l for a in q]),np.array([a[i].h for a in q])) for i in range(3)])
    return pack(X),pack(N),max_err


def weights(z):
    k=np.floor(z/z.sum()*2**28).astype(np.int64);k[np.argmax(k)]+=2**28-k.sum();return k


def scan(wide,cum,W,cfg):
    P=cum.mid()[-1]/TWOPI
    orientation=np.sign(np.cross(wide.table[0,0,0,0],wide.table[0,0,0,1])[2])
    data=v.hard_native(wide,0,960,Q(0))[0];src=data[::5];X=src.mid();Xc=X-np.mean(X,axis=0)
    sel=np.arange(0,192,4)
    phases=[Q(j,960) for j in cfg['shifts']]
    template=library();D=len(template)
    samples=list(np.eye(D))
    sob=qmc.Sobol(D+2,scramble=True,seed=108).random_base2(cfg['sobol_power'])
    for row in sob:
        w=(-np.log(np.maximum(row[:D],1.e-15)))**(1+8*row[-2])
        w[np.argsort(w)[:int(row[-1]*(D-1))]]=0.
        samples.append(w/w.sum())
    upper=(W[:48,:48]/SCALE)**2*(1000001/999999)
    U=upper.copy();np.fill_diagonal(U,np.inf)
    valid=[];best=[];rejected=0;tested=0
    phi=np.linspace(0,TWOPI,1537);arc0=cum.mid()[::5][:-1];arc48=arc0[sel]
    for j,z in enumerate(samples):
        wt=weights(z);w=wt/2**28;c,s=coefficients(w,P)
        arc,_,xy=polar(phi,P,c,s);arc=arc/(TWOPI*P)
        for phase in phases:
            tested+=1;knots=np.mod(arc0/(TWOPI*P)+float(phase),1.)
            y=np.c_[np.interp(knots,arc,xy[:,0]),orientation*np.interp(knots,arc,xy[:,1]),np.full(192,X[0,2])]
            yy=y[sel];dd=np.sum((yy[:,None]-yy[None,:])**2,axis=-1)-U
            excess=float(dd.max())
            yc=y-np.mean(y,axis=0);O=np.linalg.svd(Xc.T@yc);rough=np.linalg.norm(Xc@(O[0]@O[2])-yc,axis=1).max()
            rr=(rough-7*max(0,excess),j,phase,wt,excess)
            best.append(rr)
            if excess<1e-4:valid.append(rr)
            else:rejected+=1
    def rank(rows):
        keep=[]
        for _,j,f,wt,ex in sorted(rows,key=lambda x:x[0],reverse=True):
            if all(j!=a[1] or abs(float(f-a[2]))>.015 for a in keep):
                keep.append((_,j,f,wt,ex))
            if len(keep)>=cfg['nominees']:break
        return keep
    nominees=rank(valid)+rank(best)
    chosen=set();d=[]
    for _,j,f,wt,ex in nominees:
        if (j,f) in chosen:continue
        chosen.add((j,f));p,xy=nominal(arc0,P,wt/2**28,float(f))
        yy=np.c_[xy*np.array([1.,orientation]),np.full(len(xy),X[0,2])]
        score,w=old.rms_proposal(X,yy,200)
        d.append((score-8*max(0,ex),j,f,wt,p,w,ex))
    d.sort(key=lambda x:x[0],reverse=True)
    return d[:cfg['certify']],dict(templates=D,actual_shapes=len(samples),actual_shape_phases=tested,
                                  screened_out_numerically=rejected,nominees=len(d))


def run(a,c):
    ctx.prec=176;tic=time.perf_counter();cfg=c['new_waists']
    raw=v.yaw.receiver.op.prior.before.read(a.input/'native',c['native']['samples'])
    wide=v.yaw.receiver.old.ports.world.Wide(raw,2)
    source=v.hard_native(wide,0,960,Q(0))[0][::5];cum=curve_lengths(wide)
    if not arb(float(cum.l[-1]))>2*arb.pi()*AR(R):raise ArithmeticError('Curvature-radius budget exceeds the mean radius')
    with np.load(a.input/'three_rims'/cfg['matrix']) as z:full=z['upper']
    full=full[np.ix_(np.r_[np.arange(144),192+np.arange(144)],np.r_[np.arange(144),192+np.arange(144)])]
    opts,stats=scan(wide,cum,full,cfg)
    doc=dict(status='running',length=[float(cum.l[-1]),float(cum.h[-1])],scan=stats,retained=[])
    def flush():
        doc['seconds']=time.perf_counter()-tic
        (a.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    flush()
    Y=free.data(wide,0)[0];fields={}
    orientation=np.sign(np.cross(wide.table[0,0,0,0],wide.table[0,0,0,1])[2]);assert abs(orientation)==1
    for _,j,f,wt,p,w,ex in opts:
        X,N,err=exact_shape(wt,cum,f,p,np.arange(0,960,5));X=X*I(np.array([1.,orientation,1.]))+v.stack([I(0.),I(0.),source[0,2]]);N=N*I(np.array([1.,orientation,1.]))
        fields[f'lo_{j}_{f.numerator}_{f.denominator}']=X.l;fields[f'hi_{j}_{f.numerator}_{f.denominator}']=X.h
        lower=old.certify_rms(source,X,w)
        sites=X[::4];ns=N[::4]
        mask=mark.old.waist.distance(sites,sites,3).sq()-DEL*(I(full[:48,:48])/SCALE).sq()
        np.fill_diagonal(mask.l,-np.inf)
        # The old free material marks suggest directions through the new
        # waist. Only retained row-zero positions and normals enter the cone.
        B=free.cat(sites,sites,sites,sites*I(free.calc.SIG),sites*I(free.calc.SIG),sites*I(free.calc.SIG))
        NB=free.cat(ns,ns,ns,ns*I(free.calc.SIG),ns*I(free.calc.SIG),ns*I(free.calc.SIG))
        test=[free.witness((Y,B,NB),full,ab,0,True,[0,3],Q(1,1000000)) for ab in cfg['pairs']]
        row=dict(template=j,phase=str(f),weights=wt.tolist(),marked_lower=lower,terminal_angle_error=err,
                 native_squared_excess=float(mask.l.max()),free_chord_excess=max(k['excess_lower'] for k in test),
                 free_witness=max(test,key=lambda k:k['excess_lower']),proposal_excess=ex)
        doc['retained'].append(row);flush()
    np.savez_compressed(a.out/'new-waist-certified-fields.npz',**fields)
    doc['status']='complete';flush()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('input','out','config'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);run(a,json.loads(a.config.read_bytes()))
