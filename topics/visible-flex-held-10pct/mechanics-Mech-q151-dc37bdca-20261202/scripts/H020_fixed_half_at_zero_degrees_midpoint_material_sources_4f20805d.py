"""Virtual work of the 36 true phase midpoints at the archived 0.2-mm fixed-amplitude field."""
import argparse
from copy import copy
import io
import json
from pathlib import Path
import shutil
import tempfile
import time
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np
from scipy.linalg import qr

import amplitude_fixed_half_material_screen_inputs_4f20805d as inputs
import amplitude_H060_first5_material_angle_refinement_4f20805d as midpoint
import amplitude_multithickness_source_corrector_4f20805d as original
import receive_original_low30_and_fixed_half_source_results_4f20805d as received
from fold_source_checkpoint_4f20805d import max_relative, sampled_jets

radial, require = inputs.radial, inputs.require


def document(a, pair):
    return inputs.read_file(a.base, *pair)


def original_field(a, p, tmp):
    packet = document(a, p['accepted_archive_parameters'])['half_field_run']
    earlier = document(a, packet['starting_registration'])
    accepted = document(a, p['accepted_readback'])
    k = 'H150_h020-a0-i12'
    item = accepted['new_fields'][k]
    require(accepted['archive_sha256'] == packet['archive_sha256'] and
            earlier['physical_plan_sha256'] == accepted['physical_plan_sha256'] and
            item['target']['degree'] == 0 and item['field']['x_sha256'] == p['x_sha256'] and
            item['source_stationarity'], 'Different stationary H.2 half field')
    path = tmp/'current_field.zip'
    received.source.archive_download(packet, path)
    with ZipFile(path) as archive:
        names = archive.namelist()
        require(len(set(names)) == len(names), 'Duplicate original archive member')
        member = 'fields/a0/result.json'
        data = archive.read(member)
        identity = json.loads(archive.read('joint_identity.json'))
        original_result = json.loads(data)
        require(received.source.digest(data) == item['original_document_sha256'] and
                identity['contract'] == accepted['contract'] and
                original_result['field'] == item['field'] and identity['physical_dimension'] == 3009 and
                identity['fixed_amplitude_directions'] == 3001 and identity['h_mm'] == .2 and
                identity['joint_matrix_sha256'] == p['accepted_joint_matrix_sha256'] and
                original_result['degree'] == 0, 'Different positive-wall source identity')
        received.field_state(archive, item['field'], original_result['contract'], 3009)
        with np.load(io.BytesIO(archive.read(item['field']['member'])), allow_pickle=False) as z:
            x = z['x'].copy()
        witness_name = item['field']['member'][:-4]+'-witness.npz'
        wraw = archive.read(witness_name)
        require(received.source.digest(wraw) == earlier['arrays'][witness_name]['sha256'], 'Different six-jet witness')
        with np.load(io.BytesIO(wraw), allow_pickle=False) as z:
            witness = {name:z[name].copy() for name in ('jets','cs','pose')}
        gradients = {}
        for tag, count in (('G3',328),('G5',556)):
            src = original_result['source'][tag]
            info = src['archive']
            raw = archive.read(info['file'])
            require(info == item['source'][tag]['archive'] and info['field_sha256'] == radial.digest(x)
                    and received.source.digest(raw) == info['sha256'] and info['blocks'] == count,
                    'Different fixed-field source '+tag)
            with np.load(io.BytesIO(raw),allow_pickle=False) as z:
                grad = z['gradient'].copy()
                require(grad.shape == (3009,) and int(z['done']) == count and
                        str(z['signature']) == info['source_sha256'] and
                        radial.digest(grad) == info['joined_gradient_sha256'], 'Different full gradient '+tag)
            gradients[tag] = grad
    path.unlink()
    return x, gradients, witness, original_result, identity


