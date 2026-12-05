"""Read the full fixed-C/S midpoint complement at the measured H.2 zero-degree half field."""
import argparse
from copy import copy
import json
from pathlib import Path
import shutil
import tempfile
import time
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np

import H020_fixed_half_at_zero_degrees_midpoint_material_sources_4f20805d as measure
import amplitude_H150_actual_half_material_corrections_4f20805d as half
import amplitude_H060_first5_F2p5_fixed_phase_correction_4f20805d as correct

mid=measure.midpoint
coords=correct.coordinates
radial,require=measure.radial,measure.require


def old_model(a,p,tmp):
    phys=measure.document(a,p['half_physical_plan'])
    base=measure.document(a,phys['screen_plan'])
    require(phys['h_mm']==.2 and base['size']=='H150' and
            all(radial.sha(a.base/n)==v for n,v in {**phys['operators'],**base['operators']}.items()),
            'Different physical half-section sources')
    proto,rules,(om,ob),(cm,cb),_,_=half.screen.geometry(a,base,tmp)
    files,previous,result=half.source(a,phys,tmp)
    record=result['G3_blocks']
    allkeys=sorted(previous['fields'])
    bank=files/'prefix/G3.npz'
    require(radial.sha(bank)==record['archive_sha256'] and record['rule']==rules[0].meta and
            record['same_field_source_blocks']==328,'Different original natural border')
    with np.load(bank,allow_pickle=False) as z:
        sig=half.screen.signature([previous['contract'],rules[0].meta,allkeys,[k in record['legacy_vectors_reused'] for k in allkeys]])
        require(str(z['contract'])==sig and int(z['done'])==328,'Incomplete original natural border')
        border={n:z[n].copy() for n in ('forward','reverse','actions')}
    gm,am=half.screen.assembled(om,cm,border,0,proto.canonical_indices)
    gb,ab=half.screen.assembled(ob,cb,border,1,proto.canonical_indices)
    h=phys['h_mm']
    H=h*gm+h**3*gb
    require(radial.digest(H)==p['accepted_joint_matrix_sha256'],'Original physical natural matrix changed')
    original,legacy,_=half.screen.path.shared.make_solvers(proto.legacy,h,om,ob)
    material=half.screen.path.geom.material
    model=material(proto,h)
    model.legacy=original
    model.canonical=material(proto.canonical,h)
    model.canonical.parent.legacy_parent=material(model.canonical.parent.legacy_parent,h)
    check=half.natural.extend(model,H,legacy)
    return model,radial.PathSolver(model,SimpleNamespace(stationarity=radial.GATE,maxiter=0)),rules,dict(
        old_matrix_sha256=radial.digest(H),membrane_actions=am,bending_actions=ab,old_frame=check)


def received(a,p,tmp,reported,oldG):
    mf=measure.document(a,p['manifest'])
    require((a.base/p['manifest'][0]).stat().st_size==p['manifest_bytes'] and
            mf['solver_step']=='success' and mf['script_sha256']==radial.sha(Path(measure.__file__)) and
            mf['outputs']['H020_half0_phase_midpoint_virtual_work.json']['sha256']==p['measured_work'][1] and
            all(mf['outputs'][n]['sha256']==v for n,v in p['members'].items()),'Different midpoint work producer')
    root,proof=mid.archived.archive.fetch_members(a,p['source'],list(p['members']),tmp)
    require(proof['members']==p['members'] and proof['receipt_sha256']==p['manifest'][1] and
            json.loads((root/'identity.json').read_bytes())['contract']==reported['contract'],'Different source frame')
    g={}
    feasible=None
    for tag in ('G3','G5'):
        name=tag+'_new_work.npz'
        row=reported['source_results'][tag]
        with np.load(root/name,allow_pickle=False) as z:
            raw=z['raw_work']
            require(radial.sha(root/name)==row['source']['sha256'] and int(z['done'])==row['source']['cursor']
                    and row['source']['old_gradient_sha256']==radial.digest(oldG[tag])
                    and np.array_equal(raw,row['raw_current_midpoint_work']),'Different source work for '+tag)
            g[tag]=np.r_[oldG[tag],raw]
            if tag=='G3':
                feasible=z['natural'].copy()
                require(feasible.shape==(36,36) and np.isfinite(feasible).all(),'Invalid original midpoint metric')
    return g,feasible


