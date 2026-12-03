"""Identify one fixed material F5 dictionary and transfer the saved H150/.6 first state.

Only geometry, actual candidate fields and a separate polar-domain comparison are
evaluated here. No new equilibrium, natural tensor or deformed spectrum is made.
"""
import argparse
import json
import math
from pathlib import Path
import shutil
import tempfile
import time

import numpy as np

import amplitude_actual_F5_first_phase_points_4f20805d as pilot
import amplitude_canonical_material_F15_4f20805d as canonical
import amplitude_L2_fixed_material_F5_grid_4f20805d as full
import contact_local_polar_field_comparison_4f20805d as polar

radial,geom,nested,sweeps=pilot.radial,pilot.geom,pilot.nested,pilot.sweeps
require=geom.require


def saved_pilot(a,p,tmp,old):
    spec=p['actual_one_F5']
    run,attempt,case,_,_=spec['producer'].split('/')
    path=a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json'
    require(radial.sha(path)==spec['manifest_sha256'],'Different actual one-F5 manifest')
    mf=json.loads(path.read_bytes())
    require(int(mf['run_id'])==int(run) and mf['source_sha']==spec['source_commit'] and
            mf['script_sha256']==spec['entry_sha256'],'Different actual one-F5 producer')
    names=['source.json',spec['document'],spec['field']['member']]
    folder,proof=pilot.previous.spectrum.fetch_members(a,spec['producer'],names,tmp)
    require(proof['receipt_sha256']==spec['manifest_sha256'] and
            proof['members']['source.json']==spec['source_json_sha256'] and
            proof['members'][spec['document']]==spec['document_sha256'] and
            proof['members'][spec['field']['member']]==spec['field']['npz_sha256'],
            'Changed actual point text or saved coefficient archive')
    source=json.loads((folder/'source.json').read_bytes())
    doc=json.loads((folder/spec['document']).read_bytes())
    require(source['contract']==spec['source_contract'] and doc['contract']==source['contract'] and
            doc['node_contract']==spec['node_contract'] and
            source['parameter_sha256']==p['original_pilot_plan_sha256'] and
            doc['h_mm']==.6 and doc['size']=='H150' and doc['scale']==1 and
            doc['degree']==5 and doc['n_coeff']==2986 and doc['source_stationarity_both'] and
            doc['field']==spec['field'] and
            mf['outputs'][spec['field']['member']]['npy_raw_payload_sha256']['x.npy']==spec['field']['x_sha256'],
            'Different actual physical point identity')
    norm=source['analytic_F5_chart_audit']['new_coordinate_norm']
    require(norm==spec['normalization'] and
            doc['material_ring_q']==old.grid.q[old.rings].tolist(),'Different material phase normalization or rings')
    previous=pilot.carrier.build(old,normalization=norm)
    x=nested.checked_x(folder/spec['field']['member'],spec['field']['x_sha256'],doc['node_contract'])
    require(x.shape==(2986,) and np.isfinite(x).all(),'Invalid saved actual one-F5 vector')
    return previous,x,doc,dict(producer=spec['producer'],manifest_sha256=proof['receipt_sha256'],
                              restored_members=proof['members'])