def geometry(a, p, tmp):
    # Reproduce the material/coordinate part of the half-field producer. No legacy square is assembled.
    phys = document(a,p['half_physical_plan'])
    b = document(a,phys['screen_plan'])
    require(phys['h_mm'] == .2 and b['size'] == 'H150' and
            all(radial.sha(a.base/n)==v for n,v in b['operators'].items()), 'Different H150 dictionary')
    inputs.archived.install(a,b['archived_native_frame'],tmp,b['first_point'])
    prior,docs,_,_,_ = inputs.history.incoming(a,b,tmp)
    canonical,_,_,rules,chart,_,_ = inputs.archived.prepare(a,prior,docs,tmp,.6)
    starter = document(a,b['legacy_path_plan'])
    anchor = inputs.read_file(a.base,starter['original_anchor_plan'],starter['original_anchor_plan_sha256'])
    _,_,old,_ = inputs.path.geom.hierarchy(a,anchor)
    prototype, registration = inputs.common.build(a,old,canonical)
    require(prototype.size == canonical.size == 3009 and prototype.basis.size == 2970 and
            prototype.canonical_indices.tolist() == list(range(15,39)) and
            np.array_equal(old.rings,canonical.rings) and old.scale == 1,
            'Different retained legacy and selected fixed material fields')
    original_rules = document(a,b['signed_joint_source_rules'])['inputs']['source_rules']
    require(original_rules[1] == document(a,b['signed_G5_coordinates'])['axes'], 'Different G5 integration')
    rules = [inputs.angular.polynomial(rule,old._geom,meta)[0] for rule,meta in zip(rules,original_rules,strict=True)]
    material = inputs.path.geom.material
    model = material(prototype,.2)
    model.legacy = material(old,.2)
    model.canonical = material(canonical,.2)
    model.canonical.parent.legacy_parent = material(model.canonical.parent.legacy_parent,.2)
    return model, rules, registration, chart


def frame(a,p,tmp,model):
    observed = document(a,p['midpoint_measurement'])
    root,proof = midpoint.archived.archive.fetch_members(a,observed['source'],list(p['frame_members']),tmp)
    require(proof['members'] == p['frame_members'] and
            all(observed['members'][n] == h for n,h in proof['members'].items()), 'Different native F2.5 chart')
    owner=json.loads((root/'refinement_identity.json').read_bytes())
    folder=root/'material_midpoint_arrays'
    current,stored_rows,_,_,_=midpoint.frame_data(model.canonical,folder,owner['contract'])
    rows,error,independent,_=midpoint.angles.native_rows(model.canonical,current)
    require(current['rank']==36 and np.max(abs(rows-stored_rows))<1e-8 and
            np.max(independent) <= midpoint.angles.material.SAMPLER_GATE,
            'The native geometric midpoint chart or its eight physical constraints changed')
    J=np.vstack((model.gauge,model.observables))
    # Use the best-conditioned eight old physical columns, retaining their actual derivatives and forces.
    row_scale=np.linalg.norm(J,axis=1)
    require(np.all(row_scale>0), 'Invalid material body or amplitude row')
    js=J/row_scale[:,None]
    selected=qr(js,mode='economic',pivoting=True,check_finite=True)[2][:8]
    correction=np.linalg.solve(js[:,selected],-rows/row_scale[:,None])
    constrained=J[:,selected]@correction+rows
    require(np.max(abs(constrained)) < 1e-8, 'Midpoint motions do not preserve both harmonics and six pose rows')
    return current,selected,correction,dict(original_coordinate_indices=selected.tolist(),
        scaled_constraint_condition=float(np.linalg.cond(js[:,selected])),joint_rows_sha256=radial.digest(J),
        raw_extra_rows_sha256=radial.digest(rows),feasible_rows_inf=float(np.max(abs(constrained))),
        native_midpoint_reconstruction_by_jet=np.max(error,axis=0).tolist(),
        normalized_midpoint_replay_by_jet=np.max(independent,axis=0).tolist(),
        canonical_centers_sha256=radial.digest(current['centers']),
        transformation_sha256=radial.digest(current['transform']),angular_values_deg=midpoint.angles.DEGREES.tolist())


