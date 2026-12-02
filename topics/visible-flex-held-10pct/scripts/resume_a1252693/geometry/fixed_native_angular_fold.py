"""Continue a verified fixed-native annular residual homotopy with its genuine parameter as an additional unknown."""
import hashlib
import json
from pathlib import Path

import numpy as np
from annulus_bordered_homotopy import step
from annulus_lobatto import assemble


def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def write(p,obj):p.write_text(json.dumps(obj,indent=2,allow_nan=False)+'\n')


def solve(model,t,seed,base,partial,attempts,out,tol,source,max_steps,max_attempts,ds):
    n=len(t);m=model.M;assert seed.shape==(n,4*m+2) and 0<ds<=.03
    out.mkdir(parents=True,exist_ok=False)
    old=json.loads(attempts.read_bytes())
    successes=[v for v in old if v['success']]
    assert successes and not old[-1]['success']
    with np.load(partial) as z:
        tau=float(z['fraction']);x=np.c_[z['y'].T,z['dy'].T]
        assert x.shape==seed.shape and z['metric'].item()==source['metric'] and np.array_equal(t,z['x'])
    assert tau==successes[-1]['fraction'] and old[-1]['fraction']>tau and 0<tau<1
    base_flat=np.asarray(base).ravel();B=base_flat.reshape(x.shape)
    def residual(v,s):
        F,D=assemble(model,t,v,1.)
        return F-(1-s)*base_flat,D
    start,D=residual(x,tau);raw=float(np.max(abs(start)))
    assert D>0 and raw<tol and successes[-1]['homotopy_residual'][-1]<tol
    source.update(checkpoint=digest(partial),attempts=digest(attempts),starting_tau=tau,
                  original_rows=int(base_flat.size),replayed_offset_residual=raw,starting_domain=D,
                  base_F_sha256=hashlib.sha256(np.ascontiguousarray(base_flat,dtype='<f8').tobytes()).hexdigest())
    write(out/'source.json',source)
    mass=np.r_[np.diff(t)[0]/2,(t[2:]-t[:-2])/2,np.diff(t)[-1]/2]/(t[-1]-t[0])
    freq=2.*np.arange(1,m+1)
    weight=mass[:,None]*np.r_[freq**4,1.,freq**2,freq**2,1.,np.ones(m)][None,:]
    assert weight.shape==x.shape and np.all(weight>0)
    def length(y,dt):return float(np.sqrt(np.sum(weight*y*y)+dt*dt))
    def trial_state(y,s,covec,tau_weight,px,pt):
        eq,dom=residual(y,s);ph=float(np.sum(covec*(y-px))+tau_weight*(s-pt))
        return eq,dom,ph
    def unit_guess(y):
        trace=[];zero=np.zeros_like(y);yy=y.copy()
        for _ in range(11):
            eq,dom=residual(yy,1.);norm=float(np.max(abs(eq)));trace.append(norm)
            if dom>0 and norm<tol:return yy,trace
            direction,dt,guard=step(model,t,yy,1.,B,zero,1.,0.)
            assert abs(dt)<1e-8
            merit=eq@eq
            for back in range(13):
                z=yy-2.**(-back)*direction;rr,dd=residual(z,1.)
                if dd>0 and rr@rr<merit:yy=z;break
            else:break
        return None,trace
    tangent,tt,info=step(model,t,x,tau,B)
    nn=length(tangent,tt);assert nn>0
    sign=1. if tt>=0 else -1.;tangent*=sign/nn;tt*=sign/nn
    write(out/'initial-tangent.json',dict(original_augmented_recheck=info,dtau_ds=tt,weighted_norm=length(tangent,tt)))
    hist=[];passed=0
    for j in range(max_attempts):
        px=x+ds*tangent;pt=tau+ds*tt;y=px.copy();s=pt;cov=weight*tangent
        rows=[];accepted=False;failure=None
        try:
            for it in range(11):
                eq,dom,ph=trial_state(y,s,cov,tt,px,pt)
                norm=float(np.max(abs(eq)));rows.append(dict(original_offset_rows=norm,phase=abs(ph),domain=dom))
                if dom>0 and max(norm,abs(ph))<tol:accepted=True;break
                if it==10:break
                dy,dt,check=step(model,t,y,s,B,cov,tt,ph)
                rows[-1]['augmented_linear']=check;merit=eq@eq+ph*ph
                for back in range(13):
                    scale=2.**(-back);z=y-scale*dy;st=s-scale*dt
                    rr,D,p=trial_state(z,st,cov,tt,px,pt)
                    if D>0 and rr@rr+p*p<(1-1e-5*scale)*merit:y,s=z,st;break
                else:break
        except (ArithmeticError,np.linalg.LinAlgError,FloatingPointError) as exc:failure=str(exc)
        item=dict(attempt=j,from_tau=tau,arclength=ds,predictor_dtau_ds=tt,predicted=pt,tau=float(s),accepted=accepted,rows=rows,failure=failure)
        hist.append(item);write(out/'arc-history.json',hist)
        if not accepted:
            ds*=.5
            if ds<2e-7:break
            continue
        dx=y-x;dt=s-tau;nn=length(dx,dt)
        assert nn>0
        last=x;last_tau=tau;x=y;tau=float(s);tangent=dx/nn;tt=dt/nn;passed+=1
        np.savez_compressed(out/'latest-arc.npz',x=t,state=x,tau=tau,tangent=tangent,dtau=tt,step=passed,
                            metric=source['metric'],field=source['field'],native_cut=source['native_cut'])
        if (last_tau-1)*(tau-1)<=0 or abs(tau-1)<.003:
            guess=last+((1-last_tau)/dt)*dx if dt and (last_tau-1)*(tau-1)<=0 else x
            unit,log=unit_guess(guess);item['unit_original_rows']=log;write(out/'arc-history.json',hist)
            if unit is not None:return unit
        if tau<0 and tt<0:break
        if passed>=max_steps:break
        if len(rows)<=4:ds=min(.045,ds*1.4)
        elif len(rows)>=7:ds*=.65
    raise ArithmeticError('The verified extended curve has not returned a unit original solution within this branch budget')
