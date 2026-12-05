"""Test finite Cartesian sphere changes against one fixed middle metric, actual curvature, and opposed normal balls."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from scipy.sparse.linalg import lsmr

import r939_fit_integrable_spatial_differentials_to_both_singular_value_bounds_of_the_true_middle_spindle_metric as fit

prev=fit.previous
core=fit.core
tr=fit.tr


def frames_from_archive(model,z,cfg):
    basis=fit.SpatialBasis(model,z['s'],z['u'],cfg)
    targets=tr(z['label_jac'])@z['fixed_anchor_at_mapped_point']@z['label_jac']
    return [fit.Frame(t,z['s'],z['u'],y,h,basis,p,n)
            for t,y,h,p,n in zip(z['times'],z['physical_world'],targets,z['poles'],z['pole_normals'])]


def read_inputs(model,cfg):
    groups=[];archives=[]
    for i in range(10):
        z=prev.patch.portable.arrays(f'sector/complete-sector-spindle-{i}.npz')
        groups.append(frames_from_archive(model,z,cfg));archives.append(z)
    for prefix in ('known','new'):
        z=prev.patch.portable.arrays(f'sector/{prefix}-sector-two-jets.npz')
        frames=[]
        for t in np.unique(z['t']):
            ids=np.flatnonzero(z['t']==t)
            s,u=z['s'][ids],z['u'][ids]
            f=fit.Frame(t,s,u,z['physical_world'][:,ids],z['fixed_metric'][ids],fit.SpatialBasis(model,s,u,cfg))
            frames.append(f)
        groups.append(frames)
    return groups,archives


def curvature_constraints(frames,cfg):
    matrices=[];curvature=[]
    for f in frames:
        if not np.any(f.clock):continue
        ev,V,P,I,N=core.prev.shape.principal(f.Y)
        for col,sign in ((0,-1),(1,1)):
            signed=sign*ev[:,col]
            ids=np.unique(np.r_[np.flatnonzero(signed>cfg['k_scan'])[::cfg['k_stride']],
                                np.argsort(signed)[-cfg['k_rays']:]])
            ids=ids[signed[ids]>cfg['k_floor']]
            if not len(ids):continue
            d=V[ids,:,col]
            pv=(P[ids]@d[:,:,None])[:,:,0]
            vv=(f.Y[3,ids]*d[:,0,None]**2+2*f.Y[4,ids]*d.prod(axis=1)[:,None]
                +f.Y[5,ids]*d[:,1,None]**2)
            gamma=np.linalg.solve(I[ids],tr(P[ids])@vv[:,:,None])[:,:,0]
            b=[a[ids] for a in f.B.fields]
            first=b[1].multiply(d[:,0,None])+b[2].multiply(d[:,1,None])
            h=(b[3].multiply(d[:,0,None]**2)+b[4].multiply(2*d.prod(axis=1)[:,None])
               +b[5].multiply(d[:,1,None]**2)-b[1].multiply(gamma[:,0,None])-b[2].multiply(gamma[:,1,None]))
            for_coord=[sign*h.multiply(N[ids,k,None])-2*first.multiply((signed[ids]*pv[:,k])[:,None]) for k in range(3)]
            row=sparse.hstack([x*R for R in for_coord for x in f.clock],format='csr')
            matrices.append(row);curvature.append(signed[ids])
    return sparse.vstack(matrices,format='csr'),np.concatenate(curvature)


def seeds_with_bending(controls,rows,k,cfg,basis):
    seeds=list(controls);n=basis.n
    caps=np.asarray(cfg['motion'])[:,None]*np.concatenate(
        [np.full(count,w) for count,w in zip(basis.blocks,cfg['block_shares'])])[None,:]
    for target in cfg['bending_targets']:
        # Variation of the true principal curvatures at fixed material points.
        rhs=np.minimum(target-k,0.)
        x=lsmr(rows,rhs,damp=cfg['bending_damping'],atol=1e-9,btol=1e-9,maxiter=cfg['bending_iterations'])[0]
        seeds.append(fit.project_controls(x.reshape(3,4,n).transpose(1,2,0),caps))
    return np.stack(seeds)


def pack(co):
    return co.transpose(0,3,1,2).reshape(len(co),-1).T


def contact_constraints(frames,controls,cfg):
    rows=[];rhs=[]
    for f in frames:
        if f.p is None or not np.any(f.clock):continue
        A,b,_,_=fit.field.geometry(f.B,f.Y,f.p,f.n,np.eye(3),np.zeros(3*f.B.n),cfg['radius'],cfg['k_design'])
        projected=np.tensordot(controls,f.clock,axes=(1,0)).transpose(0,2,1).reshape(len(controls),-1).T
        rows.append(A@projected);rhs.append(b)
    return np.vstack(rows),np.concatenate(rhs)


def scan_metric(frames,seeds,coeff,count):
    rows=[];bounds=[];peak=-1.
    for f in frames:
        if not np.any(f.clock):continue
        combined=np.tensordot(coeff,seeds,axes=(0,0))
        c=np.tensordot(f.clock,combined,axes=(0,0))
        dp=np.stack([f.B.fields[1]@c,f.B.fields[2]@c],axis=-1)
        base=f.P@f.C; delta=dp@f.C
        linear=tr(base)@delta+tr(delta)@base
        for sign in (-1,1):
            E=sign*(tr(base)@base-np.eye(2)+linear)
            if sign>0:E=E+tr(delta)@delta
            ev,vec=np.linalg.eigh(E)
            score=ev[:,1];peak=max(peak,float(score.max()))
            ids=np.argsort(score)[-count:]
            v=(f.C[ids]@vec[ids,:,1,None])[:,:,0]
            direction=2*((sign*f.P[ids]+max(sign,0)*dp[ids])@v[:,:,None])[:,:,0]
            S=f.B.fields[1][ids].multiply(v[:,0,None])+f.B.fields[2][ids].multiply(v[:,1,None])
            ct=np.tensordot(seeds,f.clock,axes=(1,0))
            deriv=(S@ct.transpose(1,0,2).reshape(f.B.n,-1)).reshape(len(ids),len(seeds),3)
            A=np.einsum('ndk,nk->nd',deriv,direction)
            rows.append(A);bounds.append(A@coeff-score[ids])
    return np.vstack(rows),np.concatenate(bounds),peak


def assessment(groups,c,r,balls):
    result=[]
    for fs in groups:
        records=[f.scan(c,r,balls) for f in fs]
        im=max(records,key=lambda x:x['e']);ik=max(records,key=lambda x:x['k'])
        bg=[a['ball'] for a in records if a['ball'] is not None]
        result.append(dict(e=im['e'],k=ik['k'],ball=max(bg) if bg else None,
                           e_point=im['e_point'],k_point=ik['k_point']))
    return result


def worst(result,k):
    return max(x[k] for x in result if x[k] is not None)


def limited_directions(frames,seeds,krows,curvature,cfg,out):
    n=len(seeds);geom,gap=contact_constraints(frames,seeds,cfg)
    K=krows@pack(seeds)
    # The strongly observed initial focal interval may be infeasible. Try the stricter target first.
    zeros=np.zeros((len(geom)+len(K),1))
    def inequalities(target):
        allgeo=np.vstack((geom,K));bound=np.r_[gap+max(0.,target-cfg['k_design']),target-curvature]
        # Existing normal-ball terms retain their true residual when screening the finite candidate below.
        return [np.column_stack((allgeo,-allgeo,zeros)),np.r_[np.ones(2*n),0.][None,:]],[bound,np.array([1.])]
    result=[]
    for gate in cfg['feasible_k']:
        A,b=inequalities(gate);x=np.zeros(n)
        for cycle in range(cfg['exchange']):
            q,y,peak=scan_metric(frames,seeds,x,cfg['exchange_rays'])
            A.append(np.column_stack((q,-q,-np.ones(len(q)))));b.append(y)
            mat=np.vstack(A);rhs=np.concatenate(b)
            problem=linprog(np.r_[np.zeros(2*n),1.],A_ub=mat,b_ub=rhs,
                            bounds=[(0.,1.)]*(2*n)+[(0.,1.)],method='highs')
            if not problem.success:
                result.append(dict(k_gate=gate,cycle=cycle,status=int(problem.status)));break
            x=problem.x[:n]-problem.x[n:2*n]
            entry=dict(k_gate=gate,cycle=cycle,status=0,eps=float(problem.fun),old_peak=peak,weights=x.tolist())
            result.append(entry)
            np.savez_compressed(out/f'whole-integrable-exchange-{gate}-{cycle}.npz',
                                A=mat,b=rhs,solution=problem.x,controls=np.tensordot(x,seeds,axes=(0,0)))
        if any(a.get('k_gate')==gate and a.get('status')==0 for a in result):break
    return result

def held_geometry(movie,sector,cfg,settings):
    nr,na,nt=cfg['held'];i=np.arange(nr)[:,None];j=np.arange(na)[None,:]
    model=movie.base.model
    s=(-model.pole+2*model.pole*(i+.506+.193*np.sin(1.663*j+.54))/nr).ravel()
    u=(2*np.pi*(j+.382+.206*np.cos(1.293*i+.37))/na).ravel()
    times=np.unique(np.r_[0,.5,1.,(np.arange(nt)+.438)/nt])
    z=dict(s=s,u=u,times=times)
    for k in ('physical_world','mapped_material','label_jac','fixed_anchor_at_mapped_point','poles','pole_normals'):
        z[k]=[]
    for t in times:
        chunks=[];maps=[];jacs=[];refs=[]
        for ids in np.array_split(np.arange(len(s)),int(np.ceil(len(s)/600))):
            a,po,no,phi=movie.base.read(float(t),s[ids],u[ids],False)
            new,k=movie.from_saved(float(t),s[ids],u[ids],a)
            new=prev.Slice(t,s[ids],u[ids],new,k,po,no,settings,True).changed(sector)
            J=phi[1:3].transpose(1,2,0)
            g=model.metric(.5,phi[0,:,0],phi[0,:,1])
            if np.max(abs(tr(J)@g@J-k))>2e-9:raise ValueError('inconsistent exact middle metric in held frame')
            chunks.append(new);maps.append(phi[0]);jacs.append(J);refs.append(g)
        z['physical_world'].append(np.concatenate(chunks,axis=1));z['mapped_material'].append(np.concatenate(maps))
        z['label_jac'].append(np.concatenate(jacs));z['fixed_anchor_at_mapped_point'].append(np.concatenate(refs))
        z['poles'].append(po);z['pole_normals'].append(no)
    return {k:np.asarray(v) for k,v in z.items()}


def run(cfg,out):
    settings=cfg['sector_source'];movie=prev.Movie(settings);model=movie.base.model
    with np.load('sector/accepted-sector-field.npz') as h:sector=h['controls']
    groups,archives=read_inputs(model,cfg);frames=[f for group in groups for f in group]
    zero=np.zeros((4,frames[0].B.n,3));chosen=zero.copy()
    report=dict(source=47515682205,reference='47509175263 actual middle at existing forward labels',steps=[],trials=[])
    def checkpoint():
        (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    report['input']=assessment(groups,zero,cfg['radius'],True)
    start_e=worst(report['input'],'e');start_k=worst(report['input'],'k')
    checkpoint()
    curves,projections,npoints,nnz=fit.directions(frames,cfg,out)
    report.update(polar_projection=projections,training_points=npoints,derivative_nonzeros=nnz)
    checkpoint()
    R,k=curvature_constraints(frames,cfg)
    seeds=seeds_with_bending(curves,R,k,cfg,frames[0].B)
    report['curvature_rows']=int(len(k))
    np.savez_compressed(out/'complete-physical-directions.npz',seeds=seeds)
    checkpoint()
    attempts=limited_directions(frames,seeds,R,k,cfg,out)
    report['steps']=attempts;checkpoint()
    print('INTEGRABLE_MATRIX_MODELS',json.dumps(attempts),flush=True)
    unique=[]
    for attempt in reversed(attempts):
        if attempt['status']!=0:continue
        weights=np.asarray(attempt['weights'])
        if any(np.linalg.norm(weights-old)<1e-9 for old in unique):continue
        unique.append(weights)
    for weights in unique:
        trial=np.tensordot(weights,seeds,axes=(0,0))
        for scale in cfg['scales']:
            c=scale*trial
            measurements=assessment(groups,c,cfg['radius'],False)
            error=worst(measurements,'e');bending=worst(measurements,'k')
            row=dict(weights=weights.tolist(),scale=scale,e=error,k=bending)
            report['trials'].append(row);checkpoint()
            if error>=start_e-cfg['decrease'] or bending>start_k+1e-8:continue
            gaps=[float(core.prev.prev.pair_gap(f.Y+f.B.jets(f.t,c),f.p,f.n,cfg['radius']))
                  for f in frames if f.p is not None]
            row['ball']=max(gaps);checkpoint()
            if row['ball']>0:continue
            row['accepted']=True;chosen=c;start_e=error
            np.savez_compressed(out/'accepted-integrable-frame-field.npz',controls=chosen)
            break
        if np.any(chosen):break
    report['final']=assessment(groups,chosen,cfg['radius'],True);checkpoint()
    for i,(group,z) in enumerate(zip(groups,archives)):
        z['physical_world']=np.stack([f.Y+f.B.jets(f.t,chosen) for f in group])
        np.savez_compressed(out/f'complete-integrable-spindle-{i}.npz',**z)
    for tag,group in zip(('known','new'),groups[10:]):
        np.savez_compressed(out/f'{tag}-current-sector.npz',s=np.concatenate([f.s for f in group]),
            u=np.concatenate([f.u for f in group]),t=np.concatenate([np.full(len(f.s),f.t) for f in group]),
            fixed_metric=np.concatenate([f.H for f in group]),
            physical_world=np.concatenate([f.Y+f.B.jets(f.t,chosen) for f in group],axis=1))
    np.savez_compressed(out/'accepted-integrable-frame-field.npz',controls=chosen)
    print('COMPLETE_TEN_PHYSICAL_WORLDS',json.dumps(report['final']),flush=True)
    z=held_geometry(movie,sector,cfg,settings)
    held=frames_from_archive(model,z,cfg)
    report['held_before']=assessment([held],zero,cfg['radius'],True)[0]
    report['held_after']=assessment([held],chosen,cfg['radius'],True)[0];checkpoint()
    z['physical_world']=np.stack([f.Y+f.B.jets(f.t,chosen) for f in held])
    np.savez_compressed(out/'complete-integrable-spindle-10.npz',**z)
    from flint import arb,ctx
    ctx.prec=144
    cuts=np.cumsum([0,*frames[0].B.blocks])
    motion=[]
    for idx in (0,3):
        total=arb(0)
        for lo,hi in zip(cuts[:-1],cuts[1:]):
            total+=max(sum(arb(float(x))**2 for x in point).sqrt().upper() for point in chosen[idx,lo:hi])
        motion.append(total)
    report['endpoint']=dict(start_position=str(motion[0]),end_position=str(motion[1]),
        D0_upper=str(arb('7.151915029')+2*motion[0]),D1_lower=str(arb('8.191918021')-2*motion[1]),
        unmarked_lower=str(arb('.52000149')-sum(motion)),material_lower='2.288903162')
    checkpoint()
    print('FRESH_ELEVENTH_PHYSICAL_WORLD',json.dumps(dict(before=report['held_before'],after=report['held_after'],
        endpoint=report['endpoint'])),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
