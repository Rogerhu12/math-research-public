"""Refine the two surface peaks at the measured H.4 zero-degree fixed half amplitude."""
from copy import copy
import json
from pathlib import Path
import subprocess
import time
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np

import amplitude_H150_actual_half_material_source_axes_4f20805d as axes
import H020_fixed_half_zero_complete_phase_midpoint_section_4f20805d as joint
import amplitude_H060_joint_half_from_measured_natural_cross_4f20805d as held

mid, measure, correct = joint.mid, joint.measure, joint.correct
native, survey, radial, require = held.native, held.joint.survey, held.radial, held.require
read = measure.document


def recover(a,p,tmp):
    path,sha=p['joint_manifest']
    dest=a.base/path
    if not dest.exists():
        import hashlib
        raw=subprocess.check_output(['git','show',p['joint_publication']+':./'+path],cwd=a.base)
        require(len(raw)==p['manifest_bytes'] and hashlib.sha256(raw).hexdigest()==sha,
                'Different archived source manifest')
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_bytes(raw)
    manifest=read(a,p['joint_manifest'])
    root,proof=native.archive.fetch_members(a,p['joint_source'],list(p['joint_members']),tmp)
    require(manifest['solver_step']=='success' and proof['receipt_sha256']==sha and
            proof['members']==p['joint_members'] and manifest['case']==p['joint_source'].split('/')[2] and
            (root/(p['joint_source'].split('/')[3]+'.zip')).stat().st_size==p['joint_archive_bytes'],
            'Different measured source archive')
    point=json.loads((root/'fields/a0/result.json').read_bytes())
    identity=json.loads((root/'joint_identity.json').read_bytes())
    field=point['field']
    require(point['degree']==0 and point['controls']==dict(degree=0,target_mm=p['fixed_amplitude_mm']) and
            identity['h_mm']==.4 and point['source_stationarity_pass'] and
            field['x_sha256']==p['x_sha256'] and identity['physical_dimension']==3009 and
            identity['fixed_amplitude_directions']==3001 and identity['contract']==p['joint_contract'] and
            point['contract']==p['point_contract'],
            'Different stationary fixed-amplitude field')
    with np.load(root/field['member'],allow_pickle=False) as z:
        x=z['x'].copy()
        require(str(z['contract'])==point['contract'] and int(z['iteration'])==field['iteration'] and
                x.shape==(3009,) and radial.digest(x)==field['x_sha256'],'Different physical coefficients')
    with np.load(root/(field['member'][:-4]+'-witness.npz'),allow_pickle=False) as z:
        witness=z['jets'].copy()
    gradients={}
    for tag,count in (('G3',328),('G5',556)):
        row=point['source'][tag]
        reg=row['archive']
        with np.load(root/reg['file'],allow_pickle=False) as z:
            g=z['gradient'].copy()
            require(reg['field_sha256']==field['x_sha256'] and reg['blocks']==int(z['done'])==count and
                    str(z['signature'])==reg['source_sha256'] and reg['sha256']==p['joint_members'][reg['file']]
                    and g.shape==(3009,) and radial.digest(g)==reg['joined_gradient_sha256'] and
                    row['all_three_stationarity_pass'],'Different original gradient or coverage: '+tag)
        gradients[tag]=g
    return point,identity,x,witness,gradients


