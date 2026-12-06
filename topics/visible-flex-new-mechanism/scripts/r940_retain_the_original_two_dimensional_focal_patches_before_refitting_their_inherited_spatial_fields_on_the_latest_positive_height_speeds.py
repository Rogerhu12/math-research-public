"""Resolve and refit independently supported inherited curvature fields on two genuine two-dimensional spindle neighborhoods."""
from pathlib import Path
import json,sys,time
import numpy as np
from scipy.optimize import minimize
from scipy.special import logsumexp
import r940_recover_the_whole_positive_speed_spindle_with_two_area_constrained_spline_speeds_at_the_corrected_middle_material_times as physical
core=physical.initial.axial.parent


def layer(W,fields,coeff):
    X=W[0];out=W.copy()
    for field,c in zip(fields,coeff):
        if not c:continue
        radius=max(field.r,getattr(field,'rz',field.r))
        use=np.flatnonzero(np.sum((X-field.C)**2,axis=1)<radius**2*(1+2e-14))
        if not len(use):continue
        f,g,H=field.read(X[use])
        d=W[1:3, use];delta=np.empty((6,len(use)))
        delta[0]=f;delta[1:3]=np.einsum('ain,in->ai',d,g)
        for k,(i,j) in enumerate(((0,0),(0,1),(1,1)),3):
            delta[k]=np.einsum('in,in->i',g,W[k,use])+np.einsum('ni,nij,nj->n',d[i],H,d[j])
        out[:,use]+=c*delta[:,:,None]*field.e
    return out


def height(W,M,t):
    v,b,d=M.law(t,W[0,:,2]);out=W.copy();out[0,:,2]+=d;out[1:3,:,2]*=v
    for k,i,j in ((3,1,1),(4,1,2),(5,2,2)):
        out[k,:,2]=v*W[k,:,2]+b*W[i,:,2]*W[j,:,2]
    return out


def geometry(W,N0):
    T=W[1:3].transpose(1,0,2);G=T@T.transpose(0,2,1)
    N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    orientation=np.einsum('ni,ni->n',N,N0)
    if np.min(abs(orientation))<.50:raise ArithmeticError("A trial lost its consistently oriented surface normal")
    N*=np.sign(orientation)[:,None];b=-np.einsum('kni,ni->kn',W[3:],N)
    II=np.stack((b[0],b[1],b[1],b[2]),axis=-1).reshape(-1,2,2)
    inv=np.linalg.inv(np.linalg.cholesky(G));K=np.linalg.eigvalsh(inv@II@inv.transpose(0,2,1))
    return K,N


def scales(stages,X,active):
    columns=[];masks=[];trace=[]
    for s,(fs,owner,co) in enumerate(stages):
        groups=[]
        for group in np.unique(owner):
            ids=owner==group;f=fs[np.flatnonzero(ids)[0]]
            distance=np.sum((X-f.C)**2,axis=1)
            if np.any(co[ids]) and np.any(distance[active]<max(f.r,getattr(f,'rz',f.r))**2):
                columns.append((s,int(group)));groups.append((len(columns)-1,ids))
        masks.append(groups);X=layer(np.stack([X]+[np.zeros_like(X)]*5),fs,co)[0]
    return columns,masks


def replay(W,stages,masks,m,M,t,trace=False):
    out=W;frames=[]
    for (fs,_,c),g in zip(stages,masks):
        v=c.copy()
        for k,mask in g:v[mask]*=m[k]
        out=layer(out,fs,v)
        if trace:frames.append(out)
    return height(out,M,t),frames


def local_grid(arc,idx):
    q=arc['coordinate'][idx];T=arc['W'][1:3,idx]
    axes=np.linalg.inv(np.linalg.cholesky(T@T.T))
    uv=[];layout=[]
    for k,(radius,n,m,offset) in enumerate(((.018,27,25,.23),(.046,31,29,.47),(.105,31,29,.19),(.071,37,33,.61))):
        a=(np.arange(n)+offset)/n*2-1;b=(np.arange(m)+1-offset)/m*2-1
        points=np.stack(np.meshgrid(a,b,indexing='ij'),axis=-1).reshape(-1,2)
        points=q+(points*radius)@axes
        points=points[(points[:,0]>0)&(points[:,0]<1)]
        uv.append(points);layout.extend([k]*len(points))
    return np.vstack(uv),np.array(layout)


def slopes(W,N,M,t,stages,masks,columns,z,out,j):
    K=geometry(replay(W,stages,masks,z,M,t)[0],N)[0]
    jac=[]
    for k in range(len(z)):
        zz=z.copy();zz[k]-=1e-4
        new=replay(W,stages,masks,zz,M,t)[0]
        jac.append((K-geometry(new,N)[0])/1e-4)
    jac=np.stack(jac,axis=-1)
    rows=np.concatenate([jac.reshape(-1,len(z)),-jac.reshape(-1,len(z))])
    base=np.r_[K.ravel(),-K.ravel()]
    # Shift to the previous physical peak, so that tiny active derivatives do not
    # enter the epigraph as nearly parallel constraints with large constant terms.
    shift=float(base.max());base=base-shift
    bounds=[(-min(.80,x),min(.80,1.-x)) for x in z]
    def obj(d):
        val=base+rows@d;sharp=110.
        normalization=logsumexp(sharp*val)
        weights=np.exp(sharp*val-normalization)
        return normalization/sharp+1e-6*(d@d),weights@rows+2e-6*d
    result=minimize(obj,np.zeros(len(z)),method='L-BFGS-B',jac=True,bounds=bounds,
                    options=dict(maxiter=180,ftol=2e-14,gtol=2e-10,maxls=32))
    candidates=[result.x,np.zeros(len(z)),-np.minimum(z,.8),-.36*np.minimum(z,.8)]
    # Exact projected linear modes also test individual source groups. No nonzero
    # proposal passes without measuring the full nonlinear curvature on the entire patch.
    eye=np.eye(len(z))
    candidates.extend(-np.minimum(z,.8)*v for v in eye)
    cost=lambda d:float(np.max(base+rows@d))
    delta=min(candidates,key=cost)
    return np.clip(z+delta,0.,1.),float(shift+cost(delta))



