"""Recover the scale and its forced gradient along genuinely anisotropic spatial lines, then fit integrable physical movies."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsqr

import r939_exchange_the_finite_metric_bending_and_separated_chord_constraints_on_the_actual_pole_separated_spindle as space

lie,lib,des,tr=space.lie,space.lib,space.des,space.tr


def matvec(A,x):
    return (A@x[...,None])[...,0]


def projected(X,n):
    return X-n[:,:,None]*np.einsum('ni,nij->nj',n,X)[:,None,:]


def top(U):
    H=tr(U)@U
    return (H[:,0,0]+H[:,1,1]+np.hypot(H[:,0,0]-H[:,1,1],2*H[:,0,1]))/2


def root_data(z,it,ids,A,offset,cfg):
    P=lib.cap.tangent(z['jets'][it][:,ids]);P0=lib.cap.tangent(z['jets'][0][:,ids])
    C=z['whiten'][ids];Y=z['jets'][it][:,ids];Y0=z['jets'][0][:,ids]
    center=z['poles'][it].mean(axis=0)+offset
    D=(Y[0]-center)@A.T;length=np.linalg.norm(D,axis=1);n=D/np.maximum(length,.001)[:,None]
    AP=A@P;U=projected(P,n);V=projected(AP,n)
    Uw,Uv=U@C,V@C
    # Find all sign crossings in the prescribed finite interval, keeping the nearest admissible root.
    grid=np.linspace(-cfg['field_trust'],cfg['field_trust'],cfg['field_root_intervals']+1)
    old=top(Uw+grid[0]*Uv)-1
    best=np.full(len(ids),np.inf);lo=np.full(len(ids),grid[0]);hi=lo.copy();sign=np.ones(len(ids))
    for a,b in zip(grid[:-1],grid[1:]):
        new=top(Uw+b*Uv)-1
        cross=(new*old<=0)&(np.abs((a+b)/2)<best)
        lo[cross]=a;hi[cross]=b;sign[cross]=np.where(old[cross]<0,-1.,1.)
        best[cross]=abs((a+b)/2);old=new
    valid=np.isfinite(best)&(length>.18)
    for _ in range(32):
        mid=(lo+hi)/2;g=top(Uw+mid[:,None,None]*Uv)-1
        left=g*sign>0
        lo=np.where(left,mid,lo);hi=np.where(left,hi,mid)
    f=(lo+hi)/2
    M=U+f[:,None,None]*V
    H=tr(M@C)@(M@C);eig,ev=np.linalg.eigh(H)
    v=matvec(C,ev[:,:,1]);mv=matvec(M,v);den=2*np.sum(mv*matvec(V,v),axis=1)
    valid&=(abs(den)>.08)&(eig[:,1]-eig[:,0]>.004)
    df=np.zeros((len(ids),2));independent=[]
    for i,ix in enumerate(((3,4),(4,5))):
        Ki=Y[list(ix)].transpose(1,2,0);K0=Y0[list(ix)].transpose(1,2,0)
        dn=projected(AP[:,:,i,None],n)[:,:,0]/np.maximum(length,.001)[:,None]
        raw=P+f[:,None,None]*AP
        Mi=projected(Ki+f[:,None,None]*(A@Ki),n)
        Mi-=dn[:,:,None]*np.einsum('ni,nij->nj',n,raw)[:,None,:]
        Mi-=n[:,:,None]*np.einsum('ni,nij->nj',dn,raw)[:,None,:]
        num=2*np.sum(matvec(P0,v)*matvec(K0,v),axis=1)-2*np.sum(mv*matvec(Mi,v),axis=1)
        df[:,i]=num/np.where(abs(den)>1.e-12,den,1.)
    # Do not silently identify the algebraic root derivative with either free pointwise optimal gradient.
    raw=P+f[:,None,None]*AP;axial=np.einsum('ni,nij->nj',n,raw)
    lap=length[:,None]*df+axial
    obs=tr(C)@(tr(M)@M+lap[:,:,None]*lap[:,None,:])@C
    defect=np.linalg.eigvalsh(obs)-1
    ep=ev[:,:,0];short=np.sqrt(np.maximum(0,1-eig[:,0]))
    whiteax=matvec(tr(C),axial)
    v1=matvec(np.linalg.inv(tr(C)),ep*short[:,None])
    targets=(v1-axial)/np.maximum(length,.001)[:,None],(-v1-axial)/np.maximum(length,.001)[:,None]
    sdf=np.where((np.linalg.norm(targets[0]-df,axis=1)<=np.linalg.norm(targets[1]-df,axis=1))[:,None],targets[0],targets[1])
    condition=(abs(den)/(.4+abs(den)))*np.minimum(1.,(eig[:,1]-eig[:,0])/.045)
    valid&=(np.max(abs(df),axis=1)<3.)&(np.max(abs(sdf),axis=1)<3.)
    clean=np.flatnonzero(valid)
    if not len(clean):raise ValueError('no simple, transverse eigenvalue roots in this physical frame')
    return dict(f=f,df=df,optimum=sdf,weight=condition,ids=ids,clean=clean,
        report=dict(regular=len(clean),total=len(ids),max_root_defect=float(abs(eig[clean,1]-1).max()),
                    implicit_metric_rms=float(np.sqrt((defect[clean]**2).mean())),
                    implicit_vs_required_rms=float(np.sqrt(((sdf[clean]-df[clean])**2).mean())),
                    absolute_root_peak=float(abs(f[clean]).max())))


def product_jets(Y,f,A,center):
    D=Y@A.T;D[0]-=A@center
    rows=[f[0,:,None]*D[0]]
    for j in (1,2):rows.append(f[0,:,None]*D[j]+f[j,:,None]*D[0])
    for j,i,k in ((3,1,1),(4,1,2),(5,2,2)):
        rows.append(f[0,:,None]*D[j]+f[i,:,None]*D[k]+f[k,:,None]*D[i]+f[j,:,None]*D[0])
    return Y+np.stack(rows)


def fit(zs,order,A,offset,cfg,out,tag):
    matrices=[];right=[];info=[]
    for iz in order:
        z=zs[iz];mask=(abs(z['s'])<cfg['field_fit_extent'])
        for it in lie.select_times(z,cfg['field_fit_times']):
            ids=np.flatnonzero(mask)
            data=root_data(z,it,ids,A,offset,cfg);ps=data['clean'];site=ids[ps]
            w=np.sqrt(.12+data['weight'][ps])
            t=lie.temporal(z['times'][it]);B=z['basis']
            # Value and forced gradient are necessary on a regular exact radial branch.
            # The independently optimal axial factor tests and guides compatibility with that derivative.
            rows=[];vals=[]
            for j,v,m in ((0,data['f'][ps],cfg['field_value_weight']),
                    (1,data['df'][ps,0],cfg['field_slope_weight']),(2,data['df'][ps,1],cfg['field_slope_weight']),
                    (1,data['optimum'][ps,0],cfg['field_optimum_weight']),(2,data['optimum'][ps,1],cfg['field_optimum_weight']),
                    (3,np.zeros(len(ps)),cfg['field_curvature_weight']),(4,np.zeros(len(ps)),cfg['field_curvature_weight']),
                    (5,np.zeros(len(ps)),cfg['field_curvature_weight'])):
                rows.append(B[j][site].multiply((m*w)[:,None]));vals.extend(m*w*v)
            M=sparse.vstack(rows,format='csr')
            matrices.append(sparse.hstack([tj*M for tj in t],format='csr'));right.extend(vals)
            info.append(dict(layout=int(iz),time=float(z['times'][it]),**data['report']))
    M=sparse.vstack(matrices,format='csr');rhs=np.array(right)
    n=np.sqrt(np.asarray(M.power(2).sum(axis=0)).ravel()+.01)
    solution=lsqr(M@sparse.diags(1/n),rhs,damp=cfg['field_damp'],atol=2e-7,btol=2e-7,iter_lim=cfg['field_iterations'])
    x=solution[0]/n
    np.savez_compressed(out/f'forced-root-fit-{tag}.npz',x=x,normalization=n,matrix_shape=np.array(M.shape),matrix_nnz=M.nnz,
                        residual=np.linalg.norm(M@x-rhs),A=A,offset=offset)
    return x,dict(frames=info,rows=M.shape[0],columns=M.shape[1],krylov=solution[2],status=solution[1],coefficient_peak=float(abs(x).max()))


def moved(z,x,scale,A,offset):
    Y=[]
    for it,t in enumerate(z['times']):
        f=scale*(lie.temporal(t)@x.reshape(3,-1));sc=np.stack([b@f for b in z['basis']])
        Y.append(product_jets(z['jets'][it],sc,A,z['poles'][it].mean(axis=0)+offset))
    Y=np.stack(Y)
    if not np.array_equal(Y[0],z['jets'][0]):raise ArithmeticError('initial immersion changed')
    hard=abs(z['s'])>6.30211
    if not np.array_equal(Y[:,:,hard],z['jets'][:,:,hard]):raise ArithmeticError('polar disk changed')
    return {**z,'jets':Y}


def brief(v):return {k:v[k] for k in ('e','k','ball','k0')}


def run(cfg,out):
    path=Path(cfg['physical_file_template'])
    source=[des.arrays(str(path).format(i=i)) for i in range(5)]
    for z in source:z['basis']=lie.basis(z,cfg);z['whiten']=des.whiten(z['jets'][0])
    rep=dict(source=cfg['implicit_parent'],initial=[brief(v) for v in space.aggregate(source,cfg)],fits=[],chosen=[])
    def save():(out/'summary.json').write_text(json.dumps(rep,indent=2)+'\n')
    save();curve=source
    for stage in range(cfg['field_stages']):
        result=[]
        for j,entry in enumerate(cfg['affine_fields']):
            A=np.asarray(entry[0]);offset=np.asarray(entry[1]);tag=stage*10+j
            x,info=fit(curve,cfg['field_training'],A,offset,cfg,out,tag)
            item=dict(stage=stage,field=j,fit=info,trials=[]);rep['fits'].append(item);save()
            for a in cfg['field_scales']:
                trial=[moved(z,x,a,A,offset) for z in curve]
                stats=[brief(v) for v in space.aggregate(trial,cfg)]
                item['trials'].append(dict(scale=a,statistics=stats));save()
                score=max(v['e']+.12*v['k']+2.4*v['ball'] for v in stats)
                result.append((score,j,a,x,stats))
            print('SPINDLE_LINE_FIELD_SOLVED',json.dumps(dict(stage=stage,field=j,rows=info['rows'],regular=sum(v['regular'] for v in info['frames']),
                  total=sum(v['total'] for v in info['frames']),krylov=info['krylov'],at_unit=item['trials'][0]['statistics'])),flush=True)
        score,j,a,x,stats=min(result,key=lambda r:r[0])
        old=[brief(v) for v in space.aggregate(curve,cfg)]
        progress=score<max(v['e']+.12*v['k']+2.4*v['ball'] for v in old)-.00001
        A,offset=map(np.asarray,cfg['affine_fields'][j])
        candidate=[moved(z,x,a,A,offset) for z in curve]
        for i,z in enumerate(candidate):
            np.savez_compressed(out/f'complete-affine-line-{stage}-{i}.npz',**{k:v for k,v in z.items() if k not in ('basis','whiten')})
        tag=dict(stage=stage,field=j,scale=a,statistics=stats,admitted=bool(progress))
        rep['chosen'].append(tag);save();print('SPINDLE_LINE_FIELD_FINAL',json.dumps(tag),flush=True)
        if not progress:break
        curve=candidate


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))