"""Construct a new cardinal surface from the actual smooth focal repair and certify its own diameter and motion."""
from pathlib import Path
from fractions import Fraction as F
import json
import os
import time
import numpy as np
from flint import ctx
import actual_support_focal_repair as old
import exact_knots_diameter as certified
import attained_dyadic_world_continuous_verifier as cover

RUN=48939725793
HASH='fb8da8a2dbda1d8d1065a0aa5f8e23efa917624ff679d8bebeccc1961b89b3c8'
CHOICE=6
SH=(97,101)
DEN=1<<28
TD=1<<22
OUT='independent_dyadic_quintic_reconstruction_and_true_full_slab_geometry_of_the_repaired_terminal_support_torus.json'
PAR='dyadic_quintic_control_movie_sampled_from_the_genuine_repaired_registered_support_torus.npz'


def weights(X,Y,sign):
    n=len(X);w=np.full(n,1./n);best=-np.inf;record=None
    for k in range(1800):
        x=X-w@X;y=Y-w@Y;U,v,V=np.linalg.svd((x*w[:,None]).T@y)
        M=U@np.diag([1.,1.,sign*np.sign(np.linalg.det(U@V))])@V
        loss=np.sum((x@M-y)**2,axis=1);av=w@loss
        if av>best:record=w.copy();best=av
        j=np.argmax(loss)
        if loss[j]-av<1.e-10:break
        a=2./(k+3.);w*=1.-a;w[j]+=a
    # Integer signed-support weights are only proposal data for the directed quaternion proof.
    m=np.rint(record*(1<<30)).astype(np.int64);i=np.flatnonzero(m)
    return dict(labels=i.tolist(),weights=m[i].tolist())


def raw_world(p):
    d=json.loads((p/old.OUT).read_text())
    if not d['finished'] or d['source']!=old.RUN or d['source_hash']!=old.HASH or CHOICE not in d['selected'] or max(d['geometry'][CHOICE])>=1:
        raise ValueError('incorrect returned focal repair')
    with np.load(p/old.PAR,allow_pickle=False) as z:
        if int(z['source'])!=old.RUN or int(z['physical_choice'])!=old.CHOICE or int(z['denominator'])!=old.DIV:raise ValueError('different localized physical jets')
        patch=z['patches'].copy();coef=z['controls'][CHOICE].copy()
    body,kn,k,C,_=old.key_fields(p);W=body.movie.W
    def phase(t):return old.src.old.Phase(body,t,(51,57))
    def pos(ph,q,t,B):
        X=ph.registered(q)[1][0]+B.jets(old.src.mod.model.op.interpolate(t,kn,C)/(4*old.src.DEN),[0])[:,0]
        for z,w in zip(patch,coef):
            if w and abs(t-z[2])<z[4]:X+=(int(w)/old.DIV)*old.bump(q,t,z,1)[:,0]
        return X
    return W,body.qmark,kn,k,patch,phase,pos


def collocate(X):
    def symbol(n):
        a=2*np.pi*np.arange(n)/n
        return (66+52*np.cos(a)+2*np.cos(2*a))/120.
    h=symbol(SH[0])[:,None]*symbol(SH[1])[None,:]
    v=np.fft.ifft2(np.fft.fft2(X.reshape(*SH,3),axes=(0,1))/h[:,:,None],axes=(0,1))
    if np.max(abs(v.imag))>1.e-10:raise ArithmeticError('inconsistent real cardinal reconstruction')
    z=np.rint(v.real*DEN)
    if np.max(abs(z))>=2**31:raise OverflowError('physical coefficients exceed int32')
    return z.astype(np.int32)


