"""An actual reference variation, from the preceding velocity coefficients, with finite curvature and ordered-ball tests."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import lsmr
from scipy.spatial import cKDTree
import fitwhole as fit
import transport as tr
import vel
import body

def solve(X,N,part,warm,spacing,work,hist,out):
    W=X[work];F=tr.frame(N[work]);d=fit.Design(W,F,spacing);s=tr.active(W,.04,1.10);J=vel.velocity(s)[1]@F
    def fields(C):
        p=F+d.differential(C[0]);q=J+d.differential(C[1]);e=vel.strain(p,q);value=vel.peak(vel.white(e,p))
        return p,q,e,value
    C=warm.copy()
    for i in range(14):
        p,q,e,pr=fields(C);w=np.tile(np.minimum(3.2,.6+np.sqrt(pr+.03)*.53),3)
        who=i%2 # actual shape half-step first, then a separate full velocity solve
        j=fit.rows(d.blocks,q if who==0 else p).multiply(w[:,None]).tocsr()
        rw=vel.flat(e)*w;col=1/np.sqrt(np.asarray(j.power(2).sum(axis=0)).ravel()+1.2)
        rr=lsmr(j@diags(col),-rw,damp=(.32 if who==0 else .085),maxiter=190,atol=8.e-7,btol=8.e-7)
        dc=(rr[0]*col).reshape(C.shape[1:]);dx=d.vector(dc)
        factor=min(1.,(.008 if who==0 else 2.4)/max(1.e-9,fit.norm(dx).max()))
        # Initial-reference changes stay close to every original sampled tangent, not just to the marked positions.
        if who==0:factor=min(factor,.027/np.maximum(1.e-8,np.linalg.norm(d.differential(dc),axis=(1,2)).max()))
        old=float(np.mean(rw*rw));best=None
        for k in range(12):
            amp=factor*.5**k;T=C.copy();T[who]+=amp*dc
            if fit.norm(d.vector(T[0])).max()>.035:continue
            pp,qq,ee,px=fields(T);val=np.mean((vel.flat(ee)*w)**2)
            if val<old-1.e-12 and np.linalg.det(fit.gram(pp)).min()>.5:best=(T,val,amp,px);break
        if best is None:
            hist.append(dict(step=i,kind=who,accepted=False));continue
        C,val,amp,px=best
        row=dict(step=i,kind=who,accepted=True,alpha=float(amp),res_before=old,res_after=float(val),
                  worst=float(px.max()),q90=float(np.quantile(px,.9)),shape_move=float(fit.norm(d.vector(C[0])).max()))
        hist.append(row);np.savez_compressed(out/f'real-shape-and-velocity-step-{i:02}.npz',C=C)
        print('REAL_RELEASED_REFERENCE_STEP',json.dumps(row,separators=(',',':')),flush=True)
    return C
def world(x,t,C,spacing):
    st=tr.active(x,.04,1.1);D=fit.Design(x,fit.identity(x),spacing)
    Y,M=tr.transform(st,1.-.98*t,.2,True)
    return Y+D.vector(C[0]+t*C[1]),M+D.differential(C[0]+t*C[1])
def curvature(x,fr,n0,h0,t,C,spacing,step):
    y,m=world(x,t,C,spacing);p=m@fr;N=np.cross(p[:,:,0],p[:,:,1]);N/=fit.norm(N)[:,None]
    T=np.einsum('ni,nij,nj->n',N,m,n0)[:,None,None]*(fr.transpose(0,2,1)@h0@fr)
    for i in (0,1):
        v=fr[:,:,i];mp=world(x+step*v,t,C,spacing)[1];mm=world(x-step*v,t,C,spacing)[1]
        v2=(mp-mm)@fr/(2*step);T[:,i,:]+=np.einsum('ni,nij->nj',N,v2)
    T=(T+T.transpose(0,2,1))/2;return np.linalg.eigvalsh(vel.white(T,p))
def run(foot,original,prior,part,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True);part=int(part)
    src=np.load(original);old=np.load(prior);z=np.fromfile(foot,dtype='<f8').reshape(-1,24)
    X=z[:,:3].copy();N=z[:,3:6].copy();F=tr.frame(N);W=z[:,14:23].reshape(-1,3,3);T=src['faces']
    assert len(X)==len(old['X']) and len(X)==len(src['X'])
    spacing=float(old['spacing']);C=old['C'].copy();work=old['work']
    ex=np.flatnonzero((X[:,0]>=-.02)&(X[:,2]>=body.HEIGHT-.02))
    ex=ex[np.argsort(old['corrected_strain'][ex])[::-1]];_,ii=np.unique(np.floor(X[ex]/.073),axis=0,return_index=True)
    work=np.unique(np.r_[work,ex[np.sort(ii)[:700]]]);hist=[]
    if part:C=solve(X,N,part,C,spacing,work,hist,out)
    # part 0 is a transfer/read on new exact-locus feet; no separate velocity solve is repeated.
    ts=[0.,1e-5,1e-4,1e-3,.006,.018];frames={};der=[]
    for j in range(0,len(X),2600):
        x=X[j:j+2600];fr=F[j:j+2600];d=fit.Design(x,fit.identity(x),spacing);v,m=vel.velocity(tr.active(x,.04,1.1))
        p=fr+d.differential(C[0])@fr;q=(m+d.differential(C[1]))@fr;der.append(vel.peak(vel.white(vel.strain(p,q),p)))
        for t in ts:
            st=tr.active(x,.04,1.1);y,g=tr.transform(st,1.-.98*t,.2,True);c=C[0]+t*C[1]
            frames.setdefault(t,[]).append((y+d.vector(c),g+d.differential(c)))
    cut=fit.workmask(X,.27);ordT=np.argsort(np.hstack(der))[::-1][:160];cut=np.unique(np.r_[cut,ordT])
    y0=np.vstack([q[0] for q in frames[0.]]);p0=np.concatenate([q[1] for q in frames[0.]])@F;receipts=[]
    for i,t in enumerate(ts):
        y=np.vstack([q[0] for q in frames[t]]);m=np.concatenate([q[1] for q in frames[t]]);p=m@F
        n=np.cross(p[:,:,0],p[:,:,1]);n/=fit.norm(n)[:,None];err=fit.price(p,p0)
        k=curvature(X[cut],F[cut],N[cut],W[cut],t,C,spacing,8e-6)
        report=dict(t=t,metric_peak=float(err.max()),normalized=None if not t else float(err.max()/t),
          jac=float(np.linalg.det(m).min()),two_balls=fit.pair_stats(y,n,.97402),
          true_mixed_principal_range=[float(k.min()),float(k.max())],
          max_displacement=float(fit.norm(y-y0).max()),area=float(tr.areas(y,T).sum()))
        receipts.append(report);np.savez_compressed(out/f'changed-body-small-step-{i}.npz',X=y,N=n,G=fit.gram(p),curvature=k,error=err)
    der=np.hstack(der);r=dict(mode=part,base_geometry_vertex_count=len(X),controls=int(C.size),
       width=spacing,fitting_count=len(work),curvature_count=len(cut),source_gap=float(z[:,10].max()),
       max_original_normal_correction=float(fit.norm(N-src['N']).max()),source_zero=float(abs(z[:,11]).max()),
       source_foot_shift=float(fit.norm(X-src['X']).max()),accepted=hist,
       finite_initial_shape_move=float(fit.norm(y0-X).max()),initial_strain=np.quantile(der,[.5,.9,.99,1]).tolist(),
       small_real_frames=receipts)
    np.savez_compressed(out/'final-initial-reference-and-velocity-coefficients.npz',C=C,spacing=spacing,
          original_X=X,original_N=N,faces=T,weights=work,curvature_ids=cut,initial_II=W,spectrum=der)
    (out/'true-shape-and-initial-velocity.json').write_text(json.dumps(r,separators=(',',':')))
    print('CORRECTED_POWER_FEET_VELOCITY',json.dumps({k:v for k,v in r.items() if k!='accepted'},
        separators=(',',':')),flush=True)
if __name__=='__main__':run(*sys.argv[1:])