def original_model(a,p,tmp,identity,point):
    phys=read(a,p['half_physical_plan'])
    base=read(a,phys['screen_plan'])
    require(phys['h_mm']==.4 and base['size']=='H150' and
            all(radial.sha(a.base/n)==v for n,v in {**base['operators'],**phys['operators']}.items()),
            'Different half-amplitude mechanics sources')
    screen=axes.screen
    proto,rules,(om,ob),(cm,cb),structure,geometry=screen.geometry(a,base,tmp)
    files,previous,result=axes.source(a,phys,tmp)
    axes.geometry_replay(a,proto,ob,geometry,previous['geometry'])
    label='H150_h040-a0-i12'
    group,=[g for g in base['groups'] if label in g['points']]
    only=dict(group,points={label:group['points'][label]})
    parent=screen.load_group(a,only,proto.legacy,rules,structure,tmp)[label]
    require(parent['producer']==point['parent']['producer'] and parent['point_sha256']==point['parent']['point_sha256']
            and parent['d']['field']==point['parent']['field'],'Different original 2985-coordinate field')
    records=result['G3_blocks']
    order=sorted(previous['fields'])
    with np.load(files/'prefix/G3.npz',allow_pickle=False) as z:
        sig=screen.signature([previous['contract'],rules[0].meta,order,[k in records['legacy_vectors_reused'] for k in order]])
        require(records['archive_sha256']==radial.sha(files/'prefix/G3.npz') and records['rule']==rules[0].meta and
                records['same_field_source_blocks']==int(z['done'])==328 and str(z['contract'])==sig,
                'Changed original membrane and bending cross tensors')
        bank={k:z[k].copy() for k in ('forward','reverse','actions')}
    gm,_=screen.assembled(om,cm,bank,0,proto.canonical_indices)
    gb,_=screen.assembled(ob,cb,bank,1,proto.canonical_indices)
    h=phys['h_mm']
    H=h*gm+h**3*gb
    Hc=h*cm+h**3*cb
    require(radial.digest(H)==identity['joint_matrix_sha256']==p['joint_matrix_sha256'] and
            radial.digest(Hc)==identity['canonical_matrix_sha256'],'Changed H.4 natural references')
    del gm,gb,cm,cb,bank,Hc
    legacy,legacy_solver,_=screen.path.shared.make_solvers(proto.legacy,h,om,ob)
    require(radial.digest(legacy._reference)==identity['old_matrix_sha256'],'Changed original H.4 legacy reference')
    material=screen.path.geom.material
    model=material(proto,h)
    model.legacy=legacy
    model.canonical=material(proto.canonical,h)
    model.canonical.parent.legacy_parent=material(model.canonical.parent.legacy_parent,h)
    axes.natural.extend(model,H,legacy_solver)
    require(model.size==3009 and len(model.basis.extra)==39 and
            np.array_equal(model.canonical_indices,np.arange(15,39)), 'Different original physical basis')
    solver=radial.PathSolver(model,SimpleNamespace(stationarity=radial.GATE,maxiter=0))
    return model,solver,rules,np.r_[parent['x'],np.zeros(24)],parent['d']


def exterior(block,sign,y):
    _,_,strain,curvature=block.forms_at(y)
    aa,ab,bb=strain-sign*block.h*curvature/2
    mean=.5*(block.s.ai[0]*aa+2*block.s.ai[1]*ab+block.s.ai[2]*bb)
    radius=np.sqrt(np.maximum(0.,mean**2-block.s.detai*(aa*bb-ab**2)))
    return abs(mean)+radius


def update_location(record,index,values,grid,chart,side):
    i,j=np.unravel_index(np.argmax(values),values.shape)
    peak=float(values[i,j])
    if peak>record[index,0]:
        record[index]=[peak,0 if chart=='shoulder' else 1,side,float(grid.q[i]),float(grid.u[j])]