def tiles(model,rule,frame):
    for chart,side,slice_ in mid.blocks.spans(rule):
        tile=mid.pieces.ChartBlock(rule,chart,side,slice_)
        yield chart,side,tile


def view(model,tile,chart,side,frame):
    base_sample=model.canonical.sample
    views=[]
    def canonical(*arg,**kw):
        v=base_sample(*arg,**kw)
        views.append(v)
        return v
    with patch.object(model.canonical,'sample',canonical):
        (block,_,_),=radial.SplitQuadrature(model,tile,False).blocks()
    require(len(views)==1 and block.h==.2,'Different physical rule or angular frame')
    v,err,replay,_=mid.angles.block_columns(model.canonical,views[0],chart,side,frame)
    require(max(np.max(err),np.max(replay))<=mid.angles.material.SAMPLER_GATE,'Different source midpoint jets')
    return block,v


def cross(a,model,rule,frame,contract):
    file=a.out/'natural_cross.npz'
    B=np.zeros((3009,36))
    probe=np.sin(.37*np.arange(1,37))
    probe/=np.linalg.norm(probe)
    zeros=np.zeros(model.size)
    check=np.zeros(3045)
    first=0
    if file.is_file():
        with np.load(file,allow_pickle=False) as z:
            first=int(z['completed'])
            require(str(z['contract'])==contract and 0<=first<=328 and z['cross'].shape==B.shape and
                    z['action'].shape==check.shape,'Different rectangular natural checkpoint')
            B,check=z['cross'].copy(),z['action'].copy()
    spans=list(tiles(model,rule,frame))
    require(len(spans)==328,'Different G3 rule')
    for i,(chart,side,tile) in enumerate(spans[first:],first+1):
        if time.monotonic()>=a.deadline:raise TimeoutError('Saved the actual cross-block cursor')
        block,v=view(model,tile,chart,side,frame)
        J=mid.derivative_layout(v)
        weighted=mid.local_material_tangent(block,zeros)@J
        nr,nt=weighted.shape[:2]
        for j in range(36):
            B[:,j]+=block.basis.adj(weighted[...,j].reshape(nr,nt,5,3).transpose(2,0,1,3))
        extended=copy(block)
        extended.basis=copy(block.basis)
        extended.basis.extra=[*block.basis.extra,*v]
        extended.size=3045
        check+=extended.hessian_action(np.zeros(3045))(np.r_[zeros,probe])
        if i%8==0 or i==328 or time.monotonic()>=a.deadline:
            mid.checkpoint(file,contract=contract,completed=i,cross=B,action=check)
    return B,probe,check


class JointMidpoints(coords.MidpointShell):
    def uncached_sample(self,chart,q,u,side):
        old=self.legacy
        sample=old.canonical.sample
        views=[]
        def keep(*args,**kwargs):
            v=sample(*args,**kwargs)
            views.append(v)
            return v
        with patch.object(old.canonical,'sample',keep):
            s=copy(old.sample(chart,q,u,side))
        require(len(views)==1,'Missing canonical source view')
        v,err,replay,_=mid.angles.block_columns(old.canonical,views[0],chart,side,self.frame)
        require(max(np.max(err),np.max(replay))<=mid.angles.material.SAMPLER_GATE,'Different actual midpoint shape')
        s.basis=copy(s.basis)
        s.basis.extra=[*s.basis.extra,*v]
        s.size=self.size
        return s