def at(K,ts,t):
    if t>=1:return K[-1].astype(float)/DEN
    i=max(0,int(np.searchsorted(ts,t,side='right')-1));v=(t-ts[i])/(ts[i+1]-ts[i]);u=v*v*(3-2*v)
    return ((1-u)*K[i]+u*K[i+1])/DEN


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=190
    W,marks,kn,k,patch,phase,pos=raw_world(p);Basis=certified.Basis
    q=np.stack(np.meshgrid(np.arange(SH[0])/SH[0],np.arange(SH[1])/SH[1],indexing='ij'),axis=-1).reshape(-1,2)
    times=np.unique(np.rint(TD*np.clip(np.r_[W.M.ts,kn,np.linspace(0.,1.,129),patch[:,2],
                    *[patch[:,2]+f*patch[:,4] for f in (-1.,-.5,.5,1.)]],0.,1.)).astype(np.int64))
    ts=times/TD;eval0=old.src.Basis(q,k);op=Basis(q,*SH,0)
    K=np.empty((len(ts),*SH,3),dtype=np.int32);D=dict(finished=False,source=RUN,sha256=HASH,choice=CHOICE,
        shape=SH,spatial_denominator=DEN,clock_denominator=TD,phase_count=len(ts),temporal_rule='smoothstep_between_dyadic_quintic_control_nets')
    def save():(o/OUT).write_text(json.dumps(D))
    save()
    for i in [0,len(ts)-1,*range(1,len(ts)-1)]:
        t=ts[i];raw=pos(phase(t),q,t,eval0);K[i]=collocate(raw)
        if i in (0,len(ts)-1) or i%70==0:
            err=np.max(abs(op.jets(K[i].astype(float)/DEN)[:,0]-raw))
            if err>3.e-9:raise ArithmeticError(('incorrect quintic phase shift',i,err))
    np.savez_compressed(o/PAR,source=RUN,sha256=HASH,choice=CHOICE,spatial_denominator=DEN,clock_denominator=TD,
                        clock=times,controls=K)
    certified.DEN=DEN;certified.prepare();hi=certified.diameter(K[0]);low,dl=certified.diameter_lower(K[0])
    labels=np.unique(np.vstack([marks%1.,W.q[::2],q[::3]]),axis=0)
    J=Basis(labels,*SH,0);X=J.jets(K[0].astype(float)/DEN)[:,0];Y=J.jets(K[-1].astype(float)/DEN)[:,0]
    ww=[weights(X,Y,sign) for sign in (1,-1)]
    ep=certified.endpoints(K[0],K[-1],labels,ww,hi);D.update(endpoint=ep,initial_lower=[low.numerator,low.denominator],
                      initial_diameter_labels=dl,weighted_marks=[dict(points=labels[z['labels']].tolist(),weights=z['weights']) for z in ww])
    print('reconstructed actual initial diameter and motion',float(low),float(hi),ep,flush=True);save()
    qg=old.src.mod.model.fit.points((71,73));b=Basis(qg,*SH,2);check=Basis(W.q,*SH,1)
    T=check.jets(K[0].astype(float)/DEN)[:,1:3];wh=old.measure(T)
    geom=[];metric=np.zeros((2,2));worst=[];bad=None
    # At a midcell the exact monotone blend is one half. Use a true initial diameter lower bound for exclusion.
    for i in range(len(ts)):
        for h in ([F(0),F(1,2)] if i+1<len(ts) else [F(0)]):
            j=min(i+1,len(ts)-1);C=((1-float(h))*K[i]+float(h)*K[j])/DEN;A=b.jets(C);r=float(hi/10)
            foc,sg,cov,n=old.focus(A,r);g=old.src.pair.geometry(*old.src.pair.surface(A),r)
            geom.append([i,float(h),float(foc.max()),*map(float,g)]);m=check.jets(C)[:,1:3]
            for k0,white in enumerate((W.W,wh)):metric[k0]=np.maximum(metric[k0],old.src.mod.model.core.spectrum(white@m))
            if foc.max()*float(low/hi)>1 and bad is None:
                ix=int(np.argmax(foc));T=A[ix,1:3];v=np.linalg.solve(T@T.T,cov[ix])
                if certified.certify_overload(K[i],K[j],h,qg[ix],v,low/10):
                    bad=dict(cell=i,blend=[h.numerator,h.denominator],point=qg[ix].tolist(),direction=v.tolist(),radius=[(low/10).numerator,(low/10).denominator])
            worst.append((max(g),i))
    a=np.asarray(geom);D.update(working_geometry=np.max(a[:,2:],axis=0).tolist(),two_metric_prices=metric.tolist(),directed_focal_exclusion=bad,
                        sampled_geometry_times=len(geom),contact_sites=len(qg),metric_sites=len(W.q));save()
    print('new dyadic movie metric and sampled exact jets',D['two_metric_prices'],D['working_geometry'],bad,flush=True)
    if not ep['valid'] or bad is not None:
        D.update(finished=True,entire_tube=False);save();return
    order=[]
    for _,i in sorted(worst,reverse=True):
        j=min(i,len(K)-2)
        if j not in order:order.append(j)
    cover.OUT=o;cover.DEN=DEN
    cover.prove(K,ep,order,int(os.environ['BOUR_SCIENCE_START'])+305*60,D,save)
    all_ok=len(D.get('certified_slabs',[]))==len(K)-1 and D.get('remaining_box_counts')==[0,0]
    D.update(finished=True,entire_tube=all_ok);save();print('new continuous physical quintic tube cover',len(K)-1,len(D.get('certified_slabs',[])),D.get('remaining_box_counts'),all_ok,flush=True)


if __name__=='__main__':main()