def source_blocks(a,model,x,old_x,gradient,rule,F,probe,contract):
    tag='G'+str(rule.meta['order'])
    tasks=mid.blocks.spans(rule)
    total=len(tasks)
    require(total==(328 if tag=='G3' else 556),'Changed source coverage')
    file=a.out/'sources'/(tag+'_increment.npz')
    file.parent.mkdir(parents=True,exist_ok=True)
    sig=survey.nested.signature([contract,rule.meta,radial.digest(x),radial.digest(old_x),radial.digest(gradient)])
    cumulative=dict(peaks=np.full((6,5),-1.),work=np.zeros(36),witness=np.zeros(2),energy=np.zeros(2))
    if tag=='G3':
        cumulative.update(cross=np.zeros((3009,36)),self_block=np.zeros((36,36)),action=np.zeros(3045))
    begin=0
    if file.is_file():
        with np.load(file,allow_pickle=False) as z:
            begin=int(z['done'])
            require(str(z['contract'])==sig and 0<=begin<=total,'Different material cursor')
            for n,expected in cumulative.items():
                require(z[n].shape==expected.shape and np.isfinite(z[n]).all(),'Invalid prefix '+n)
                cumulative[n]=z[n].copy()
    ids=[int(np.argmax(abs(gradient[:2970]))),2970+int(np.argmax(abs(gradient[2970:])))]
    unit=np.zeros((2,3009))
    unit[np.arange(2),ids]=1.
    zero=np.zeros(3009)
    for i,(chart,side,slice_) in enumerate(tasks[begin:],begin+1):
        tile=mid.pieces.ChartBlock(rule,chart,side,slice_)
        original_sample=model.canonical.sample
        history=[]
        def take(*args,**kwargs):
            view=original_sample(*args,**kwargs)
            history.append(view)
            return view
        with patch.object(model.canonical,'sample',take):
            (b,_,sign),=radial.SplitQuadrature(model,tile,False).blocks()
        require(len(history)==1 and b.h==.4 and len(b.basis.extra)==39,'Different H.4 source tile')
        v,error,replay,_=mid.angles.block_columns(model.canonical,history[0],chart,side,F)
        require(max(np.max(error),np.max(replay))<=mid.angles.material.SAMPLER_GATE,'Changed midpoint displacement')
        y,f,wm,wb,_=mid.forces(b,x)
        old_y=b.jets(old_x)
        for side_index,surface_sign in enumerate((sign,-sign)):
            current_peak=exterior(b,surface_sign,y)
            old_peak=exterior(b,surface_sign,old_y)
            for k,quantity in enumerate((old_peak,current_peak,abs(current_peak-old_peak))):
                update_location(cumulative['peaks'],3*side_index+k,quantity,b.grid,chart,side)
        cumulative['work']+=v[:,1:].reshape(36,-1)@f.reshape(-1)
        cumulative['energy'] += [np.sum(wm),np.sum(wb)]
        cumulative['witness']+=np.array([np.vdot(b.basis.apply(q)[1:],f).real for q in unit])
        if tag=='G3':
            right=mid.derivative_layout(v)
            weighted=mid.local_material_tangent(b,zero)@right
            nr,nt=weighted.shape[:2]
            for j in range(36):
                force=weighted[...,j].reshape(nr,nt,5,3).transpose(2,0,1,3)
                cumulative['cross'][:,j]+=b.basis.adj(force)
            cumulative['self_block']+=right.reshape(-1,36).T@weighted.reshape(-1,36)
            ext=copy(b);ext.basis=copy(b.basis);ext.basis.extra=[*b.basis.extra,*v]
            ext.size=3045
            cumulative['action']+=ext.hessian_action(np.zeros(3045))(np.r_[zero,probe])
        if i%8==0 or i==total or time.monotonic()>=a.deadline:
            mid.checkpoint(file,contract=sig,done=i,**cumulative)
            if i<total and time.monotonic()>=a.deadline:
                raise TimeoutError('Saved actual '+tag+' midpoint and surface-location work at '+str(i))
    require(np.max(abs(cumulative['witness']-gradient[ids]))<=1.e-8*max(1.,max(abs(gradient[ids]))),
            'Changed two original derivative witnesses')
    return cumulative,dict(file=str(file.relative_to(a.out)),sha256=radial.sha(file),blocks=total,
                           old_force_sha256=radial.digest(gradient),witness_indices=ids)


def resume(a,contract,tmp):
    if not a.resume:
        return
    path,m=survey.history.manifest_for(a,a.resume)
    require(m['script_sha256']==radial.sha(Path(__file__)) and a.plan_sha in m['job']['args'],
            'Different measured 0-degree half-field continuation')
    names=[n for n in m['outputs'] if n=='identity.json' or n.startswith(('sources/','correction/'))]
    root,proof=native.archive.fetch_members(a,a.resume,names,tmp)
    require(proof['receipt_sha256']==radial.sha(path) and
            json.loads((root/'identity.json').read_bytes())['contract']==contract,'Different existing material section')
    for n in names:
        if n!='identity.json':
            survey.history.copy_member(root,a,n,proof['members'][n])


def describe_peaks(values):
    def row(item):
        v,chart,side,q,u=item
        return dict(magnitude=float(v),chart='shoulder' if chart==0 else 'cap',side=int(side),
                    material_coordinate=float(q),azimuth_radians=float(u))
    return dict(zip(('old_2985','stationary_3009','maximum_pointwise_difference'),
                    [row(v) for v in values],strict=True))


