"""Measure fixed-half fields at their own phases on a common refined material chart."""
from copy import copy
from io import BytesIO
import json
from pathlib import Path
import time
from types import SimpleNamespace
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np

import H020_fixed_half_zero_complete_phase_midpoint_section_4f20805d as joint
import amplitude_H060_joint_half_from_measured_natural_cross_4f20805d as held
import receive_original_low30_and_fixed_half_source_results_4f20805d as received

half, measure, mid, correct = joint.half, joint.measure, joint.mid, joint.correct
radial, require = joint.radial, joint.require
document = measure.document


def old_model(a,p,tmp):
    phys=document(a,p['half_physical_plan'])
    base=document(a,phys['screen_plan'])
    require(phys['h_mm']==p['h_mm'] and base['size']=='H150' and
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




def archive_fields(a, p, group, tmp):
    packet=group['archive']
    file=tmp/(str(packet['archive_id'])+'.zip')
    received.source.archive_download(packet,file)
    fields={}
    with ZipFile(file) as z:
        require(len(z.namelist())==len(set(z.namelist())), 'Duplicate source archive member')
        identity=json.loads(z.read('joint_identity.json'))
        result=json.loads(z.read('joint_results.json'))
        require(identity['contract']==result['contract']==p['original_contract'] and
                identity['h_mm']==p['h_mm'] and identity['physical_dimension']==3009 and
                identity['fixed_amplitude_directions']==3001 and
                identity['joint_matrix_sha256']==p['accepted_joint_matrix_sha256'],'Different half-field reference')
        for entry in group['fields']:
            degree=entry['degree']
            stem='fields/a'+str(degree)+'/'
            key='H150_h%03d-a%d-i12'%(round(100*p['h_mm']),degree)
            row=result['assessed'][key]
            raw=z.read(stem+'result.json')
            doc=json.loads(raw)
            require(received.source.digest(raw)==entry['document_sha256']==row['document_sha256']
                and entry['x_sha256']==row['x']==doc['field']['x_sha256']
                and entry['previous_x_sha256']==doc['parent']['field']['x_sha256']
                and row['stationary_at_both_rules'] and doc['source_stationarity_pass']
                and doc['degree']==doc['controls']['degree']==degree
                and doc['controls']['target_mm']==p['fixed_C_mm'],'Different old stationary field or material angle')
            point=doc['field']
            received.field_state(z,point,doc['contract'],3009)
            with np.load(BytesIO(z.read(point['member'])),allow_pickle=False) as saved:
                x=saved['x'].copy()
            progress=json.loads(z.read(stem+'progress.json'))
            witness=progress['sample_witness']
            require(progress['contract']==doc['contract'] and progress['field']==point and
                witness['x_sha256']==point['x_sha256'] and witness['file']==point['member'][:-4]+'-witness.npz',
                'Different final six-jet witness')
            raw=z.read(witness['file'])
            require(received.source.digest(raw)==witness['sha256'],'Changed field witness')
            with np.load(BytesIO(raw),allow_pickle=False) as saved:
                values={k:saved[k].copy() for k in ('cs','pose','jets')}
            gradients={}
            for label,count in (('G3',328),('G5',556)):
                source=doc['source'][label]
                ar=source['archive']
                raw=z.read(ar['file'])
                require(ar['field_sha256']==point['x_sha256'] and received.source.digest(raw)==ar['sha256']
                        and ar['joined_gradient_sha256']==entry['gradient_sha256'][label]
                        and source['all_three_stationarity_pass'],'Different direct physical gradient')
                with np.load(BytesIO(raw),allow_pickle=False) as saved:
                    grad=saved['gradient'].copy()
                    require(grad.shape==(3009,) and int(saved['done'])==ar['blocks']==count and
                        str(saved['signature'])==ar['source_sha256'] and radial.digest(grad)==ar['joined_gradient_sha256'],
                        'Different source rule, cumulative coverage or gradient')
                gradients[label]=grad
            fields[degree]=dict(x=x,doc=doc,witness=values,g=gradients)
    file.unlink()
    return fields


def existing_border(a,p,tmp):
    if 'natural_archive' not in p:
        return None
    receipt=document(a,p['completed_border_read'])
    reg=p['natural_archive']
    archive=tmp/'measured_natural_border.zip'
    received.source.archive_download(reg,archive)
    with ZipFile(archive) as z:
        data=z.read('measured_joint_frame.npz')
        require(received.source.digest(data)==p['border_file_sha256'] and
                receipt['contract']==p['border_contract'] and receipt['all_old_square_entries_reused'] and
                receipt['old_and_new_natural_chart']['fixed_C_S']['rank']==36 and
                receipt['natural_block_action_relative']<=2e-8,'Different original physical natural border')
        with np.load(BytesIO(data),allow_pickle=False) as vals:
            require(str(vals['contract'])==p['border_contract'] and
                    str(vals['original_matrix_sha256'])==p['accepted_joint_matrix_sha256'] and
                    np.array_equal(vals['old_and_new_fixed_dimension'],[3001,3037]),'Different stored natural frame')
            output={k:vals[k].copy() for k in ('cross','self_block','fixed_old','fixed_new','pose_old','pose_new')}
    archive.unlink()
    require(output['cross'].shape==(3009,36) and output['self_block'].shape==(36,36)
            and np.isfinite(output['cross']).all() and np.isfinite(output['self_block']).all(),
            'Different physical cross or self block')
    return output


def restore(a,contract,tmp):
    if not a.resume:
        return
    path,m=mid.history.manifest_for(a,a.resume)
    require(m['script_sha256']==radial.sha(Path(__file__)) and a.plan_sha in m['job']['args'],
            'Different midpoint-field continuation')
    names=[n for n in m['outputs'] if n=='identity.json' or n.startswith(('shared_sources/','angles/'))]
    root,proof=mid.archived.archive.fetch_members(a,a.resume,names,tmp)
    require(proof['receipt_sha256']==radial.sha(path) and json.loads((root/'identity.json').read_bytes())['contract']==contract,
            'Different fixed controls or source chart')
    for name in names:
        if name!='identity.json':
            mid.history.copy_member(root,a,name,proof['members'][name])


def peak(b,y,sign,quantity):
    _,_,e,k=b.forms_at(y)
    form=e if quantity=='middle' else e-sign*(b.h/2)*k
    aa,ab,bb=form
    m=.5*(b.s.ai[0]*aa+2*b.s.ai[1]*ab+b.s.ai[2]*bb)
    return abs(m)+np.sqrt(np.maximum(0.,m*m-b.s.detai*(aa*bb-ab*ab)))


def measurements(a,p,model,fields,frame,rule,need_border,contract):
    tag='G'+str(rule.meta['order'])
    degrees=p['degrees']
    count=len(degrees); geometry=need_border and tag=='G3'
    terms=mid.blocks.spans(rule)
    total=len(terms)
    require(total==(328 if tag=='G3' else 556),'Changed original source quadrature')
    record=a.out/'shared_sources'/(tag+'.npz')
    record.parent.mkdir(parents=True,exist_ok=True)
    sig=half.screen.signature([contract,rule.meta,geometry])
    sums=dict(work=np.zeros((count,36)),witness=np.zeros((count,2)),
              energy=np.zeros((count,2)),location=np.full((count,5),-1.))
    if geometry:
        sums.update(cross=np.zeros((3009,36)),self_block=np.zeros((36,36)),action=np.zeros(3045))
    begin=0
    if record.exists():
        with np.load(record,allow_pickle=False) as z:
            begin=int(z['done'])
            require(str(z['contract'])==sig and 0<=begin<=total,'Different material-source checkpoint')
            for k,v in sums.items():
                require(z[k].shape==v.shape and np.isfinite(z[k]).all(),'Changed material accumulator '+k)
                sums[k]=z[k].copy()
    test=np.sin(.39*np.arange(1,37)); test/=np.linalg.norm(test)
    zero=np.zeros(3009)
    gradient=[fields[d]['g'][tag] for d in degrees]
    ids=[[int(np.argmax(abs(g[:2970]))),2970+int(np.argmax(abs(g[2970:])))] for g in gradient]
    chosen=np.unique(ids)
    units=np.zeros((len(chosen),3009));units[np.arange(len(chosen)),chosen]=1.
    for i,(chart,side,part) in enumerate(terms[begin:],begin+1):
        if time.monotonic()>=a.deadline:
            raise TimeoutError('Stored midpoint work at '+tag+' source block '+str(i-1))
        tile=mid.pieces.ChartBlock(rule,chart,side,part)
        sample=model.canonical.sample
        views=[]
        def keep(*args,**kw):
            view=sample(*args,**kw);views.append(view);return view
        with patch.object(model.canonical,'sample',keep):
            (b,_,sign),=radial.SplitQuadrature(model,tile,False).blocks()
        require(b.h==p['h_mm'] and len(views)==1 and len(b.basis.extra)==39,'Wrong material tangent source')
        v,err,rep,_=mid.angles.block_columns(model.canonical,views[0],chart,side,frame)
        require(max(np.max(err),np.max(rep))<=mid.angles.material.SAMPLER_GATE,'New physical six jets changed')
        newwork=v[:,1:].reshape(36,-1)
        oldwork=np.array([b.basis.apply(u)[1:].ravel() for u in units])
        for j,d in enumerate(degrees):
            y,f,um,ub,_=mid.forces(b,fields[d]['x'])
            sums['work'][j]+=newwork@f.ravel()
            sums['witness'][j]+=oldwork[np.searchsorted(chosen,ids[j])]@f.ravel()
            sums['energy'][j]+=[um.sum(),ub.sum()]
            values=peak(b,y,sign,p['peak'][str(d)])
            ii,jj=np.unravel_index(np.argmax(values),values.shape)
            if values[ii,jj]>sums['location'][j,0]:
                sums['location'][j]=[values[ii,jj],0 if chart=='shoulder' else 1,side,b.grid.q[ii],b.grid.u[jj]]
        if geometry:
            right=mid.derivative_layout(v)
            tangent=mid.local_material_tangent(b,zero)@right
            nr,nt=tangent.shape[:2]
            for k in range(36):
                sums['cross'][:,k]+=b.basis.adj(tangent[...,k].reshape(nr,nt,5,3).transpose(2,0,1,3))
            sums['self_block']+=right.reshape(-1,36).T@tangent.reshape(-1,36)
            ext=copy(b);ext.basis=copy(b.basis);ext.basis.extra=[*b.basis.extra,*v];ext.size=3045
            sums['action']+=ext.hessian_action(np.zeros(3045))(np.r_[zero,test])
        if i%8==0 or i==total or time.monotonic()>=a.deadline:
            mid.checkpoint(record,contract=sig,done=i,**sums)
    require(begin==total or i==total,'Unfinished material-source sweep')
    for j,d in enumerate(degrees):
        src=fields[d]['doc']['source'][tag]
        key='quadrature_mid_abs' if p['peak'][str(d)]=='middle' else 'quadrature_exterior_abs'
        require(np.allclose(sums['energy'][j]/1000.,[src['membrane_J'],src['bending_J']],rtol=1e-8,atol=1e-12)
                and abs(sums['location'][j,0]-src[key])<1e-10 and
                np.allclose(sums['witness'][j],gradient[j][ids[j]],rtol=1e-8,atol=1e-8),
                'Current physical field, two old derivatives or measured peak changed at '+str(d))
    provenance=dict(member=str(record.relative_to(a.out)),sha256=radial.sha(record),source=rule.meta,
                      block_count=total,original_gradient_witnesses=ids)
    return sums,provenance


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
            result=dict(contract=contract,degree=target['degree'],h_mm=model.h,target_C_mm=target['target_mm'],
                actual_field=rec['field'],measured_sources=results,measured_fixed_directions=D.shape[1],
                physical_coefficients=model.size,source_stationarity_on_resolved_section=interested,
                full_3037_source_stationarity=interested if D.shape[1]==3037 else None,
                unresolved_direction_work_N_mm={tag:(remainder.T@force).tolist() for tag,force in forces.items()},
                source_stationarity=interested if D.shape[1]==3037 else None,
                held_and_midpoint_comparison={k:held.joint.comparisons(point['source'][k],v)
                    for k,v in results.items()},between_two_integrations=held.joint.comparisons(results['G3'],results['G5']),
                original_field_reused=same,correction_iterations=i,displacement_spaces=[3009,3045],
                current_source=rule,scope='This material comparison concerns the measured phase and fixed half amplitude.')
            radial.save(a.out/'material_midpoint_responses.json',result)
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
    require(p['h_mm'] in (.2,.8) and all(radial.sha(a.base/k)==v for k,v in p['operators'].items()),
            'Changed material/source implementation')
    a.tmp=tmp
    fields={}
    for group in p['groups']:
        new=archive_fields(a,p,group,tmp)
        require(not set(fields).intersection(new),'Duplicate physical field')
        fields.update(new)
    require(set(fields)==set(p['degrees']),'Incomplete target field set')
    old,solver,rules,reference=old_model(a,p,tmp)
    frame,selected,corr,fr=measure.frame(a,p,tmp,old)
    rows,_,_,_=mid.angles.native_rows(old.canonical,frame)
    border=existing_border(a,p,tmp)
    contract=half.screen.signature([a.plan_sha,p['original_contract'],p['accepted_joint_matrix_sha256'],
            [radial.digest(fields[d]['x']) for d in p['degrees']],fr['transformation_sha256'],[r.meta for r in rules]])
    restore(a,contract,tmp)
    radial.save(a.out/'identity.json',dict(contract=contract,h_mm=p['h_mm'],degrees=p['degrees'],
        single_natural_reference=reference,field_and_midpoint_chart=fr,source_rules=[r.meta for r in rules]))
    raw={}
    records={}
    for d in p['degrees']:
        item=fields[d]; point=item['doc']; x=item['x']; witness=item['witness']
        controls,pose=measure.original.controls(old,point['controls'],x)
        require(max(measure.max_relative(v,w) for v,w in zip(measure.sampled_jets(old,x),witness['jets'],strict=True))<1e-9
            and np.max(abs(witness['cs']-controls))<1e-9 and np.max(abs(witness['pose']-pose))<1e-8
            and abs(controls[0]-point['controls']['target_mm'])<1e-8 and abs(controls[1])<1e-8,
            'Different field, phase, harmonics or pose at '+str(d))
    for tag,rule in zip(('G3','G5'),rules,strict=True):
        raw[tag],records[tag]=measurements(a,p,old,fields,frame,rule,border is None,contract)
    if border is None:
        val=raw['G3']; B=val['cross']; Q=val['self_block']
        require(np.max(abs(Q-Q.T))<=1e-8*max(1.,np.max(abs(Q))),'Changed natural bilinear form')
        Q=.5*(Q+Q.T)
        test=np.sin(.39*np.arange(1,37));test/=np.linalg.norm(test)
        error=float(np.linalg.norm(np.r_[B@test,Q@test]-val['action'])/max(1.,np.linalg.norm(val['action'])))
        require(error<=2e-8,'Incorrect complete physical natural cross or self block')
    else:
        B,Q=border['cross'],border['self_block']
        error=document(a,p['completed_border_read'])['natural_block_action_relative']
    model=joint.combined(old,frame,rows,B,Q)
    if border is None:
        off0,A0,D,W,probe=joint.frames(model,solver,rows,B,Q)
    else:
        off0,A0=model.projected_equator(0.)
        D0=solver.control(0.,True)[6]
        def reuse(original,upper,lower,constraints):
            extra=np.vstack((border[upper],border[lower]))
            require(extra.shape==(3045,36),'Different archived natural complement')
            action=model._reference@extra
            cross_error=float(np.max(abs(original.T@action[:3009])))
            gram_error=float(np.max(abs(extra.T@action-np.eye(36))))
            gauge_error=float(np.max(abs(constraints@extra)))
            require(cross_error<=1.e-5 and gram_error<=1.e-5 and gauge_error<=1.e-8,
                    'The archived material complement differs from this physical metric or control')
            return np.block([[original,border[upper]],[np.zeros((36,original.shape[1])),border[lower]]]), dict(
                archived_complement=True,retained_cross=cross_error,whitening_error=gram_error,constraint_error=gauge_error,rank=36)
        D,fixed=reuse(D0,'fixed_old','fixed_new',np.vstack((model.gauge,A0)))
        W,pose=reuse(solver.W,'pose_old','pose_new',model.gauge)
        probe=dict(fixed_C_S=fixed,six_pose=pose)
    dim=D.shape[1]
    feasible=np.vstack((np.zeros((3009,36)),np.eye(36)))
    feasible[selected]=corr
    remainder=feasible-D@(D.T@(model._reference@feasible))
    mid.checkpoint(a.out/'measured_natural_border.npz',contract=contract,cross=B,self_block=Q,
                   original_square_sha256=reference['old_matrix_sha256'])
    reports={}
    bases={}
    for j,d in enumerate(p['degrees']):
        item=fields[d];doc=item['doc']; x=np.r_[item['x'],np.zeros(36)]
        aff,row=model.projected_equator(np.deg2rad(d))
        before,physical=old.projected_equator(np.deg2rad(d))
        angle=np.deg2rad(2*d)
        R=np.array([[np.cos(angle),np.sin(angle)],[-np.sin(angle),np.cos(angle)]])
        require(np.max(abs(row[:,:3009]-physical))<1e-9 and np.max(abs(before-aff))<1e-9
                and np.max(abs(row-R@A0))<1e-9 and np.max(abs(aff-R@off0))<1e-9
                and np.max(abs(row@D))<1e-8 and np.max(abs(row@feasible))<1e-8,
                'Material control rotation does not preserve the same measured fixed section')
        forces={k:np.r_[item['g'][k],raw[k]['work'][j]] for k in ('G3','G5')}
        observations={k:joint.observe(model,aff,row,D,W,x,g,doc['controls'],doc['source'][k]) for k,g in forces.items()}
        bases[d]=dict(aff=aff,row=row,forces=forces,observations=observations)
    radial.save(a.out/'all_actual_unchanged_field_projections.json',dict(contract=contract,h_mm=p['h_mm'],
        degrees=p['degrees'],fixed_directions=dim,original_fields={d:radial.digest(fields[d]['x']) for d in p['degrees']},
        by_angle={d:b['observations'] for d,b in bases.items()},source_blocks=records,
        peak_location_columns=['magnitude','shoulder_0_cap_1','side','material_coordinate','azimuth_rad'],
        original_selected_peak_locations={d:{k:raw[k]['location'][j].tolist() for k in ('G3','G5')}
                                          for j,d in enumerate(p['degrees'])}))
    cache=None
    try:
        try:
            cache=correct.transport.MappedSampleCache(model,dict(contract=contract,size=3045),
                              parent=a.grid_dir,audit_path=a.out/'mapped_samples.json')
            cache.original=model.uncached_sample;model.sample_cache=cache
        except OSError as error_cache:
            radial.save(a.out/'cache_unavailable.json',dict(reason=str(error_cache)))
        def already_stationary(d):
            return all(s['qualified'] for s in bases[d]['observations'].values())
        for d in sorted(p['degrees'],key=lambda v:not already_stationary(v)):
            j=p['degrees'].index(d)
            item=fields[d];doc=item['doc']
            aff,row=bases[d]['aff'],bases[d]['row']
            loc=a.out/'angles'/str(d);loc.mkdir(parents=True,exist_ok=True)
            branch=copy(a);branch.out=loc
            own=half.screen.signature([contract,d,radial.digest(item['x']),doc['contract']])
            forces=bases[d]['forces']
            paths={k:dict(shared_sweep=records[k],old_gradient=radial.digest(item['g'][k]),
                           achieved_sources=raw[k]['location'][j].tolist()) for k in ('G3','G5')}
            destination=loc/'material_midpoint_responses.json'
            value=json.loads(destination.read_bytes()) if destination.exists() else None
            require(value is None or value['contract']==own,'Different resumed angle')
            if value is None or not value['source_stationarity_on_resolved_section']:
                correct_field(branch,model,aff,row,D,W,item['x'],forces,doc,paths,rules,own,remainder)
            if destination.exists():
                reports[d]=json.loads(destination.read_bytes())
            radial.save(a.out/'selected_half_material_responses.json',dict(contract=contract,requested=p['degrees'],
               measured_degrees=list(reports),fixed_directions=dim,h_mm=p['h_mm'],source_fields=records,
               peak_location_columns=['magnitude','shoulder_0_cap_1','side','material_coordinate','azimuth_rad'],
               shared_natural_border_from_prior=border is not None,complete_natural_action_relative=error,
               natural_chart=probe,responses=reports))
    finally:
        model.sample_cache=None
        if cache is not None:cache.close()


if __name__=='__main__':
    held.native.bind(held.joint.main,run=work)()