def main(cfg,src,out):
    start=time.perf_counter();pc=json.loads((Path(__file__).resolve().parents[1]/cfg['parent_path']).read_text())
    M=physical.Movie(pc,src);results=[]
    for j in (3,8):
        t=M.ts[j];target=M.parent.parent if j==3 else M.parent
        live=target.weights(t)
        arc=np.load(src/cfg['arcs'][str(j)]);pk=int(np.argmax(abs(arc['K']).max(axis=1)))
        uv,labels=local_grid(arc,pk)
        F=target.parent.eval(t,uv[:,0],uv[:,1]%(2*np.pi),True)
        W=core.pack(F);N=F['N']
        # Retain the old exact sample points and their actual incoming fields without recomputing them.
        with np.load(src/f'actual-new-arc-complete-stage-traces-{j}.npz') as hist:
            stages=list(hist['names']);name=type(target).__module__+'.'+type(target).__name__
            i=stages.index(name)
            W=np.concatenate((W,hist['W'][i-1]),axis=1);N=np.concatenate((N,hist['N'][i-1]))
            ids=hist['final_indices'];labels=np.r_[labels,np.full(len(ids),4)]
            uv=np.vstack((uv,arc['coordinate'][ids]));expected=hist['W'][-1]
        plain=W
        for fs,o,c in live:plain=layer(plain,fs,c)
        original=height(plain,M,t)
        err=float(np.max(abs(original[:,-len(ids):]-expected)))
        if err>3e-8:raise ArithmeticError(("Source patch differs from the original retained arc",j,err))
        if j==8:
            with np.load(src/cfg['terminal_speed']) as d:M.replaced[j]=physical.StoredSpeed(d['knots'],d['coeff'],d['root_band'])
            M._cache=None
        warm=height(W,M,t);pre=geometry(warm,N)[0]
        plain=W;track=[]
        for fs,o,c in live:
            plain=layer(plain,fs,c);track.append(geometry(height(plain,M,t),N)[0])
        base=height(plain,M,t);K0=geometry(base,N)[0]
        np.savez_compressed(out/f'original-two-dimensional-source-jets-before-optimization-{j}.npz',
            coordinate=uv,layout=labels,W_source=W,N_source=N,W_before=base,K_before=K0,pre_K=pre,stage_K=np.stack(track))
        # Request columns only in source groups whose physical support meets the newly resolved adverse rows.
        active=np.unique(np.r_[np.argsort(abs(K0).max(axis=1))[-100:],len(labels)-len(ids)+np.arange(len(ids))])
        columns,masks=scales(live,W[0],active)
        z=np.ones(len(columns));K=K0;best=base;steps=[]
        for step in range(4):
            train=np.where(labels!=3)[0];h=np.max(abs(K[train]),axis=1)
            sites=np.unique(np.r_[train[np.argsort(h)[-220:]],train[::17],active])
            suggested,pred=slopes(W[:,sites],N[sites],M,t,live,masks,columns,z,out,j)
            candidates=[]
            for a in (1.,.66,.33):
                v=(1-a)*z+a*suggested
                Y,_=replay(W,live,masks,v,M,t);kk=geometry(Y,N)[0]
                candidates.append((float(abs(kk).max()),a,v,Y,kk))
            maximum,a,v,Y,kk=min(candidates,key=lambda x:x[0])
            if maximum>=abs(K).max()-1e-7:break
            z,best,K=v,Y,kk;steps.append(dict(fraction=a,predicted=pred,maximum=maximum))
        def by_layout(curv):
            return [[float(curv[labels==k].min()),float(curv[labels==k].max())] for k in range(5)]
        n=geometry(best,N)[1];np.savez_compressed(out/f'refit-source-groups-local-two-jets-{j}.npz',
             coordinate=uv,layout=labels,W_source=W,N_source=N,W_before=base,K_before=K0,W=best,N=n,K=K,
             factors=z,columns=np.asarray(columns),stage_K=np.stack(track),pre_K=pre)
        entry=dict(index=j,new_points=int(np.sum(labels!=4)),retained=int(len(ids)),matched_error=err,
             source=by_layout(pre),before=by_layout(K0),after=by_layout(K),stage_max=[float(abs(k).max()) for k in track],
             columns=columns,factors=z.tolist(),steps=steps)
        results.append(entry);(out/'summary.json').write_text(json.dumps(dict(seconds=time.perf_counter()-start,cases=results)))
        print('REGISTERED_INHERITED_GROUP_RELEASE',json.dumps({k:v for k,v in entry.items() if k not in ('factors','columns')},allow_nan=False),flush=True)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