def combined(old,frame,rows,B,Q):
    # All 36 physical displacements are expressed in the measured canonical
    # chart, while the first 3009 columns retain the fixed-half dictionary.
    native=np.empty((36,)+old.grid.y0.shape)
    used=np.zeros(len(old.grid.q),dtype=int)
    for ids,markers,raw,scale,*_ in mid.angles.native_parts(old.canonical,frame['centers']):
        v,err=mid.angles.columns(raw,markers,scale,frame)
        require(np.max(err)<=mid.angles.material.SAMPLER_GATE,'Native midpoint reconstruction differs')
        native[:,:,ids,:,:]=v
        used[ids]+=1
    require(np.all(used==1),'Incomplete native midpoint configuration')
    model=copy(old)
    model.__class__=JointMidpoints
    model.legacy,model.frame,model.sample_cache=old,frame,None
    model.size=3045
    model.basis=copy(old.basis)
    model.basis.extra=[*old.basis.extra,*native]
    model.s=copy(old.s)
    model.s.basis,model.s.size=model.basis,model.size+2
    model.s.xrest=np.zeros(model.s.size)
    model.s._last=None
    actual=np.vstack((model.pose_rows(model.registration_weights,model.grid.yr[0]),coords.column.union.angular.material_rows(model)))
    registered=np.column_stack((np.vstack((old.gauge,old.observables)),rows))
    require(np.max(abs(actual-registered))<1e-8,'Different eight physical rows')
    model.gauge,model.observables=registered[:6],registered[6:]
    model._reference=np.block([[old._reference,B],[B.T,Q]])
    return model


def frames(model,oldsolver,rows,B,Q):
    old=oldsolver.s
    H=old._reference
    off,A=model.projected_equator(0.)
    off0,A0,*_,D0,_=oldsolver.control(0.,True)
    require(np.max(abs(A[:,:3009]-A0))<1e-9 and np.max(abs(off-off0))<1e-9,'Changed fixed harmonics')
    def extend(oldW,K,J):
        F,T,test=mid.constrained_frame(H,oldW,K,J,B,Q)
        require(test['whitening_error']<1e-5 and test['old_to_new_natural_cross']<1e-5 and
                test['constraint_error']<1e-8 and min(test['natural_schur_eigenvalues'])>=-test['numerical_resolution'],
                'Unresolved or inconsistent natural coordinate construction')
        new=np.block([[oldW,F],[np.zeros((36,oldW.shape[1])),T]])
        return new,test
    D,section=extend(D0,np.vstack((old.gauge,A0)),np.vstack((rows[:6],A[:,3009:])))
    W,body=extend(oldsolver.W,old.gauge,rows[:6])
    return off,A,D,W,dict(fixed_C_S=section,six_pose=body)


def observe(model,off,A,D,W,x,g,row,obs):
    C,S=off+A@x
    JW=A@W
    proj=D.T@g
    lag=-np.linalg.solve(JW@JW.T,JW@(W.T@g))
    lift=W@np.linalg.pinv(JW)
    pose=float(np.max(abs(model.gauge@x)))
    error=float(max(abs(C-row['target_mm']),abs(S)))
    return dict(obs,C_mm=float(C),S_mm=float(S),pose_error=pose,constraint_error_mm=error,
        C_reaction_N=float(-lag[0]),S_constraint_reaction_N=float(lift[:,1]@g),
        torque_Nm=float((2*S*lag[0]-2*C*lag[1])/1000),projected_inf=float(np.max(abs(proj))),
        projected_l2=float(np.linalg.norm(proj)),prior_3001_inf=float(np.max(abs(proj[:3001]))),
        added_inf=float(np.max(abs(proj[3001:]),initial=0.)),qualified=bool(np.max(abs(proj))<=radial.GATE and
        max(error,pose)<=1e-8 and obs['min_area_ratio']>0 and model.strains(x)['registration_min_eigen_mm2']>0))


def resume(a,p,contract,tmp):
    if not a.resume:return
    path,mf=mid.history.manifest_for(a,a.resume)
    require(mf['script_sha256']==radial.sha(Path(__file__)) and a.plan_sha in mf['job']['args'],
            'Different fixed-half source on resume')
    keep=[n for n in mf['outputs'] if n in ('identity.json','natural_cross.npz') or n.startswith(('correction/','sources/'))]
    root,proof=mid.archived.archive.fetch_members(a,a.resume,keep,tmp)
    require(json.loads((root/'identity.json').read_bytes())['contract']==contract,'Different current fixed section')
    for name in keep:
        if name!='identity.json':
            mid.history.copy_member(root,a,name,proof['members'][name])


class NaturalInverse:
    def __matmul__(self,z):return z.copy()