def restore(a,p,tmp):
    if not a.resume:return
    run,attempt,case,_,_=a.resume.split('/')
    path=a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json'
    mf=json.loads(path.read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Different material geometry runner on resume')
    names=[n for n in mf['outputs'] if n in ('source.json','fixed_phase_chart.json','fixed_phase_chart.npz',
            'canonical_F15_geometry.json','fixed_F5_geometry.json','source_column_audit_progress.json',
            'actual_candidate_fields.npz','actual_candidate_fields.json','polar_comparison.json',
            'polar_gradients.npz','finished.json') or
            (n.startswith('source_column_audit_arrays_') and n.endswith('.npz'))]
    require('source.json' in names,'Geometry resume has no original contract')
    folder,proof=pilot.previous.spectrum.fetch_members(a,a.resume,names,tmp)
    source=json.loads((folder/'source.json').read_bytes())
    require(source['parameter_sha256']==a.plan_sha and source['operators']==p['operators'],
            'Different material geometry inputs on resume')
    for name in names:
        dest=a.out/name
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(folder/name,dest)
    radial.save(a.out/'restoration.json',dict(producer=a.resume,manifest_sha256=proof['receipt_sha256'],
        original_contract=source['contract'],members=proof['members']))


def work(a,p,tmp):
    require(p['size']=='H150' and p['h_mm']==.6 and p['degree']==5 and p['geometry_only'] and
            p['sampler_gate']==canonical.SAMPLER_GATE and
            p['exact_labels_deg']==list(range(0,181,5)),'Different signed geometry qualification')
    for name,checksum in p['operators'].items():
        require(radial.sha(a.base/'scripts'/name)==checksum,'Different geometry operator '+name)
    original=geom.load_signed(a.base,p['original_pilot_plan'],p['original_pilot_plan_sha256'])
    anchor=geom.load_signed(a.base,original['original_anchor_plan'],original['original_anchor_plan_sha256'])
    _,_,old0,basis=geom.hierarchy(a,anchor)
    old=geom.material(old0,.6)
    require(old.size==2985 and old.scale==1 and old.h==.6,'Different physical original dictionary')
    previous,x,point,parent=saved_pilot(a,p,tmp,old)
    restore(a,p,tmp)
    model=canonical.build(old)
    ca=canonical.audit(model,x[:-1],5.)
    ca['coefficient_vector_role']='The retained 2985 coefficients of the actual one-F5 state; not the full old F15 equilibrium.'
    radial.save(a.out/'canonical_F15_geometry.json',ca)
    sig=nested.signature(dict(plan=a.plan_sha,entry=radial.sha(Path(__file__)),
        operators=p['operators'],actual_parent=parent,actual_field=point['field'],
        original_material_rings=old.grid.q[old.rings].tolist()))
    source=dict(contract=sig,parameter_sha256=a.plan_sha,entry_sha256=radial.sha(Path(__file__)),
        operators=p['operators'],actual_parent=parent,actual_point_document_sha256=p['actual_one_F5']['document_sha256'],
        actual_field=point['field'],canonical_audit='canonical_F15_geometry.json',
        exact_labels_deg=p['exact_labels_deg'],bulk_columns=old.basis.size,legacy_dimension=old.size,
        geometry_only=True,new_equilibria=0,new_natural_tensors=0,new_deformed_spectra=0,
        scope='One fixed direct material F5 dictionary, including fixed polar markers. Old coordinates define a candidate, not an exact embedding of the legacy physical extras. No energy or tangent certification is transferred.')
    radial.save(a.out/'source.json',source)
    if not ca['material_geometry_identified']:
        radial.save(a.out/'finished.json',dict(contract=sig,status='canonical_geometry_unresolved',
            all_material_geometry_pass=False,equilibrium_assessed=False))
        return
    chart_file=a.out/'fixed_phase_chart.npz'
    saved=None
    if (a.out/'fixed_phase_chart.json').exists():
        meta=json.loads((a.out/'fixed_phase_chart.json').read_bytes())
        require(meta['contract']==sig and radial.sha(chart_file)==meta['npz_sha256'],
                'Different saved canonical F5 coordinate chart')
        with np.load(chart_file,allow_pickle=False) as z:saved={k:z[k].copy() for k in z.files}
    successor,proof,chart=full.build(model,saved=saved)
    if successor is None:
        radial.save(a.out/'fixed_F5_geometry.json',dict(contract=sig,coordinate_identification=proof))
        radial.save(a.out/'finished.json',dict(contract=sig,status='fixed_phase_rank_unresolved',
            all_material_geometry_pass=False,equilibrium_assessed=False))
        return
    if saved is None:
        sweeps.write_npz(chart_file,**chart)
        radial.save(a.out/'fixed_phase_chart.json',dict(contract=sig,npz_sha256=radial.sha(chart_file),
            arrays={k:dict(shape=list(v.shape),sha256=radial.digest(v)) for k,v in chart.items()}))
    mapped,candidate,audit=full.audit(successor,x[:-1],one_F5=(previous,x))
    radial.save(a.out/'fixed_F5_geometry.json',dict(contract=sig,coordinate_identification=proof,
        audit=audit,canonical_geometry_sha256=radial.sha(a.out/'canonical_F15_geometry.json')))
    path=a.out/'actual_candidate_fields.npz'
    sweeps.write_npz(path,legacy_one_F5=x,canonical_retained=mapped,candidate_full_F5=candidate)
    radial.save(a.out/'actual_candidate_fields.json',dict(contract=sig,npz_sha256=radial.sha(path),
        legacy_one_F5_sha256=radial.digest(x),canonical_retained_sha256=radial.digest(mapped),
        candidate_full_F5_sha256=radial.digest(candidate),
        original_source_field=point['field'],candidate_is_new_equilibrium=False,
        candidate_is_exact_embedding=False,raw_controls=canonical.physical_rows(successor,candidate,5.)))
    # This bounded cap diagnostic reports its own domain; it is never added
    # to a full-domain G3/G5 integral that already covers the polar cap.
    polar_path=a.out/'polar_comparison.json'
    if polar_path.exists():
        prior_polar=json.loads(polar_path.read_bytes())
        require(prior_polar['contract']==sig and radial.sha(a.out/'polar_gradients.npz')==
                prior_polar['gradient_archive_sha256'],'Different saved polar-domain comparison')
    else:
        comparison,gradients=polar.compare_polar_fields(previous,x,successor,candidate,with_gradients=True)
        arrays_path=a.out/'polar_gradients.npz'
        sweeps.write_npz(arrays_path,**gradients)
        radial.save(polar_path,dict(contract=sig,comparison=comparison,
            gradient_archive_sha256=radial.sha(arrays_path),
            gradient_payload_sha256={k:radial.digest(v) for k,v in gradients.items()},
            separately_reported_polar_domain=True,added_to_whole_cap_integral=False,
            equilibrium_or_full_stability_inferred=False))
    if not audit['passed']:
        radial.save(a.out/'finished.json',dict(contract=sig,status='fixed_phase_geometry_unresolved',
            all_material_geometry_pass=False,polar_diagnostic=polar_path.name,equilibrium_assessed=False))
        return
    rules=[radial.RadialRule(old._geom,*rule) for rule in radial.RULES]
    passed=full.source_column_audit(a,successor,rules,sig,tile_rows=a.tile_rows)
    radial.save(a.out/'finished.json',dict(contract=sig,status='fixed_material_geometry_qualified' if passed
        else 'normalized_source_columns_unresolved',all_material_geometry_pass=bool(passed),
        source_column_receipt_sha256=radial.sha(a.out/'source_column_audit_progress.json'),
        canonical_material_dimension=successor.size,polar_diagnostic=polar_path.name,
        physical_natural_reference_ready=False,equilibrium_assessed=False,
        next_required='Evaluate the canonical physical natural border, then assess and if necessary correct the actual candidate in this same fixed dictionary.'))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','plan'):p.add_argument('--'+name,required=True,type=Path)
    p.add_argument('--plan-sha',required=True)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument('--minutes',type=float,default=270.)
    p.add_argument('--tile-rows',type=int,default=16)
    p.add_argument('--resume')
    a=p.parse_args()
    if not a.plan.is_absolute():a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha and math.isfinite(a.minutes) and a.minutes>0 and a.tile_rows>0,
            'Wrong signed physical geometry request')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:work(a,json.loads(a.plan.read_bytes()),Path(tmp))
    except TimeoutError as exc:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(exc)))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(status='failed',exception=type(exc).__name__,reason=str(exc)))
        raise


if __name__=='__main__':main()