def correct_field(a,model,off,A,D,W,x,g,point,record,rules,contract,remainder):
    initial=np.r_[x,np.zeros(36)]
    target=point['controls']
    saved=a.out/'correction/progress.json'
    qs={k:joint.coords.column.Source(model,r,a,contract) for k,r in zip(('G3','G5'),rules,strict=True)}
    if saved.exists():
        rec=json.loads(saved.read_bytes())
        require(rec['contract']==contract,'Changed correction')
        current,force,E,first=correct.resume_state(a,rec)
    else:
        current=initial
        force=g['G3']
        E=1000.*point['source']['G3']['total_J']
        first=0
        rec=dict(contract=contract,history=[],source='G3')
        correct.checkpoint(a,rec,current,force,E,first)
    for i in range(first,first+a.max_steps+1):
        rule=rec['source']
        P=D.T@force
        if np.max(abs(P))<=radial.GATE:
            results={}
            forces={}
            same=np.array_equal(current,initial)
            for tag in ('G3','G5'):
                if same:
                    obs=point['source'][tag]
                    actual=g[tag]
                    origin=record[tag]
                else:
                    obs,actual,_=qs[tag].evaluate(current)
                    origin=qs[tag].latest
                results[tag]=joint.observe(model,off,A,D,W,current,actual,target,obs)
                results[tag]['current_force_provenance']=origin
                forces[tag]=actual
            interested=all(v['qualified'] for v in results.values())
            result=dict(contract=contract,degree=0,h_mm=.4,target_C_mm=target['target_mm'],
                actual_field=rec['field'],measured_sources=results,measured_fixed_directions=D.shape[1],
                physical_coefficients=model.size,source_stationarity_on_resolved_section=interested,
                full_3037_source_stationarity=interested if D.shape[1]==3037 else None,
                unresolved_direction_work_N_mm={tag:(remainder.T@force).tolist() for tag,force in forces.items()},
                source_stationarity=interested if D.shape[1]==3037 else None,
                held_and_midpoint_comparison={k:held.joint.comparisons(point['source'][k],v)
                    for k,v in results.items()},between_two_integrations=held.joint.comparisons(results['G3'],results['G5']),
                original_field_reused=same,correction_iterations=i,displacement_spaces=[3009,3045],
                current_source=rule,scope='This material comparison concerns the measured zero-phase fixed half amplitude.')
            radial.save(a.out/'H040_half0_material_midpoint_responses.json',result)
            if interested or rule=='G5' or results['G5']['qualified']:
                return
            # Only use the measured G5 objective if that rule detects a remaining first variation.
            rec['source']=rule='G5'
            force=forces[rule]
            P=D.T@force
            E=1000.*results[rule]['total_J']
            correct.checkpoint(a,rec,current,force,E,i)
        if i==first+a.max_steps or time.monotonic()>=a.deadline:
            raise TimeoutError('Saved the actual accepted iterate')
        step,log,stop=correct.krylov.krylov(qs[rule],current,D,P,joint.NaturalInverse(),a.deadline)
        moved=False
        for name,dz in [('current_'+rule,step),('natural',-P)]:
            if dz is None:
                continue
            slope=float(P@dz)
            if not np.isfinite(slope) or slope>=0:
                continue
            dx=D@dz
            for t in .5**np.arange(18):
                trial=current+t*dx
                obs,newg,_=qs[rule].evaluate(trial)
                value=1000.*obs['total_J']
                state=joint.observe(model,off,A,D,W,trial,newg,target,obs)
                normal=value<E and value<=E+1.e-4*t*slope
                roundoff=abs(value-E)<=5.e-12*max(1.,abs(E)) and state['projected_inf']<np.max(abs(P))
                if obs['min_area_ratio']>0 and max(state['pose_error'],state['constraint_error_mm'])<=1.e-8 and model.strains(trial)['registration_min_eigen_mm2']>0 and (normal or roundoff):
                    rec['history'].append(dict(iteration=i,rule=rule,step=float(t),energy_J=value/1000.,
                        slope_Nmm=slope,search=name,real_actions=log,search_status=stop))
                    current,force,E=trial,newg,value
                    correct.checkpoint(a,rec,current,force,E,i+1)
                    moved=True
                    break
            if moved:
                break
        if not moved:
            rec['stop']='source line search exhausted'
            radial.save(saved,rec)
            return