def work(a,p,tmp):
    source=measure.document(a,p['original_measurement_plan'])
    report=measure.document(a,p['measured_work'])
    require(all(radial.sha(a.base/n)==h for n,h in {**source['operators'],**p['operators']}.items()) and
            not report['full_expanded_stationarity_assessed'] and report['h_mm']==.2 and report['degree']==0,
            'Changed physical source or registered operator')
    x0,g0,wit,point,ident=measure.original_field(a,source,tmp)
    old,solver,rules,reference=old_model(a,source,tmp)
    frame,ids,corr,fr=measure.frame(a,source,tmp,old)
    check_names=('original_coordinate_indices','canonical_centers_sha256','transformation_sha256')
    require(all(fr[k]==report['measured_native_chart'][k] for k in check_names) and
            max(measure.max_relative(u,v) for u,v in zip(measure.sampled_jets(old,x0),wit['jets'],strict=True))<1e-9 and
            radial.digest(x0)==report['x_sha256'] and all(report['source_results'][k]['source']['rule']==r.meta
                for k,r in zip(('G3','G5'),rules,strict=True)), 'Different physical field, rules or midpoint chart')
    g,feasible=received(a,p,tmp,report,g0)
    rows,_,_,_=mid.angles.native_rows(old.canonical,frame)
    for k in g:
        previous=np.asarray(report['source_results'][k]['feasible_current_work'])
        require(measure.max_relative(previous,g[k][3009:]+corr.T@g0[k][ids])<=1e-10,'Constraint reaction changed the measured new works')
    contract=half.screen.signature([a.plan_sha,report['contract'],radial.digest(x0),reference['old_matrix_sha256']])
    resume(a,p,contract,tmp)
    radial.save(a.out/'identity.json',dict(contract=contract,original_field=radial.digest(x0),old_source=report['contract'],
               old_matrix=reference,source_dimensions=[3009,36],fixed_amplitude_mm=point['controls']['target_mm']))
    B,probe,actual=cross(a,old,rules[0],frame,contract)
    # #207 accumulated the midpoint square after adding eight physical
    # compensation columns. Remove those measured cross terms on both sides.
    H=old._reference
    cross_c=corr.T@B[ids]
    Q=feasible-cross_c-cross_c.T-corr.T@H[np.ix_(ids,ids)]@corr
    pred=np.r_[B@probe,Q@probe]
    residual=float(np.linalg.norm(actual-pred)/max(1.,np.linalg.norm(actual)))
    require(residual<=2e-8,'Different natural cross or recovered raw self block')
    model=combined(old,frame,rows,B,Q)
    off,A,D,W,condition=frames(model,solver,rows,B,Q)
    mid.checkpoint(a.out/'measured_joint_frame.npz',contract=contract,original_matrix_sha256=reference['old_matrix_sha256'],
        cross=B,self_block=Q,old_and_new_fixed_dimension=np.array([3001,D.shape[1]]),
        fixed_old=D[:3009,3001:],fixed_new=D[3009:,3001:],pose_old=W[:3009,3003:],pose_new=W[3009:,3003:])
    physical=np.r_[x0,np.zeros(36)]
    qs={t:coords.column.Source(model,r,a,contract) for t,r in zip(('G3','G5'),rules,strict=True)}
    progress=a.out/'correction/progress.json'
    if progress.is_file():
        rec=json.loads(progress.read_bytes())
        require(rec['contract']==contract,'Different fixed-half iteration')
        x,gg,E,start=correct.resume_state(a,rec)
    else:
        x=physical
        gg=g['G3']
        E=1000*point['source']['G3']['total_J']
        start=0
        rec=dict(contract=contract,history=[])
        correct.checkpoint(a,rec,x,gg,E,start)
    target=point['controls']
    baseline={}
    energies=('total_J','membrane_J','bending_J','min_area_ratio','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs')
    for tag in g:
        baseline[tag]={k:point['source'][tag][k] for k in energies}
        baseline[tag]['maximum_surface_abs']=max(baseline[tag]['quadrature_exterior_abs'],baseline[tag]['quadrature_interior_abs'])
    same_field={tag:observe(model,off,A,D,W,physical,force,target,baseline[tag]) for tag,force in g.items()}
    feasible_cols=np.vstack((np.zeros((3009,36)),np.eye(36)))
    feasible_cols[ids,:]=corr
    HZ=model._reference@feasible_cols
    residuals=feasible_cols-D@(D.T@HZ)
    remaining=feasible_cols.T@HZ-(D.T@HZ).T@(D.T@HZ)
    radial.save(a.out/'same_field_full_midpoint_source_projection.json',dict(
        contract=contract,x_sha256=radial.digest(physical),old_physical_x_sha256=radial.digest(x0),
        original_3001_and_all_resolved_source= same_field,natural_chart=condition,
        physical_midpoint_schur_reconstruction_remainder=np.diag(remaining).tolist(),
        residual_work={tag:(residuals.T@force).tolist() for tag,force in g.items()},
        natural_cross_relative_source_action=residual,comparison_rule='same fixed C/S and six pose constraints'))
    inv=NaturalInverse()
    for i in range(start,start+81):
        old_field=np.array_equal(x,physical)
        pose=max(np.max(abs(model.gauge@x)),np.max(abs(off+A@x-[target['target_mm'],0.])))
        require(pose<=1e-8,'Actual iterate left the fixed C/S section')
        projected=D.T@gg
        if np.max(abs(projected))<=radial.GATE:
            final={}
            for tag,q in qs.items():
                if old_field:
                    obs=baseline[tag]
                    force=g[tag]
                    origin=dict(old_gradient_sha256=radial.digest(g0[tag]),actual_36_work_file=p['members'][tag+'_new_work.npz'])
                else:
                    obs,force,_=q.evaluate(x)
                    origin=q.latest
                final[tag]=observe(model,off,A,D,W,x,force,target,obs)
                final[tag]['actual_gradient_source']=origin
            comparisons={tag:half.joint.comparisons(point['source'][tag],value) for tag,value in final.items()}
            pair=half.joint.comparisons(final['G3'],final['G5'])
            radial.save(a.out/'H020_half0_complete_midpoint_response.json',dict(contract=contract,rule_sources=final,
                original_x_sha256=radial.digest(x0),measured_field=rec['field'],fixed_C_mm=target['target_mm'],
                geometric_reconstruction=fr,old_and_new_natural_chart=condition,natural_block_action_relative=residual,
                block_archive='measured_joint_frame.npz',old_to_new=comparisons,between_rules=pair,
                source_stationarity=all(row['qualified'] for row in final.values()),correction_iterations=i,
                old_field_reused=old_field,registered_native_and_source_midpoints=36,
                all_old_square_entries_reused=True,new_deformed_spectrum=False))
            return
        if i==start+80 or time.monotonic()>=a.deadline:
            raise TimeoutError('Saved the accepted fixed-half iterate')
        step,log,stop=correct.krylov.krylov(qs['G3'],x,D,projected,inv,a.deadline)
        success=False
        for name,dz in [('current_G3',step),('natural',-projected)]:
            if dz is None:continue
            slope=float(projected@dz)
            if not np.isfinite(slope) or slope>=0:continue
            dx=D@dz
            for t in .5**np.arange(18):
                trial=x+t*dx
                obs,newg,_=qs['G3'].evaluate(trial)
                v=1000*obs['total_J']
                static=observe(model,off,A,D,W,trial,newg,target,obs)
                decrease=v<E and v<=E+1e-4*t*slope
                tiny=abs(v-E)<=5e-12*max(1.,abs(E)) and static['projected_inf']<np.max(abs(projected))
                if obs['min_area_ratio']>0 and static['pose_error']<=1e-8 and static['constraint_error_mm']<=1e-8 and model.strains(trial)['registration_min_eigen_mm2']>0 and (decrease or tiny):
                    rec['history'].append(dict(iteration=i,step=float(t),energy_J=v/1000,source_slope=slope,
                        search=name,physical_actions=log,search_status=stop))
                    x,gg,E=trial,newg,v
                    correct.checkpoint(a,rec,x,gg,E,i+1)
                    success=True
                    break
            if success:break
        if not success:
            rec['stop']='source line search exhausted'
            radial.save(progress,rec)
            return


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    for name in ('cache','grid-dir','plan','out'):ap.add_argument('--'+name,type=Path,required=True)
    ap.add_argument('--plan-sha',required=True);ap.add_argument('--resume');ap.add_argument('--minutes',type=float,default=265.)
    a=ap.parse_args()
    require(radial.sha(a.plan)==a.plan_sha,'Different fixed-half registration')
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
            a.tmp=Path(tmp);work(a,json.loads(a.plan.read_bytes()),a.tmp)
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(type=type(exc).__name__,reason=str(exc)))
        raise