def collect(a,model,x,grad,rule,frame,ids,correction,contract):
    tag='G'+str(rule.meta['order'])
    terms=midpoint.blocks.spans(rule)
    n=len(terms)
    require(n==(328 if tag=='G3' else 556),'Wrong midpoint source coverage')
    cursor=a.out/(tag+'_new_work.npz')
    signature=inputs.signature([contract,tag,rule.meta,radial.digest(grad),ids.tolist(),radial.digest(correction)])
    r=len(correction.T)
    vals=dict(raw_work=np.zeros(r),absolute_work=np.zeros(r),current_old_probes=np.zeros(2),energy=np.zeros(2),
              natural=np.zeros((r,r)), h_action=np.zeros(r), curvature_sum_abs=np.zeros((r,r)),
              max_reconstruction=np.zeros((36,6)), max_normalized_replay=np.zeros((r,6)))
    done=0
    if cursor.exists():
        with np.load(cursor,allow_pickle=False) as z:
            require(str(z['signature'])==signature and 0<=int(z['done'])<=n,'Changed partial source or coordinate chart')
            done=int(z['done'])
            for k in vals:
                value=z[k]
                require(value.shape==vals[k].shape and np.isfinite(value).all(),'Changed partial work '+k)
                vals[k]=value.copy()
    witness=np.array([int(np.argmax(abs(grad[:2970]))),2970+int(np.argmax(abs(grad[2970:])))])
    picks=np.unique(np.r_[ids,witness])
    basis_vectors=np.zeros((len(picks),model.size))
    basis_vectors[np.arange(len(picks)),picks]=1
    unit=np.sin(.57*np.arange(1,r+1));unit/=np.linalg.norm(unit)
    zero=np.zeros(model.size)
    for k,(chart,side,part) in enumerate(terms[done:],done+1):
        if time.monotonic()>=a.deadline:raise TimeoutError('Saved midpoint source '+tag+' before block '+str(k))
        tile=midpoint.pieces.ChartBlock(rule,chart,side,part)
        canonical_sample=model.canonical.sample
        canonical_views=[]
        def remember_canonical(*args,**kwargs):
            view=canonical_sample(*args,**kwargs)
            canonical_views.append(view)
            return view
        with patch.object(model.canonical,'sample',remember_canonical):
            (block,_,_),=radial.SplitQuadrature(model,tile,False).blocks()
        require(len(canonical_views)==1,'Expected one original canonical view on this source block')
        require(block.h==.2 and block.s.Cm==block.Cm and block.s.Cb==block.Cb,'Different natural/current material wall')
        cv=canonical_views[0]
        require(np.array_equal(cv.grid.q,block.grid.q) and np.array_equal(cv.grid.u,block.grid.u),
                'Different physical samples within the common source block')
        v,error,replay,_=midpoint.angles.block_columns(model.canonical,cv,chart,side,frame)
        vals['max_reconstruction']=np.maximum(vals['max_reconstruction'],error)
        vals['max_normalized_replay']=np.maximum(vals['max_normalized_replay'],replay)
        old=np.stack([block.basis.apply(y) for y in basis_vectors])
        _,f,um,ub,_=midpoint.forces(block,x)
        vals['energy'] += [um.sum(),ub.sum()]
        force=f.reshape(-1)
        raw=v[:,1:].reshape(r,-1)@force
        vals['raw_work']+=raw
        vals['absolute_work']+=np.abs(v[:,1:].reshape(r,-1))@np.abs(force)
        vals['current_old_probes']+=old[np.searchsorted(picks,witness),1:].reshape(2,-1)@force
        if tag=='G3':
            feasible=v+(correction.T@old[np.searchsorted(picks,ids)].reshape(8,-1)).reshape(v.shape)
            J=midpoint.derivative_layout(feasible)
            A=midpoint.local_material_tangent(block,zero)
            local=J.reshape(-1,r).T@(A@J).reshape(-1,r)
            vals['natural']+=local
            vals['curvature_sum_abs']+=abs(local)
            # Independent bilinear check uses the producer's local Hessian on the combined physical jet.
            physical=np.tensordot(unit,feasible,axes=(0,0))
            test=copy(block)
            class Probe:
                def apply(self,_):return physical
                def adj(self,forces):return feasible[:,1:].reshape(r,-1)@forces.reshape(-1)
            test.basis=Probe()
            # Freeze the true undeformed source positions before replacing this block's trial basis.
            test.jets=lambda _:block.grid.y0
            vals['h_action']+=test.hessian_action(zero)(unit)
        if k%8==0 or k==n or time.monotonic()>=a.deadline:
            midpoint.checkpoint(cursor,signature=signature,done=k,**vals)
    require(np.max(abs(vals['current_old_probes']-grad[witness])) <= 1e-8*max(1.,max(abs(grad[witness]))),
            'The current physical old-column derivative does not replay on '+tag)
    return vals,dict(cursor=n,expected=n,member=cursor.name,sha256=radial.sha(cursor),
        rule=rule.meta,old_gradient_sha256=radial.digest(grad),old_probe_indices=witness.tolist(),
        archived_old_work=grad[witness].tolist(),actual_old_work=vals['current_old_probes'].tolist(),
        full_old_gradient_reintegrated=False,old_square_reassembled=False)


