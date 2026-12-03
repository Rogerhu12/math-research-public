"""Check G5 azimuthal first variations at the signed full-amplitude M13 equilibrium."""
import argparse
import gc
import json
from pathlib import Path
import shutil
import tempfile
import time
from types import SimpleNamespace

import numpy as np

import amplitude_actual_H060_full90_M11_to_M13_4f20805d as physics
import amplitude_actual_M11_low_source_angular_union_4f20805d as comparison
import free_shell_source_angular_half_4f20805d as half

radial,require,l4,angles,spectrum=physics.radial,physics.require,physics.l4,physics.inputs.angular,physics.inputs.spectra


def restore(a,p,tmp):
    original=l4.signed(a,p['original_plan'],p['original_plan_sha256'])
    plans={k:l4.signed(a,*v) for k,v in original['geometry'].items()}
    l2,g3,l4p=map(plans.get,('L2','L3','L4'))
    require(all(radial.sha(a.cache/f)==h for f,h in l2['material'].items()),'Different material geometry')
    base=radial.FreeShell(a.cache,48,128,57,5,.6,angles=np.arange(15.,180.,15.),grid_dir=a.grid_dir)
    base._geom=radial.Q151Geometry.from_cache(a.cache)
    s1=l4.previous.mer.build(base,l2['parent_knots'])
    s2,_=l4.previous.deeper.build(s1,np.asarray(l2['target_extra_positive_q']))
    s3,_=l4.recovered.broad.build(s2,np.asarray(g3['target_source_q']))
    s4,_=l4.bands.build(s3,l4p['target_source_bands'],l4p['maximum_source_knot_offset'])
    m7,_=angles.build(s4,7);m9,_=angles.build(m7,9)
    old,_=angles.build(m9,11);target,structure=angles.build(old,13)
    require((old.size,target.size)==(7743,9087),'Different angular or meridian space')
    run,att,case,_,_=p['producer'].split('/')
    mf=l4.signed(a,'results/runs/'+run+'/extension-'+att+'-'+case+'/run.json',p['manifest_sha256'])
    require(mf['solver_step']=='success' and mf['source_sha']==p['producer_revision'] and
            mf['script_sha256']==radial.sha(Path(physics.__file__))==p['entry_sha256'],'Different M13 physical producer')
    files=mf['outputs']
    source_name='source.json';brief='summary.json';docname='points/full90/result.json'
    pos='points/full90/fine_bank.json';raw='points/full90/states/fine_response.npz'
    f=p['field']
    witness=p['witness']
    progress='points/full90/progress.json'
    root,record=spectrum.fetch_members(a,p['producer'],[source_name,brief,docname,pos,raw,f['member'],progress,witness['file']],tmp)
    source,summary,doc,cursor=[json.loads((root/n).read_bytes()) for n in (source_name,brief,docname,pos)]
    members=record['members']
    require(all(members[n]==h for n,h in p['selected_members'].items()) and
        source['contract']==summary['contract']==doc['contract']==p['source_contract'] and
        summary['complete'] and summary['points']['full90']['result_sha256']==members[docname] and
        structure==source['hierarchy'] and source['plan_sha256']==p['original_plan_sha256'] and summary['points']['full90']['field']==doc['field']==f and
        f['npz_sha256']==members[f['member']] and files[f['member']]['npy_raw_payload_sha256']['x.npy']==f['x_sha256'] and
        doc['M11_raw']==old.size and doc['M13_raw']==target.size and doc['G3_source_pass'] and doc['G5_source_pass'] and
        doc['complete'] and doc['physical_pass'],'Different field, physical source, or M reference')
    x=physics.nested.checked_x(root/f['member'],f['x_sha256'],p['source_contract'])
    original_progress=json.loads((root/progress).read_bytes())
    require(original_progress['field']==f and original_progress['sample_witness']==witness and
            witness['x_sha256']==radial.digest(x) and members[witness['file']]==witness['sha256'],'Different saved material witness')
    physics.correction.verify_witness(SimpleNamespace(out=root),original_progress,target,
        dict(degree=90.,target_mm=target.natural_C),x)
    q=[physics.polynomial(radial.RadialRule(base._geom,*r),base._geom,v['meta'])[0] for r,v in
       zip(radial.RULES,source['axes'],strict=True)]
    require(physics.rules_identity(q)==source['axes'] and np.array_equal(target.grid.q[target.rings],doc['original_ring_q']),
            'Different actual angular or radial grid')
    h=physics.nested.signature(dict(origin=p['source_contract'],name='full90',x=f['x_sha256']))
    key=l4.reading.signature(dict(origin=h,fields=[f['x_sha256']],rule=q[1].meta,metric='proper_Kabsch_area_A'))
    require(cursor['blocks']==cursor['total']==556 and cursor['contract']==key and cursor['sha256']==members[raw],
            'Incomplete signed full-amplitude G5 gradient')
    with np.load(root/raw,allow_pickle=False) as z:
        g=z['gradient'];mom=z['moments'];physical=np.r_[z['energy'],z['peak'],float(z['area'])]
        require(str(z['contract'])==key and int(z['completed'])==556 and g.shape==(9087,) and
           radial.digest(g)==p['gradient_sha256']==files[raw]['npy_raw_payload_sha256']['gradient.npy'] and
           radial.digest(mom)==files[raw]['npy_raw_payload_sha256']['moments.npy'] and
           l4.reading.registration.restored(mom[0]).blocks==556,'Signed G5 variations or registration differ')
    scalars=('membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','min_area_ratio')
    require(np.array_equal(physical,[doc['G5'][k] for k in scalars]) and
            max(abs(target.gauge@x))<=1e-8,'Physical G5 state or rigid frame changed')
    off,A=target.projected_equator(np.pi/2)
    require(max(abs(off+A@x-[doc['G5']['C_mm'],doc['G5']['S_mm']]))<=1e-8 and
            abs(doc['G5']['C_mm']-target.natural_C)<=1e-8,'Changed full-amplitude controls')
    proof=dict(producer=p['producer'],manifest=p['manifest_sha256'],old_state=f,actual_source=members,
          registered_rule=q[1].meta,current_structure=structure,binary_gradient_sha256=radial.digest(g),
          retained_original_six_jet_error=original_progress['resume_six_jet_relative'])
    return target,old,x,g,doc,source,q[1],root,files,proof


