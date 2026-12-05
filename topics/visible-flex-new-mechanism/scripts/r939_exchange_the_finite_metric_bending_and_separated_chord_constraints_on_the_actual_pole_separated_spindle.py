"""Exchange finite metric, bending and separated-chord constraints on the actual fixed-metric spindle."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from scipy.spatial import cKDTree

import r939_change_the_actual_spindle_rotation_field_by_active_period_flows_and_fit_a_single_integrable_physical_movie as cycles

lie,lib,des=cycles.lie,cycles.lib,cycles.des
tr=lie.tr


def fixed_frame(z,it,cfg):
    Y=z['jets'][it]
    P=lib.cap.tangent(Y)
    K,V,_,I,N=lib.md.core.prev.shape.principal(Y)
    ix=np.arange(len(I));inv=np.linalg.solve(I,tr(P))
    Y0=z['jets'][0]
    # Complete C0 reference chord is a true lower bound to the marked reference distance.
    x=np.vstack((Y[0],z['poles'][it]));xr=np.vstack((Y0[0],z['poles'][0]))
    near=cKDTree(x).query_pairs(2*cfg['radius']+cfg['separation_width'],output_type='ndarray')
    i,j=near.T
    dr=np.linalg.norm(xr[j]-xr[i],axis=1)
    ix2=np.flatnonzero(dr>=np.pi*cfg['radius']/np.sqrt(1-1e-6))
    i=i[ix2];j=j[ix2]
    if len(i):
        d=x[j]-x[i];ds=np.linalg.norm(d,axis=1)
        if ds.min()<1e-12:raise ArithmeticError('physical long pair has zero separation')
        keep=np.argsort(ds)[:cfg['long_pair_count']]
        i,j,dirs=i[keep],j[keep],d[keep]/ds[keep,None]
    else:dirs=np.empty((0,3))
    rhs=Y[[3,4,5]].transpose(1,2,0)
    return dict(it=it,t=float(z['times'][it]),Y=Y,P=P,K=K,V=V,I=I,N=N,C=z['whiten'],
           conn=inv@rhs,x=x,ix=ix,li=i,lj=j,longn=dirs,
           white=tr(np.linalg.inv(np.linalg.cholesky(I))))


def sparse_point(z,indices):
    B=z['basis'][0];N=B.shape[0];rows=np.flatnonzero(indices<N)
    take=sparse.csr_matrix((np.ones(len(rows)),(rows,np.arange(len(rows)))),shape=(len(indices),len(rows)))
    return take@B[indices[rows]]


def views(z,f,trial,cfg,scale,make_rows):
    Y=f['Y'];Z=trial['jets'][f['it']];P=f['P'];Q=lib.cap.tangent(Z);C=f['C'];B=z['basis']
    w=lie.temporal(f['t']);records=[];rows=[];dmax=cfg['direct_per_kind']
    def put(values,ids,block,kind):
        info=dict(kind=kind,peak=float(values[ids].max()),count=len(ids))
        records.append(info)
        if not make_rows:return
        temporal=sparse.hstack([t*block for t in w],format='csr')
        rows.append((values[ids],temporal))
    def top(v):
        return np.argsort(v)[-min(dmax,len(v)):]
    G=tr(Q@C)@(Q@C);v,U=np.linalg.eigh(G)
    L=tr(P@C)@(Q@C)+tr(Q@C)@(P@C)-tr(P@C)@(P@C)
    low,Ulow=np.linalg.eigh(L)
    for op,y,rotation,aa,ref in (('upper',v[:,1]-1,U[:,:,1],1,Q),('lower',1-low[:,0],Ulow[:,:,0],-1,P)):
        val=(y-cfg['direct_metric_target'])/scale['e'];i=top(val);du=(C[i]@rotation[i,:,None])[:,:,0]
        mat=lib.columns(des.differential(B,i,du),2*aa/scale['e']*des.component(ref,i,du)) if make_rows else None
        put(val,i,mat,op)
    # The base Christoffels subtract only actual tangential accelerations for each finite candidate.
    # Therefore |Zvv - Gamma_base Z| <= B L(v,v) for all v suffices, with L <= dZ^T dZ.
    Hz=Z[[3,4,5]].transpose(1,2,0)-Q@f['conn']
    best=np.full(len(Q),-np.inf);rays=np.zeros((len(Q),2))
    for ph in np.arange(cfg['direct_rays'])*np.pi/cfg['direct_rays']:
        du=(f['white']@np.array([np.cos(ph),np.sin(ph)]));a,b=du.T
        weights=np.stack((a*a,2*a*b,b*b),axis=1)
        pv=(P@du[:,:,None])[:,:,0];qv=(Q@du[:,:,None])[:,:,0]
        lowg=2*np.sum(pv*qv,axis=1)-np.sum(pv*pv,axis=1)
        accel=(Hz@weights[:,:,None])[:,:,0]
        penalty=(np.linalg.norm(accel,axis=1)-cfg['direct_bend_target']*lowg)/scale['k']
        good=penalty>best;best[good]=penalty[good];rays[good]=du[good]
    i=top(best)
    if make_rows:
        a,b=rays[i].T;weights=np.column_stack((a*a,2*a*b,b*b));tang=(f['conn'][i]@weights[:,:,None])[:,:,0]
        acc=(Hz[i]@weights[:,:,None])[:,:,0];qnorm=np.linalg.norm(acc,axis=1)
        N=acc/np.maximum(qnorm,1e-14)[:,None]
        H=lib.scale(B[3][i],a*a)+lib.scale(B[4][i],2*a*b)+lib.scale(B[5][i],b*b)-des.differential(B,i,tang)
        cb=lib.columns(H,N/scale['k'])-lib.columns(des.differential(B,i,rays[i]),
                         2*cfg['direct_bend_target']/scale['k']*des.component(P,i,rays[i]))
    else:cb=None
    put(best,i,cb,'curvature')
    if len(f['li']):
        X=np.vstack((Z[0],z['poles'][f['it']]))
        gap=2*cfg['radius']-np.sum((X[f['lj']]-X[f['li']])*f['longn'],axis=1)
        values=gap/scale['ball'];i=top(values)
        m=lib.columns(sparse_point(z,f['li'][i])-sparse_point(z,f['lj'][i]),f['longn'][i]/scale['ball']) if make_rows else None
        put(values,i,m,'long_chord')
    return records,rows


def point_safety(zs,base,cfg):
    norm=dict(e=base['e']+.002,k=base['k']+.004,ball=base['ball']+.000075)
    pairs=[cycles.period.roots.limit_rows(z,it,norm,cfg) for z in zs[:3]
            for it,t in enumerate(z['times']) if t>0]
    A=sparse.vstack([x[0] for x in pairs],format='csr');h=np.concatenate([x[1] for x in pairs])
    ok=np.asarray(A.power(2).sum(axis=1)).ravel()>1e-14
    return A[ok],np.maximum(h[ok],0.)


def aggregate(zs,cfg):
    return [lie.repair.maxima(z,cfg)[0] for z in zs]


def stage(zs,cfg,out,rep,save,k):
    old=aggregate(zs,cfg);base=lie.repair.compact(old[:3])
    frames=[[fixed_frame(z,it,cfg) for it in lie.select_times(z,cfg['direct_times'])] for z in zs[:3]]
    scale=dict(e=max(base['e']-cfg['direct_metric_target'],1e-6),
        k=max(base['k']-cfg['direct_bend_target'],1e-6),ball=max(.003,base['ball']))
    A,h=point_safety(zs,base,cfg);n=A.shape[1]
    rec=dict(baseline=base,normalization=scale,promoted_times=[[f['t'] for f in fs] for fs in frames],
          distant_pairs=[[len(f['li']) for f in fs] for fs in frames],models=[],trials=[])
    rep['stages'].append(rec);save()
    active=[];rhs=[];probe=np.zeros(n);winner=None;best=np.inf
    for m in range(cfg['direct_exchange']):
        sc=0;peaks={}
        for z,fs in zip(zs,frames):
            trial=lie.advance(z,probe,1.)
            for f in fs:
                stats,cuts=views(z,f,trial,cfg,scale,True)
                for s in stats:peaks[s['kind']]=max(peaks.get(s['kind'],-np.inf),s['peak'])
                for vals,M in cuts:
                    # A supporting row is y(x_probe)+M(x-x_probe) <= common upper objective.
                    active.append(M);rhs.extend(np.asarray(M@probe).ravel()-vals);sc+=M.shape[0]
        W=sparse.vstack(active,format='csr');Z=sparse.csr_matrix((len(h),1))
        M=sparse.vstack((sparse.hstack((W,-np.ones((W.shape[0],1)))),sparse.hstack((A,Z))),format='csr')
        upper=np.r_[rhs,h];b=cfg['direct_box']
        ans=linprog(np.r_[np.zeros(n),1.],A_ub=M,b_ub=upper,bounds=[(-b,b)]*n+[(0,None)],method='highs',
                    options={'time_limit':cfg['direct_lp_seconds']})
        rr=dict(added=sc,rows=W.shape[0],peaks=peaks,status=int(ans.status),message=str(ans.message))
        rec['models'].append(rr)
        sparse.save_npz(out/f'physical-band-matrix-{k}-{m}.npz',M)
        np.save(out/f'physical-band-rhs-{k}-{m}.npy',upper);save()
        if not ans.success:break
        probe=ans.x[:-1]
        np.savez_compressed(out/f'physical-band-solution-{k}-{m}.npz',x=probe,objective=ans.fun,
                    residual=ans.slack,signed_dual=ans.ineqlin.marginals)
        rr['objective']=float(ans.fun)
        for a in cfg['direct_scales']:
            move=[lie.advance(z,probe,a) for z in zs[:3]]
            scan=lie.repair.compact(aggregate(move,cfg))
            # Scan complete physical positions on all times of these three layouts.
            score=scan['e']+.40*scan['k']+3.2*scan['ball']
            line=dict(m=m,amp=a,**scan);rec['trials'].append(line)
            if (scan['e']<base['e']-2e-5 and scan['k']<=base['k']+.00025 and
                    scan['ball']<=base['ball']+.000015 and
                    score<base['e']+.40*base['k']+3.2*base['ball']-2e-5 and score<best):
                best=score;winner=a*probe;rec['accepted']=line
        save()
    print('DIRECT_PHYSICAL_GATE',json.dumps({a:b for a,b in rec.items() if a!='trials'}),flush=True)
    return winner


def run(cfg,out):
    rep=dict(parent=47539107317,stages=[],complete=[])
    def save():(out/'summary.json').write_text(json.dumps(rep,indent=2)+'\n')
    zs=[des.arrays(f'duals/dual-cycle-physical-spindle-{i}.npz') for i in range(5)]
    for z in zs:
        z['whiten']=des.whiten(z['jets'][0]);z['basis']=lie.basis(z,cfg)
    rep['before']=[{k:v[k] for k in ('e','k','ball','k0')} for v in aggregate(zs,cfg)];save()
    updates=[]
    for k in range(cfg['direct_stages']):
        x=stage(zs,cfg,out,rep,save,k)
        if x is None:break
        updates.append(x);np.save(out/'accepted-direct-xyz.npy',np.stack(updates))
        zs=[lie.advance(z,x,1.) for z in zs]
        for i,z in enumerate(zs):
            np.savez_compressed(out/f'direct-common-metric-physical-{i}.npz',**{k:a for k,a in z.items() if k not in ('whiten','basis')})
    for i,v in enumerate(aggregate(zs,cfg)):
        rep['complete'].append(v);save()
        print('DIRECT_PHYSICAL_GATE_FINAL',i,json.dumps({k:v[k] for k in ('e','k','ball','k0')}),flush=True)

if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