def report(a,p,model,x,entry,accepted,rule_values,proof,frame_record,ids,corr):
    out={}
    for tag,(s,gradient) in rule_values.items():
        original=entry['source'][tag]
        energies=np.array([original['membrane_J'],original['bending_J']])
        require(np.allclose(s['energy']/1000,energies,rtol=1e-8,atol=1e-13) and
                max(s['max_normalized_replay'].max(),s['max_reconstruction'].max())<=midpoint.angles.material.SAMPLER_GATE,
                'Different energy or material columns on '+tag)
        out[tag]=dict(source=proof[tag],raw_current_midpoint_work=s['raw_work'].tolist(),
            feasible_current_work=(s['raw_work']+corr.T@gradient[ids]).tolist(),
            source_energy_J=(s['energy']/1000).tolist(),maximum_raw_rebuild_by_jet=s['max_reconstruction'].max(axis=0).tolist(),
            maximum_composed_replay_by_jet=s['max_normalized_replay'].max(axis=0).tolist())
    s=rule_values['G3'][0]
    A=s['natural']
    norm=np.linalg.norm(A,ord=2)
    unit=np.sin(.57*np.arange(1,len(A)+1));unit/=np.linalg.norm(unit)
    err=np.linalg.norm(A@unit-s['h_action'])
    require(err<=2e-8*max(1.,np.linalg.norm(s['h_action'])),'Different H.2 natural midpoint action')
    vals,U=np.linalg.eigh((A+A.T)*.5)
    resolution=max(np.linalg.norm(A-A.T,ord=2),err,np.finfo(float).eps*len(A)*np.linalg.norm(s['curvature_sum_abs'],ord=2))
    resolved=vals>resolution
    require(np.any(resolved) and np.min(vals)>=-resolution,'No resolved positive natural trial metric')
    W=U[:,resolved]/np.sqrt(vals[resolved])
    for tag in out:
        out[tag]['normalized_subset_work']=(W.T@np.array(out[tag]['feasible_current_work'])).tolist()
    g=np.array(out['G3']['normalized_subset_work']);amp=np.linalg.norm(g)
    chosen=np.zeros(len(A)) if amp==0 else -(W@g)/amp
    tested={k:float(np.dot(chosen,row['feasible_current_work'])) for k,row in out.items()}
    scale={}
    for tag,(s,gradient) in rule_values.items():
        scale[tag]=float(np.abs(chosen)@(s['absolute_work']+np.abs(corr).T@np.abs(gradient[ids])))
    # A unit physical motion bounds the full dual 2-norm. In an arbitrary
    # H0-orthonormal basis with at most 3037 allowed coordinates, its work
    # divided by sqrt(3037) also bounds the full component infinity norm.
    upper_dimension=3001+36
    unit_norm=float(np.sqrt(max(0.,chosen@((A+A.T)*.5)@chosen)))
    lower={k:(abs(v)/(unit_norm*np.sqrt(upper_dimension)) if unit_norm>0 else 0.)
           for k,v in tested.items()}
    return dict(h_mm=.2,degree=0,fixed_C_mm=entry['controls']['target_mm'],x_sha256=radial.digest(x),
        old_joint_matrix_sha256=accepted['joint_matrix_sha256'],fixed_original_dimension=3001,
        measured_native_chart=frame_record,source_results=out,natural_subset_eigenvalues=vals.tolist(),
        natural_subset_arithmetic_scale=float(resolution),natural_subset_action_error=float(err),
        numerical_rank=int(sum(resolved)),chosen_source='G3',chosen_midpoint_coefficients=chosen.tolist(),
        same_direction_current_work=tested,same_direction_two_rule_difference=abs(tested['G5']-tested['G3']),
        absolute_contribution_scale=scale,
        arithmetic_scale_estimate={k:np.finfo(float).eps*v for k,v in scale.items()},unit_natural_check=float(chosen@A@chosen),
        original_stationarity_gate=radial.GATE,measured_G3_subset_dual_norm=float(amp),
        natural_unit_direction_exceeds_force_scale_on_both_rules=bool(max(tested.values()) < -radial.GATE),
        complete_allowed_dimension_upper_bound=upper_dimension,full_orthonormal_force_inf_lower_bound=lower,
        both_inf_lower_bounds_exceed_original_gate=bool(min(lower.values())>radial.GATE and max(tested.values())<0.),
        full_expanded_stationarity_assessed=False,new_equilibria=0,scope='Both source values belong to one feasible fixed C/S motion. '
        'A resolved negative derivative gives a descent witness. The natural norm covers this measured subspace. '
        'A small subset value alone cannot certify stationarity in the full joint space.')


