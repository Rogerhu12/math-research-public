"""Return the unchanged true annulus with exact nodal elimination, using the paid high-order partial."""
import hashlib,json
from pathlib import Path
import numpy as np
from annulus_lobatto import assemble
from fixed_native_reduced_annulus import system,step


def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def word(z):return hashlib.sha256(np.ascontiguousarray(z,dtype='<f8').tobytes()).hexdigest()
def write(p,v):p.write_text(json.dumps(v,indent=2,allow_nan=False)+'\n')


def solve(model,t,seed,base,partial,attempts,out,tol,source,max_steps,max_attempts,ds):
    n=len(t);m=model.M;k=2*m+1;assert seed.shape==(n,2*k) and 0<ds<=.03
    B=np.asarray(base).reshape(n,2*k);zero=np.zeros_like(B)
    h=np.diff(t);mass=np.r_[h[0],h[1:]+h[:-1],h[-1]]/(2*(t[-1]-t[0]))
    f=2.*np.arange(1,m+1);w=mass[:,None]*np.r_[f**4,1.,f**2,f**2,1.,np.ones(m)][None,:]
    out.mkdir(parents=True,exist_ok=False)
    with np.load(partial) as z:
        previous_tau=float(z['fraction']);y=z['y'].T.copy();v=z['dy'].T.copy()
        assert z['metric'].item()==source['metric'] and np.array_equal(t,z['x'])
    past=json.loads(attempts.read_bytes());last=[v for v in past if v['success']][-1]
    assert 0<previous_tau<1 and last['fraction']==previous_tau and not past[-1]['success']
    old,D=assemble(model,t,np.c_[y,v],1.);offset=old-(1-previous_tau)*B.ravel()
    assert np.max(abs(offset))<tol and D>0
    V,red,D,rn=system(model,t,y,previous_tau,B);assert D>0 and max(np.max(abs(red)),rn)<tol
    source.update(original_rows=B.size,reduced_rows=n*k,paid_checkpoint=sha(partial),paid_attempts=sha(attempts),
                  paid_fraction=previous_tau,original_seed_residual_sha256=word(B),paid_original_offset_replay=float(np.max(abs(offset))),
                  graph_original_node_replay=rn,reduced_replayed_offset=float(np.max(abs(red))),paid_V_change=float(np.max(abs(V-v))))
    write(out/'source.json',source)
    def length(x,dt):return float(np.sqrt(np.sum(w*x*x)+dt*dt))
    def save(path,yy,vv,tau,kind):
        np.savez_compressed(path,x=t,y=yy.T,dy=vv.T,tau=tau,metric=source['metric'],native_cut=source['native_cut'],kind=kind)
    def original(yy,vv):
        full=np.c_[yy,vv];rr,d=assemble(model,t,full,1.)
        if d<=0 or float(np.max(abs(rr)))>=tol:raise ArithmeticError('Fresh all-row unit return failed')
        return full
    def evaluate(yy,s,load,phase=None,ts=0.,xp=None,sp=0.):
        vv,r,dd,nn=system(model,t,yy,s,load)
        ph=0. if phase is None else float(np.sum(phase*(np.c_[yy,vv]-xp))+ts*(s-sp))
        return vv,r,dd,nn,ph
    def correction(yy,s,load,tag,predictor=None,phase=None,ts=1.,sp=1.):
        hist=[];vv,r,dom,node,ph=evaluate(yy,s,load,phase,ts,predictor,sp)
        for it in range(12):
            val=float(np.max(abs(r)))
            hist.append(dict(retained_original=val,node_reinsertion=node,phase=abs(ph),D=dom))
            if dom>0 and max(val,node,abs(ph))<tol:return yy,vv,s,hist,True
            if it==11:break
            # With fixed tau the phase is the single equation dt=0.
            try:dx,dt,diag=step(model,t,yy,vv,s,load,zero if phase is None else phase,ts,ph)
            except (ArithmeticError,np.linalg.LinAlgError,FloatingPointError) as exc:
                hist[-1]['linear_failure']=str(exc);break
            hist[-1]['original_linear']=diag
            if phase is None and abs(dt)>3e-9:raise ArithmeticError('Fixed unit parameter moved in Newton')
            merit=float(np.sum(r*r)+ph*ph)
            for back in range(15):
                amp=2.**-back;zy=yy-amp*dx[:,:k];zs=s if phase is None else s-amp*dt
                try:zv,zr,zd,zn,zph=evaluate(zy,zs,load,phase,ts,predictor,sp)
                except (ArithmeticError,np.linalg.LinAlgError,FloatingPointError):continue
                if zd>0 and float(np.sum(zr*zr)+zph*zph)<(1-1e-5*amp)*merit:
                    yy,s,vv,r,dom,node,ph=zy,zs,zv,zr,zd,zn,zph;hist[-1]['damping']=amp;break
            else:break
            write(out/(tag+'-newton.json'),hist)
        return yy,vv,s,hist,False

    # Try the actual unforced graph first. No homotopy load remains at any node.
    yy,vv,_,hist,done=correction(y.copy(),1.,zero,'direct-unit')
    write(out/'direct-unit-newton.json',hist);save(out/'last-unforced-iterate.npz',yy,vv,1.,'unit Newton trial')
    if done:return original(yy,vv)
    # An independent source path uses only the retained midpoint/BC defect of
    # this graph state. It preserves exactly physical nodal equations throughout.
    v0,r0,dd,nn=system(model,t,yy,1.,zero);assert dd>0 and nn<tol
    load=np.zeros_like(B);load[:,k:]=r0
    y=yy.copy();tau=0.;v,r,dd,nn=system(model,t,y,0.,load)
    assert np.max(abs(r))<tol and nn<tol
    current=np.c_[y,v]
    np.savez_compressed(out/'retained-source.npz',x=t,state=current,original_residual_offset=load,
                        metric=source['metric'],native_cut=source['native_cut'],parent_partial_sha=sha(partial))
    write(out/'retained-source.json',dict(source_sha256=word(load),source_file=sha(out/'retained-source.npz'),
          original_node_source=float(np.max(abs(load[:,:k]))),midpoint_and_boundary_source=float(np.max(abs(r0))),
          original_unit_direct_steps=len(hist),start_domain=dd,full_original_endpoint='unit means load coefficient zero'))
    tangent,tt,info=step(model,t,y,v,tau,load)
    scale=length(tangent,tt);sign=1. if tt>=0 else -1.;tangent*=sign/scale;tt*=sign/scale
    write(out/'initial-graph-tangent.json',dict(dtau_ds=tt,original_linear=info))
    follow=[];count=0
    for j in range(max_attempts):
        px=current+ds*tangent;ps=tau+ds*tt;cov=w*tangent
        try:
            cy,cv,cs,trace,ok=correction(px[:,:k],ps,load,'arc-latest',px,cov,tt,ps)
            err=None
        except (ArithmeticError,np.linalg.LinAlgError,FloatingPointError) as exc:cy=cv=None;cs=ps;trace=[];ok=False;err=str(exc)
        item=dict(attempt=j,from_tau=tau,pred_tau=ps,tau=cs,arclength=ds,accepted=ok,rows=trace,failure=err)
        follow.append(item);write(out/'graph-arc-history.json',follow)
        if not ok:
            ds*=.5
            if ds<2e-7:break
            continue
        nxt=np.c_[cy,cv];delta=nxt-current;dt=cs-tau;scale=length(delta,dt)
        assert scale>0
        if (tau-1)*(cs-1)<=0 or abs(cs-1)<.003:
            guess=cy if not dt or (tau-1)*(cs-1)>0 else y+(1-tau)/dt*(cy-y)
            uy,uv,_,log,ok2=correction(guess,1.,zero,'crossing-unit')
            item['unit_root_replay']=log;write(out/'graph-arc-history.json',follow)
            if ok2:return original(uy,uv)
        y,v,tau,current=cy,cv,cs,nxt;tangent=delta/scale;tt=dt/scale;count+=1
        save(out/'latest-graph-arc.npz',y,v,tau,'unforced nodes and retained-source continuation')
        if count>=max_steps or (tau<0 and tt<0):break
        if len(trace)<=4:ds=min(.045,ds*1.4)
        elif len(trace)>=7:ds*=.65
    raise ArithmeticError('No verified unit annulus before the exact-node branch budget')
