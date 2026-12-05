"""Hard end-pose restoration and a constrained second-form update on one new thick initial sphere."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve
from scipy.spatial.transform import Rotation
import r939_fit_the_two_true_boundary_poses_and_three_relative_second_forms_on_the_free_annulus_between_the_new_fejer_shoulders_and_the_spinning_caps as b

H=1/512
GAMMA=1/32


def warp(W):
    z=W[0,...,2];v=np.abs(z)-.01;t=np.clip(v/H,0.,1.)
    f=GAMMA*H**3*t**3*(1-t)**3
    df=GAMMA*H**2*3*t**2*(1-t)**2*(1-2*t)*np.sign(z)
    dd=GAMMA*H*6*t*(1-t)*(1-5*t+5*t*t)
    Z=W.copy();X=W[0,...,:2]
    Z[0,...,:2]=(1+f)[...,None]*X
    for i in (1,2):
        Z[i,...,:2]=(1+f)[...,None]*W[i,...,:2]+(df*W[i,...,2])[...,None]*X
    for k,i,j in ((3,1,1),(4,1,2),(5,2,2)):
        p=W[i,...,2];q=W[j,...,2]
        Z[k,...,:2]=(1+f)[...,None]*W[k,...,:2]+(df*p)[...,None]*W[j,...,:2]+(df*q)[...,None]*W[i,...,:2]+(dd*p*q+df*W[k,...,2])[...,None]*X
    return Z


def ends(S,V,jac):
    Hf,_=S.forms(V);R,Y,dR,dY=S.integrate(Hf,jac);Q=b.trans(S.Rout)@R[-1]
    angle=Rotation.from_matrix(Q).as_rotvec()
    errs=np.concatenate((Y[-1]-S.bound[0,-1],angle),axis=1)
    if not jac:return errs
    J=np.concatenate((dY[-1],np.linalg.solve(b.right_jac(angle),dR[-1])),axis=1)
    return errs,J


def endpoint_summary(S,V):
    e,J=ends(S,V,True);r=np.linalg.norm(e,axis=1);j=int(r.argmax())
    sv=np.linalg.svd(J,compute_uv=False)
    return dict(max=float(r.max()),rms=float(np.sqrt(np.mean(r*r))),u=float(S.u[j]),
                position=float(np.linalg.norm(e[:,:3],axis=1).max()),angle=float(np.linalg.norm(e[:,3:],axis=1).max()),
                smallest_singular=float(sv.min()),weak_angles=S.u[sv[:,-1]<1e-6].tolist(),frame_cut_distance=float(np.pi-np.linalg.norm(e[:,3:],axis=1).max()))


def project(S,V,iterations,tol,damp=1e-4):
    x=V.copy();n=len(V);active=np.ones(n,dtype=bool);damping=np.full(n,damp)
    trace=[]
    for it in range(iterations):
        err,J=ends(S,x,True);score=np.linalg.norm(err,axis=1);active&=score>tol
        trace.append([float(score.max()),float(np.sqrt(np.mean(score**2))),int(active.sum())])
        if not active.any():break
        g=J@b.trans(J);delta=-b.mv(b.trans(J),np.linalg.solve(g+damping[:,None,None]*np.eye(6),err[...,None])[...,0])
        delta*=np.minimum(1.,4.5/np.maximum(np.max(abs(delta),axis=1),1e-20))[:,None];delta[~active]=0.
        best=score.copy();y=x.copy();chosen=np.zeros(n)
        for t in (1.,.5,.20,.08):
            trial=x+t*delta;q=np.linalg.norm(ends(S,trial,False),axis=1)
            good=(q<best-1.e-14)&active
            y[good]=trial[good];best[good]=q[good];chosen[good]=t
            if np.all(~active|(best<.65*score)):break
        damping=np.where(chosen>0,np.maximum(1e-14,damping*np.where(chosen>.4,.35,.9)),np.minimum(1e4,damping*8))
        active&=(chosen>0)|(damping<100)
        x=y
    return x,trace


def constrained(S,V,sc,steps,limit):
    trace=[];lm=3.e-4
    for it in range(steps):
        r,J,stats=b.model(S,V,sc,True);obj=r@r;err,E=ends(S,V,True)
        L,s,VT=np.linalg.svd(E,full_matrices=True)
        if s.min()<1.e-9:break
        N=b.trans(VT[:,6:]);B=sparse.block_diag(list(N),format='csr')
        part=-b.mv(b.trans(VT[:,:6]),b.mv(b.trans(L),err)/s)
        Q=J@B;w=r+J@part.ravel();K=(Q.T@Q).tocsc();D=np.maximum(K.diagonal(),.025)
        coef=spsolve(K+sparse.diags(lm*D),-Q.T@w)
        d=part.ravel()+B@coef;d=d.reshape(V.shape)
        d*=min(1.,1.9/max(np.max(abs(d)),1e-15))
        best=None
        for amp in (1.,.55,.27,.12,.05):
            prop,rest=project(S,V+amp*d,10,limit/3,1e-8)
            er=np.max(np.linalg.norm(ends(S,prop,False),axis=1))
            if er>limit:continue
            rr=b.model(S,prop,sc,False)[0];zz=rr@rr
            if zz<obj-1.e-10:best=(prop,amp,zz,er,len(rest));break
        trace.append(dict(iteration=it,objective=float(obj),accepted=None if best is None else [float(v) for v in best[1:]],state=stats))
        if best is None:
            lm*=6
            if lm>.04:break
        else:
            V=best[0];lm=max(1e-6,lm*.6)
    return V,trace


def real(x,u,W,wa,op,S,controls,c):
    ref=warp(W);xa=S.x[0];xx=x[1]
    low_end=xa+min(.022,-xa*.75);low_start=xa+min(.002,-xa*.08)
    high_start=.965;high_end=.9995
    Y=np.empty_like(W);inside=(x>=xa)&(x<=1.)
    D=b.correction(S.x,S.u,controls,x[inside],u);Y[:,inside]=ref[:,inside]+D
    lower=x<=low_end;donor=W[:,lower].copy();keep=x[lower]>=xx-1e-13
    donor[:,keep]+=op.shoulder(x[lower][keep],u,wa);donor[:,~keep]+=wa[:,None];donor=warp(donor)
    Y[:,x<xa]=donor[:,x[lower]<xa]
    hit=lower&inside;Y[:,hit]=b.blended(donor[:,x[lower]>=xa],Y[:,hit],x[hit],low_start,low_end)
    high=x>=high_start;cap=warp(W[:,high]+b.cap_delta(x[high],u,op.t,c))
    Y[:,x>1]=cap[:,x[high]>1]
    hit=high&inside;Y[:,hit]=b.blended(Y[:,hit],cap[:,x[high]<=1.],x[hit],high_start,high_end)
    return ref,Y


def main(a,c):
    start=time.perf_counter();out=dict(status='computing',frames=[],selected_hardware=c['physical_pose'],new_reference='compact native correction gamma=1/32 H=1/512')
    def save():
        out['seconds']=time.perf_counter()-start;(a.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')
    save()
    for t0 in c['bvp']['times']:
        t=float(t0);op=b.Openings(a,t,c);x,u,W,wa=b.load_geometry(a,'work',t);lo=1+c['bvp']['ring']
        rad=np.arange(lo,np.flatnonzero(x==1.)[0]+1);us=np.arange(0,len(u),c['bvp']['angular_stride'])
        raw=W[:,rad][:,:,us];bound=warp(op.rim(x[rad],u[us],raw,wa[:,us]));S=b.Trial(x[rad],u[us],warp(raw),bound,c['bvp']['radial_free'])
        with np.load(a.input/'prior'/c['prior_controls'][str(t)]['name']) as h:
            assert np.array_equal(S.x,h['x']) and np.array_equal(S.u,h['u']);V=h['V'].copy()
        orig=endpoint_summary(S,V);frame=dict(t=t,original=orig,stage=[]);out['frames'].append(frame);save()
        # The initial guess satisfies the original soft problem. Correct all six
        # end equations of each material meridian on the actual new reference.
        V,his=project(S,V,100,1.5e-8,2e-4);frame['restoration']=his;save()
        sc=dict(c['bvp']['stages'][-1]);sc['end']=0.
        def measure(tag,V,tr):
            controls,R=b.field_controls(S,V);stage=dict(tag=tag,pose=endpoint_summary(S,V),trace=tr,fields=[])
            stage['true_controls']=b.save_npz(a.out/f'new-metric-end-constrained-{t}-{tag}.npz',V=V,x=S.x,u=S.u,net=controls,rotations=R,forms=S.forms(V)[0])
            for name in ('work','held'):
                xv,uv,src,wd=b.load_geometry(a,name,t);ref,Y=real(xv,uv,src,wd,op,S,controls,c)
                disagreement=b.radial_disagreement(S,controls,R,xv,uv,ref,Y);prior=b.metrics(ref,Y,xv,uv)
                if t==1.:Y=b.disk.reading.compression(Y.reshape(6,-1,3),1.36,1.42).reshape(src.shape)
                stats=b.metrics(ref,Y,xv,uv);i,j=np.unravel_index(stats['worst_bend_point'],src.shape[1:3])
                stage['fields'].append(dict(layout=name,actual=stats,raw=prior,radial=disagreement,
                    worst_bend=[float(xv[i]),float(uv[j])],file=b.save_npz(a.out/f'new-speeds-{t}-{tag}-{name}.npz',x=xv,u=uv,W=Y)))
            frame['stage'].append(stage);save()
        measure('end-restored',V,[])
        if endpoint_summary(S,V)['max']<3e-6:
            V,tr=constrained(S,V,sc,15,3e-6);measure('in-end-kernel',V,tr)
    out['status']='complete';save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('input','out','config'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