def main(a):
    require(radial.sha(a.plan)==a.plan_sha,'Different field registration')
    p=json.loads(a.plan.read_bytes())
    require(all(radial.sha(a.base/n)==v for n,v in p['operators'].items()),'Changed registered implementation')
    x,grads,witness,original_doc,ident=original_field(a,p,a.tmp)
    model,rules,registration,chart=geometry(a,p,a.tmp)
    cs,pose=original.controls(model,original_doc['controls'],x)
    errs=[max_relative(v,w) for v,w in zip(sampled_jets(model,x),witness['jets'],strict=True)]
    require(max(errs)<=1e-9 and max(abs(cs-witness['cs']))<=1e-9 and max(abs(pose-witness['pose']))<=1e-8 and
            abs(cs[0]-original_doc['controls']['target_mm'])<1e-8 and abs(cs[1])<1e-8 and
            np.max(registration['native_reconstruction_by_column_and_jet'])<1e-7,
            'The actual joint physical field, fixed C/S, gauge or six jets does not replay')
    f,ids,corr,fr=frame(a,p,a.tmp,model)
    contract=inputs.signature([a.plan_sha,radial.digest(x),[r.meta for r in rules],fr,chart['chart_sha256']])
    radial.save(a.out/'identity.json',dict(contract=contract,six_jet_witness_relative=errs,C_S_mm=cs.tolist(),
        pose_inf=float(max(abs(pose))),geometry_chart_sha256=chart['chart_sha256'],old_joint_matrix=ident['joint_matrix_sha256']))
    if a.resume:
        rid,attempt,case,_,_=a.resume.split('/')
        file=a.base/'results'/'runs'/rid/('extension-'+attempt+'-'+case)/'run.json'
        manifest=json.loads(file.read_bytes())
        require(manifest['script_sha256']==radial.sha(Path(__file__)) and a.plan_sha in manifest['job']['args'],
                'Different physical source on resume')
        names=[n for n in ('identity.json','G3_new_work.npz','G5_new_work.npz') if n in manifest['outputs']]
        root,proof=inputs.archived.archive.fetch_members(a,a.resume,names,a.tmp)
        require(json.loads((root/'identity.json').read_bytes())['contract']==contract,'Different restored field or chart')
        for n in names:
            if n.endswith('.npz'):shutil.copyfile(root/n,a.out/n)
    values={};proof={}
    for tag,r in zip(('G3','G5'),rules,strict=True):
        val,proof[tag]=collect(a,model,x,grads[tag],r,f,ids,corr,contract)
        values[tag]=(val,grads[tag])
    ans=report(a,p,model,x,original_doc,ident,values,proof,fr,ids,corr)
    ans['contract']=contract
    radial.save(a.out/'H020_half0_phase_midpoint_virtual_work.json',ans)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    for name in ('cache','grid-dir','plan','out'):ap.add_argument('--'+name,type=Path,required=True)
    ap.add_argument('--plan-sha',required=True);ap.add_argument('--resume');ap.add_argument('--minutes',type=float,default=265.)
    a=ap.parse_args()
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
            a.tmp=Path(tmp);main(a)
    except Exception as error:
        radial.save(a.out/'incomplete.json',dict(type=type(error).__name__,reason=str(error)))
        raise