def restore_partial(a,sig,tmp):
    if not a.resume:return
    run,att,case,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Different M13 angular sampler')
    names=['identity.json']+[n for n in mf['outputs'] if n.startswith('odd/') or n in ('angular_result.json','same_field.npz')]
    source,_=spectrum.fetch_members(a,a.resume,names,tmp)
    require(json.loads((source/'identity.json').read_bytes())['contract']==sig,'Different material q/x or G5 gradient')
    for n in names:
        dest=a.out/n;dest.parent.mkdir(exist_ok=True,parents=True);shutil.copy2(source/n,dest)


def projected(model,x,row,gs):
    solver=physics.FixedSectionSolver(model,SimpleNamespace(stationarity=radial.GATE,maxiter=0))
    results=[]
    _,_,_,_,_,lift,_,_=solver.control(row['degree'],True)
    for g in gs:
        v=radial.assess(model,solver,row,x,g)
        v['two_affine_reactions_N']=(lift.T@g).tolist()
        results.append(v)
    return results


def run(a,p,tmp):
    require(all(radial.sha(a.base/path)==h for path,h in p['sources'].items()),'Changed source or matter reader')
    big,old,x,g,doc,source,rule,base,files,proof=restore(a,p,tmp)
    sig=physics.nested.signature(dict(plan=a.plan_sha,entry=radial.sha(Path(__file__)),physical_field=p['field'],
        source_rule=rule.meta,new_odd_rule=half.half_rule(rule).meta,old_g=p['gradient_sha256']))
    restore_partial(a,sig,tmp)
    radial.save(a.out/'identity.json',dict(contract=sig,actual=proof))
    fp=a.out/'angular_result.json'
    if fp.exists():
        use=json.loads(fp.read_bytes())
        require(use['contract']==sig and use['complete'] and radial.sha(a.out/'same_field.npz')==use['stored_gradients_sha256'],'Wrong saved result')
        return
    obs=comparison.observables(doc['G5'])
    old128=dict(gradient=g,gradient_bend=None,observables=obs)
    odd=half.read_half(a,a.out/'odd',big,x,rule,sig,include_bend_gradient=False)
    mix=half.combine(old128,odd)
    names=[n for n in files if n.startswith('reference_matrices/'+p['source_contract']+'/')]
    require(names,'Missing signed M13 natural metric')
    spectrum.fetch_members(a,p['producer'],names,tmp)
    matrices,proofH=physics.sweeps.take_metric(base,p['source_contract'],big.size)
    H=matrices.pop('direct');del matrices
    require(proofH['source_blocks']==328 and proofH['maximum_native_HVP_relative']<=2e-8 and
        radial.digest(H)==p['natural_M13_sha256']==source['reference']['maximal']['physical_matrix_sha256'],
        'Different completed M13 physical natural metric')
    ids=big.angular_parent_indices;old._reference=H[np.ix_(ids,ids)]
    require(radial.digest(old._reference)==p['natural_M11_sha256']==source['reference']['original_full_L4_M11_SHA256'],
        'Retained M11 matrix differs from the actual signed physical matrix')
    row=dict(degree=90.,target_mm=big.natural_C)
    # Retained gradients use M11 coordinates. Coordinates extracted from x do not reproduce the full M13
    # shape, so only the true fixed-section reduced gradient and affine reactions use this restriction.
    prevsolver=physics.FixedSectionSolver(old,SimpleNamespace(stationarity=radial.GATE,maxiter=0))
    _,_,_,_,_,lift,D,_=prevsolver.control(90.,True)
    retained=[]
    grads=(g,mix['gradient'])
    for physical in grads:
        reduced=D.T@physical[ids]
        retained.append(dict(projected_inf=float(max(abs(reduced))),projected_l2=float(np.linalg.norm(reduced)),
                             affine_reactions_N=(lift.T@physical[ids]).tolist()))
    del D,lift,prevsolver
    old._reference=None
    gc.collect()
    big._reference=H
    before,after=projected(big,x,row,grads)
    controls={k:comparison.compare_one(before[k],after[k]) for k in ('C_reaction_N','torque_Nm','C_mm')}
    responses={k:comparison.compare_one(obs[k],mix['observables'][k]) for k in
              ('energy_J','bending_J','membrane_J','mid_abs','exterior_abs','interior_abs','surface_abs')}
    require(abs(before['C_reaction_N']-doc['G5']['C_reaction_N'])<=1e-7 and abs(before['torque_Nm']-doc['G5']['torque_Nm'])<=1e-9,
            'Original full-amplitude physical reactions did not replay')
    passed=all(a['stationarity_pass'] and a['constraint_pose_pass'] and b['projected_inf']<=radial.GATE
        for a,b in zip((before,after),retained,strict=True))
    save=a.out/'same_field.npz';physics.sweeps.write_npz(save,x=x,g128=g,odd=odd['gradient'],g256=grads[1])
    result=dict(contract=sig,complete=True,x_sha256=radial.digest(x),original_signed_G5=doc['G5'],G5_same_x_128=before,
        G5_same_x_256=after,M11_restriction_at_same_M13_x=dict(original_128=retained[0],combined_256=retained[1]),
        old_128_observables=obs,combined_256_observables=mix['observables'],odd_receipt=odd['block_receipt'],
        response_comparisons=responses,control_comparisons=controls,stored_gradients_sha256=radial.sha(save),
        original_M13_and_M11_passed_each_source_gate=bool(doc['G5_source_pass']),
        full_and_retained_both_rules_passed=bool(passed),source_energy_angular_2pct=all(responses[k]['adjacent_2pct'] for k in
        ('energy_J','membrane_J','bending_J')),new_equilibria=0,new_natural_H_blocks=0,new_deformed_H_blocks=0,new_deformed_spectra=0)
    radial.save(fp,result)


def main():
    q=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','plan'):q.add_argument('--'+name,type=Path,required=True)
    q.add_argument('--plan-sha',required=True);q.add_argument('--resume')
    q.add_argument('--minutes',type=float,default=260.)
    q.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    a=q.parse_args();p=l4.signed(a,str(a.plan),a.plan_sha)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    require(np.isfinite(a.minutes) and a.minutes>0,'Invalid angular readback budget')
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as t:run(a,p,Path(t))
    except TimeoutError as exc:
        radial.save(a.out/'incomplete.json',dict(status='resumable_time_budget',reason=str(exc)))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(status='failed',exception=type(exc).__name__,reason=str(exc)));raise


if __name__=='__main__':main()
