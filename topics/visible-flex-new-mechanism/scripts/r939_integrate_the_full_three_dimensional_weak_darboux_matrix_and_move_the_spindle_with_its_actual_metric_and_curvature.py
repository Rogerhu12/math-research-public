"""Fit all spatial axes of the weak Darboux matrix on a measured closed spindle at a fixed induced metric."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.spatial import Delaunay,cKDTree
from scipy.sparse.linalg import lsmr

import r939_fit_the_darboux_height_and_both_integrable_horizontal_coordinates_of_the_true_five_layout_spindle as hd

space,lib,des,lie,tr=hd.space,hd.lib,hd.des,hd.lie,hd.tr
UP=((0,0),(1,1),(2,2),(0,1),(0,2),(1,2))


def integration_weights(z):
    s,u=z['s'],np.mod(z['u'],2*np.pi)
    points=np.column_stack([np.tile(s,3),np.concatenate([u-2*np.pi,u,u+2*np.pi])])
    triangles=Delaunay(points).simplices
    corners=points[triangles]
    middle=corners[:,:,1].mean(axis=1)
    keep=(middle>=0)&(middle<2*np.pi)
    triangles=triangles[keep];corners=corners[keep]
    sides=corners[:,1:]-corners[:,:1]
    areas=abs(sides[:,0,0]*sides[:,1,1]-sides[:,0,1]*sides[:,1,0])/2
    weights=np.zeros(len(s))
    np.add.at(weights,(triangles%len(s)).ravel(),np.repeat(areas/3,3))
    return weights*z['area']


def tests(z,cfg):
    s,u=z['s'],z['u']
    inverse=z['initial_inverse'];A=z['quad'];P0=lib.cap.tangent(z['jets'][0])
    for center,width in cfg['moment_patches']:
        x=(s-center)/width;t=np.maximum(0,1-x*x)
        y=t**4
        dy=-8*x*t**3/width
        ddy=(-8*t**3+48*x*x*t*t)/width**2
        for m in cfg['moment_frequencies']:
            for sine in range(1+(m>0)):
                phase=m*u-(np.pi/2 if sine else 0)
                wave=np.cos(phase);dw=-m*np.sin(phase)
                phi=y*wave
                d=np.column_stack((dy*wave,y*dw))
                DD=np.column_stack((ddy*wave,dy*dw,-m*m*phi))
                H=hd.square(DD-np.einsum('ni,nik->nk',d,z['connection']))
                kphi=z['gauss']*phi
                tau=np.einsum('nij,nji->n',inverse,H)
                W=inverse @ H @ inverse + (3*kphi-tau)[:,None,None]*inverse
                M0=P0@W@tr(P0)
                norm=float(A@(np.linalg.norm(M0,axis=(1,2))+2*np.sqrt(3)*abs(kphi)))
                if norm<1e-10:continue
                first=(np.einsum('n,nij->ij',A,M0)-2*(A@kphi)*np.eye(3))/norm
                yield ((center,width,m,sine), W*(A/norm)[:,None,None], first, norm)


def moments(z,it,cases,make_rows):
    P=lib.cap.tangent(z['jets'][it]);P0=lib.cap.tangent(z['jets'][0])
    dP=P-P0
    B=z['basis'];n=B[0].shape[1];time=lie.temporal(z['times'][it])
    vals=[];rows=[];individual=[]
    for tag,W,error,norm in cases:
        # The same quadrature and the same fixed initial point subtract its residual exactly.
        raw=np.einsum('nij,nkj->ik',dP@W,P)+np.einsum('nij,nkj->ik',P0@W,dP)
        individual.append(float(np.linalg.norm(raw,ord=2)))
        if make_rows:
            dual=P@W
            g0=B[1].T@dual[:,:,0]+B[2].T@dual[:,:,1]
        for i,j in UP:
            scale=1. if i==j else np.sqrt(2.)
            vals.append(scale*raw[i,j])
            if make_rows:
                m=np.zeros((3,n));m[i]+=g0[:,j];m[j]+=g0[:,i]
                rows.append(scale*np.kron(time,m.ravel()))
    return np.asarray(vals),np.asarray(rows) if make_rows else None,individual


def ball_rows(z,f,cfg,limit):
    it=f['it'];Y=f['Y'];P=f['P'];B=z['basis'];r=cfg['radius']
    X=f['x'];N=np.vstack((f['N'],z['pole_normals'][it]));nn=len(P)
    inn=X-r*N;out=X+r*N
    dist,near=cKDTree(inn).query(out,k=4)
    i=np.broadcast_to(np.arange(len(X))[:,None],dist.shape).ravel()
    j=near.ravel();dist=dist.ravel()
    valid=(i!=j)&(dist>1e-10)
    pick=np.flatnonzero(valid);pick=pick[np.argsort(dist[pick])[:limit]]
    i,j,dist=i[pick],j[pick],dist[pick]
    v=(out[i]-inn[j])/dist[:,None]
    row=lib.columns(space.sparse_point(z,j)-space.sparse_point(z,i),v)
    inv=np.linalg.solve(f['I'],tr(P))
    def motion(ii):
        good=np.flatnonzero(ii<nn)
        if not len(good):return sparse.csr_matrix(row.shape)
        ids=ii[good];tang=hd.matvec(inv[ids],v[good])
        differential=des.differential(B,ids,tang)
        block=lib.columns(differential,r*N[ids])
        align=sparse.csr_matrix((np.ones(len(good)),(good,np.arange(len(good)))),shape=(len(ii),len(good)))
        return align@block
    row+=motion(i)+motion(j)
    return 2*r-dist,sparse.hstack([t*row for t in lie.temporal(f['t'])],format='csr')


def collect(worlds,index,cfg,out,stage):
    matrices=[];targets=[];details=[]
    for iz in index:
        z=worlds[iz]
        cases=z['weak_tests']
        for it in lie.select_times(z,cfg['weak_times']):
            vals,rows,individual=moments(z,it,cases,True)
            weight=cfg['moment_weight']
            matrices.append(sparse.csr_matrix(rows)*weight);targets.extend(-vals*weight)
            f=space.fixed_frame(z,it,cfg)
            stats,cuts=space.views(z,f,z,cfg,dict(e=1.,k=1.,ball=1.),True)
            for info,(v,M) in zip(stats,cuts):
                w=cfg['weak_physical_weights'][info['kind']]
                matrices.append(w*M);targets.extend(-w*np.maximum(0.,v))
            v,M=ball_rows(z,f,cfg,cfg['direct_per_kind']*2)
            w=cfg['weak_physical_weights']['opposite']
            matrices.append(w*M);targets.extend(-w*np.maximum(0.,v-cfg['weak_ball_target']))
            details.append(dict(layout=int(iz),time=float(f['t']),moment_peak=max(individual),
                                rms=float(np.mean(vals**2)**.5),opposite_peak=float(max(v))))
    M=sparse.vstack(matrices,format='csr');rhs=np.asarray(targets)
    scale=np.sqrt(np.asarray(M.power(2).sum(axis=0)).ravel()+cfg['weak_scale_floor'])
    ans=lsmr(M@sparse.diags(1/scale),rhs,damp=cfg['weak_damp'],atol=1e-7,btol=1e-7,maxiter=cfg['weak_iter'])
    x=ans[0]/scale
    sparse.save_npz(out/f'weak-joint-jacobian-{stage}.npz',M)
    np.savez_compressed(out/f'weak-joint-direction-{stage}.npz',rhs=rhs,x=x,scale=scale,
                        residual=np.linalg.norm(M@x-rhs),status=ans[1],iterations=ans[2])
    return x,dict(rows=int(M.shape[0]),columns=int(M.shape[1]),nnz=int(M.nnz),iterations=int(ans[2]),inputs=details)


def weak_scan(worlds,cfg):
    scores=[]
    for z in worlds:
        vals=[]
        for it in lie.select_times(z,cfg['weak_times']):
            _,_,per_test=moments(z,it,z['weak_tests'],False);vals.extend(per_test)
        scores.append(max(vals))
    return scores


def run(cfg,out):
    worlds=[des.arrays(cfg['physical_file_template'].format(i=i)) for i in range(5)]
    audit=[]
    for iz,z in enumerate(worlds):
        z['basis']=lie.basis(z,cfg);hd.setup(z);z['quad']=integration_weights(z)
        z['weak_tests']=list(tests(z,cfg))
        absolute=np.stack([r[2] for r in z['weak_tests']])
        np.savez_compressed(out/f'initial-weak-quadrature-{iz}.npz',weights=z['quad'],absolute=absolute,
                            tags=np.asarray([r[0] for r in z['weak_tests']]),normalization=[r[3] for r in z['weak_tests']])
        audit.append(dict(layout=iz,peak=float(np.linalg.norm(absolute,ord=2,axis=(1,2)).max()),
                          tested=len(absolute),material_sites=len(z['s'])))
    rep=dict(parent=cfg['weak_parent'],absolute_initial_audit=audit,initial=cfg['restored_accepted_statistics'],stages=[])
    def save():(out/'summary.json').write_text(json.dumps(rep,indent=2,default=lambda v:v.item())+'\n')
    save();print('WEAK_DARBOUX_INITIAL_QUADRATURE',json.dumps(audit),flush=True)
    for i in range(cfg['weak_stages']):
        base=[hd.short(v) for v in space.aggregate(worlds,cfg)] if i else rep['initial']
        old=weak_scan(worlds,cfg)
        coeff,model=collect(worlds,cfg['weak_training'],cfg,out,i)
        item=dict(model=model,initial=base,initial_moments=old,trials=[],accepted=None)
        rep['stages'].append(item);save()
        def score(st,mo):return max(v['e']+.23*v['k']+2.4*v['ball'] for v in st)+.7*max(mo)
        best=score(base,old);winner=None
        for amp in cfg['weak_scales']:
            trial=[lie.advance(z,coeff,amp) for z in worlds]
            stats=[hd.short(v) for v in space.aggregate(trial,cfg)];ms=weak_scan(trial,cfg)
            item['trials'].append(dict(amp=amp,statistics=stats,moments=ms));save()
            value=score(stats,ms)
            if max(v['e'] for v in stats)<max(v['e'] for v in base)+.00005 and value<best-1e-6:
                best=value;winner=amp
        item['accepted']=winner;save()
        print('WEAK_DARBOUX_WHOLE_STEP',json.dumps(dict(stage=i,rows=model['rows'],selected=winner,old=old,
              trials=[(a['amp'],max(r['e'] for r in a['statistics']),max(a['moments'])) for a in item['trials']])),flush=True)
        if winner is None:break
        worlds=[lie.advance(z,coeff,winner) for z in worlds]
    rep['final']=[hd.short(v) for v in space.aggregate(worlds,cfg)]
    for i,z in enumerate(worlds):np.savez_compressed(out/f'weak-darboux-spindle-{i}.npz',**{k:z[k] for k in ('jets','s','u','times','poles','pole_normals','G')})
    save();print('WEAK_DARBOUX_COMPLETE',json.dumps(rep['final']),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