def work(a,p,tmp):
    require(p['size']=='H150' and p['h_mm']==.4 and p['phase_degree']==0 and
            all(radial.sha(a.base/n)==v for n,v in p['operators'].items()),'Changed material/source implementation')
    point,identity,x,witness,g0=recover(a,p,tmp)
    old,solver,rules,old_x,original=original_model(a,p,tmp,identity,point)
    require(max(measure.max_relative(u,v) for u,v in zip(measure.sampled_jets(old,x),witness,strict=True))<1.e-9,
            'Different six physical jets of the measured field')
    F,_,_,_=measure.frame(a,p,tmp,old)
    rows,_,_,_=mid.angles.native_rows(old.canonical,F)
    probe=np.sin(.39*np.arange(1,37));probe/=np.linalg.norm(probe)
    contract=survey.nested.signature([a.plan_sha,identity['contract'],point['contract'],radial.digest(x),
                                      radial.digest(old_x),p['frame_members'],[r.meta for r in rules]])
    resume(a,contract,tmp)
    radial.save(a.out/'identity.json',dict(contract=contract,old_x_sha256=original['field']['x_sha256'],
                measured_x_sha256=radial.digest(x),new_material_angles_deg=mid.angles.DEGREES.tolist(),
                original_C_mm=point['controls']['target_mm'],source_rules=[r.meta for r in rules]))
    data,records,force,locations={},{},{},{}
    for tag,r in zip(('G3','G5'),rules,strict=True):
        result,records[tag]=source_blocks(a,old,x,old_x,g0[tag],r,F,probe,contract)
        energies=np.array([point['source'][tag]['membrane_J'],point['source'][tag]['bending_J']])
        require(np.allclose(result['energy']/1000.,energies,rtol=1.e-8,atol=1.e-12) and
                all(abs(result['peaks'][j,0]-ref[key])<1.e-10 for j,ref,key in
                    ((0,original[tag],'quadrature_exterior_abs'),(1,point['source'][tag],'quadrature_exterior_abs'),
                     (3,original[tag],'quadrature_interior_abs'),(4,point['source'][tag],'quadrature_interior_abs'))),
                'Changed physical coordinates or inner/outer surface orientation')
        data[tag]=result
        locations[tag]=dict(exterior=describe_peaks(result['peaks'][:3]),interior=describe_peaks(result['peaks'][3:]))
        force[tag]=np.r_[g0[tag],result['work']]
        radial.save(a.out/'measured_inner_outer_peak_locations.json',
                    dict(contract=contract,degree=0,h_mm=.4,old_x=original['field']['x_sha256'],
                         joined_x=radial.digest(x),locations=locations,source=records))
    actual=data['G3']
    full_B=actual['cross']
    Q=actual['self_block']
    require(np.max(abs(Q-Q.T))<=1e-8*max(1.,np.max(abs(Q))),'Different transposed midpoint self-block actions')
    Q=(Q+Q.T)/2
    prediction=np.r_[full_B@probe,Q@probe]
    err=np.linalg.norm(actual['action']-prediction)/max(1.,np.linalg.norm(actual['action']))
    require(err<=2.e-8,'Different assembled full natural action on these physical directions')
    new=joint.combined(old,F,rows,full_B,Q)
    off,A,D,W,cond=joint.frames(new,solver,rows,full_B,Q)
    state=np.r_[x,np.zeros(36)]
    native_rows=np.vstack((old.gauge,old.observables))
    scales=np.linalg.norm(native_rows,axis=1)
    from scipy.linalg import qr
    selected=qr(native_rows/scales[:,None],mode='economic',pivoting=True)[2][:8]
    basis=np.vstack((np.zeros((3009,36)),np.eye(36)))
    basis[selected]=-np.linalg.solve(native_rows[:,selected],rows)
    require(np.max(abs(np.vstack((new.gauge,A))@basis))<1.e-8,'Changed eight-row candidate displacements')
    HZ=new._reference@basis
    remainder=basis-D@(D.T@HZ)
    measured={k:joint.observe(new,off,A,D,W,state,f,point['controls'],point['source'][k]) for k,f in force.items()}
    radial.save(a.out/'starting_midpoint_source_projection.json',dict(contract=contract,actual_source=records,
        geometric_transform_sha256=radial.digest(F['transform']),fixed_and_body=cond,
        unrepresented_work_by_physical_midpoint={k:(remainder.T@v).tolist() for k,v in force.items()},
        raw_natural_remainder_diagonal=np.diag(remainder.T@(new._reference@remainder)).tolist(),
        actual_old_x=radial.digest(x),G3_full_reference_action_relative=float(err),
        home_wall_archived_cross_rows=0,computed_cross_shape=[3009,36],reference_self_shape=[36,36],
        embedded_field=measured,registered_native_midpoints=36))
    cache=None
    try:
        try:
            cache=correct.transport.MappedSampleCache(new,dict(contract=contract,size=3045),
                                        parent=a.grid_dir,audit_path=a.out/'mapped_samples.json')
            cache.original=new.uncached_sample
            new.sample_cache=cache
        except OSError as e:
            radial.save(a.out/'cache_unavailable.json',dict(reason=str(e)))
        correct_field(a,new,off,A,D,W,x,force,point,records,rules,contract,remainder)
    finally:
        new.sample_cache=None
        if cache is not None:
            cache.close()


if __name__=='__main__':
    native.bind(held.joint.main,run=work)()
