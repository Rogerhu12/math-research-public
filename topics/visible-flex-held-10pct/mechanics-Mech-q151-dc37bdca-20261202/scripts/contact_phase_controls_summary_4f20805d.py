"""Regenerate the fifth-request family-spacing and staggered-contact numerical tables.

python scripts/contact_phase_controls_summary_4f20805d.py --out /tmp/phase-controls --verify-directory results
Only signed cycle/receipt/geometry JSONs are read; coefficient archives are identified by the producer.
"""
import argparse
import csv
import json
from math import hypot
from pathlib import Path

import numpy as np

from contact_observed_tables_4f20805d import (
    BASE, checked, curve_metric, digest, emit_csv, emit_json, equivalent, source, values,
)

FAMILY_FILE = 'contact_family5_h060_compliant_free_4f20805d'
Q2_FILE = 'contact_stagger_Q2_4f20805d'
ORIGINAL = {
    "run_id": "46921753317",
    "case": "contact-h060-compliant-free-L1",
    "source_commit": "2dbfd5ae0002e0ccff069ff78026f31084988ea0",
    "receipt_sha256": "fe008cf28e117a5441d3ad7a35757a8094106a7d556f744d15ca55b00067bdef",
    "artifact": {
        "id": 15629495708,
        "advertised_zip_sha256": "16dc02d33494b58aee9f81233a3283c7df437eb00ebff7862eabd74dded02e7a",
        "bytes": 215818
    }
}
FAMILY = {
    "run_id": "46935118573",
    "case": "contact-h060-compliant-free-family5-probe",
    "source_commit": "d0d27b4c2c5449a3249f6989d2590540999ca405",
    "receipt_sha256": "91b7eab07fe2badd344c72eaa39096962bdccadd8e26fd94d73f40e502f23842"
}
Q2_SOURCE = {
    "run_id": "46935118573",
    "case": "audit-contact-stagger-Q2",
    "source_commit": "d0d27b4c2c5449a3249f6989d2590540999ca405",
    "run_receipt_sha256": "5fbf0fa75d4ed3406995b547b06b6b3eb02c4459a063bb13418eca2fb3ca3fbc",
    "run_receipt": "results/runs/46935118573/extension-1-audit-contact-stagger-Q2/run.json",
    "reported_field_file": "release-stagger-Q2.json",
    "reported_field_sha256": "a3fd7b3a4c1168c7a795411609a91b3c62a6f34fb33a41ad5801ad17c66bc87e",
    "audit_file": "audit.json",
    "audit_sha256": "050dd6ee5fdf9304b7017079eb4c89311d3300a607b1499f764a76648f9afca2",
    "artifact_id": 15657709593,
    "advertised_zip_sha256": "3ca7862407f875c873412f841b90ea27a48aa36b72f57ba032a16e236d0a0af0"
}
FAMILY_ARCHIVE = {
    "artifact_id": 15657208426,
    "advertised_zip_sha256": "1f10d30a331763e4b285cab6ccd7f7e4907529e87fc1ed6868e0c60ac9d90e0e"
}
FAMILY_SCOPE = "The two published cycles use matched physical inputs and native mesh, contact grid and drive steps. The enrichment spacing and recorded numerical source revisions differ. Comparisons are native saved observables. The family5 job produced its cycle and coefficient archive without independent field readbacks."
Q2_SCOPE = "Each quadrature starts from the original L1 outward 90-degree loaded state, re-equilibrates the held state, then frees the polar hand. Both solutions translate away from the waist spheres and carry zero force on both pads. The computed six neutral modes represent the detached rigid pose."


FAMILY_CASES = [
    (FAMILY_FILE, ORIGINAL, FAMILY, FAMILY_ARCHIVE),
    ('contact_family5_h060_fixed_free_4f20805d',
     {
         "run_id": "46921753317",
         "case": "contact-h060-fixed-free-L1",
         "source_commit": "2dbfd5ae0002e0ccff069ff78026f31084988ea0",
         "receipt_sha256": "9f5c8c7fc4d5b66e2488a811bee6af444a0b982e6422b38ac636c2dc4dbf18e4",
         "artifact": {
             "id": 15627858159,
             "advertised_zip_sha256": "70348308a9b5c5d74a4d16bb073f3ae476a55475383fb7ad1c674cdda885b625",
             "bytes": 204809
         }
     },
     {
         "run_id": "46935118573",
         "case": "contact-h060-fixed-free-family5-probe",
         "source_commit": "d0d27b4c2c5449a3249f6989d2590540999ca405",
         "receipt_sha256": "c8f4df94109d7d7cf8ae5b62021e58716fe0034cdba8a7c8892efe69f52cb712"
     },
     {
         "artifact_id": 15659181387,
         "advertised_zip_sha256": "f4bbafdb395d17e6565e891ad4706d0692bcbcce15481eee643c4d4350744490"
     })
]


def run_path(base, spec):
    return base/'results'/'runs'/spec['run_id']/('extension-1-'+spec['case'])/'run.json'


def released(row):
    fields = ('total_potential_J', 'membrane_J', 'bending_J', 'contact_J', 'finger_J',
              'surface_abs', 'projected_amplitude_ratio', 'fitted_family_rms_mm',
              'fitted_alpha_mod180_deg', 'pose_translation_mm', 'stationary', 'stability_status')
    return {**{k:row[k] for k in fields}, 'translation_norm_mm':hypot(*row['pose_translation_mm']),
            'pad_force_N':[r['outward_center_force_N'] for r in row['fingers']]}


def family_tables(base, coarse, original, original_spec, family_spec, family_archive):
    fine, _, m = source(base,family_spec)
    run = checked(run_path(base,family_spec),family_spec['receipt_sha256'])
    prior = checked(run_path(base,original_spec),original_spec['receipt_sha256'])
    if run['source_fields_sha256'] != prior['source_fields_sha256']:
        raise ValueError('Geometric field inputs changed')
    if any('readback' in k for r in [run,prior] for k in r['outputs']):
        raise ValueError('Recheck the independent readback coverage')
    p, old = fine['parameters'], coarse['parameters']
    ignored = {'cache','grid_dir','out','family_step_deg'}
    if {k:v for k,v in p.items() if k not in ignored} != {k:v for k,v in old.items() if k not in ignored}:
        raise ValueError('A physical or discretization parameter changed')
    a,b = coarse['states'],fine['states']
    phase = lambda r:(r['direction'],r['theta_deg'])
    if list(map(phase,a)) != list(map(phase,b)):
        raise ValueError('Unmatched phase/direction grid')
    x,y = values(a),values(b)
    metrics = {}
    for k in x.keys() & y.keys():
        result = curve_metric(k,x[k],y[k],a,b,np.arange(len(b)))
        for field in ('common_worst','local_worst','sweep_extrema_worst'):
            witness = result[field]
            witness['family15'] = witness.pop('L1')
            witness['family5'] = witness.pop('L2')
            if 'fine_index' in witness:
                witness['family5_index'] = witness.pop('fine_index')
        metrics[k] = result
    diff = np.array([(v['fitted_alpha_mod180_deg']-u['fitted_alpha_mod180_deg']+90)%180-90 for u,v in zip(a,b)])
    i = int(np.argmax(np.abs(diff)))
    key = lambda r:(r['from_index'],r['release'])
    rr = {key(r):r for r in fine['releases']}
    if set(rr) != set(map(key,coarse['releases'])) or len(rr) != len(fine['releases']):
        raise ValueError('Mismatched release identities')
    releases = [dict(from_index=i,release=hand,direction=a[i]['direction'],theta_deg=a[i]['theta_deg'],
                     family15=released(r),family5=released(rr[(i,hand)]))
                for r in coarse['releases'] for i,hand in [key(r)]]
    hashes = [g['model_source_sha256'] for g in (coarse,fine)]
    revisions = {k:[h.get(k) for h in hashes] for k in set(hashes[0])|set(hashes[1]) if hashes[0].get(k)!=hashes[1].get(k)}
    parent5 = {**family_spec,'run_receipt':m['receipt'],'cycle_sha256':m['cycle_sha256'],
               'states_npz_sha256':m['states_npz_sha256'],'inputs_sha256':run['source_fields_sha256'],**family_archive}
    doc = dict(schema='q151-common-phase-enrichment-v1',source_family15=original,source_family5=parent5,
               native_grid=[p[k] for k in ('nr','nt','K','M')],contact_grid=[p['contact_radial'],p['contact_angular']],
               angular_step_deg=p['step'],raw_family_steps_deg=[old.get('family_step_deg',15),p['family_step_deg']],
               shell_dofs=[g['n_shell_dofs'] for g in (coarse,fine)],family5_angles_deg=fine['raw_angles_deg'],
               family5_sampler_check=fine['independent_phase_basis'],model_source_revisions=revisions,
               common_loaded_nodes=len(a),all_native_stationary=[g['all_stationary'] for g in (coarse,fine)],
               spectrum_attempts=[sum(isinstance(r.get('stability_check'),dict) for r in states) for states in (a,b)],
               matched_release_count=len(releases),independent_release_readbacks=0,independent_loaded_readbacks=0,
               scope=FAMILY_SCOPE,metrics=metrics,largest_wrapped_fit_angle_difference_deg=dict(
                   absolute_deg=abs(diff[i]),signed_deg=diff[i],index=i,sweep=a[i]['direction'],theta_deg=a[i]['theta_deg']),
               releases=releases,accepted_full_hand_cycle=False)
    rows = []
    for i,(u,v) in enumerate(zip(a,b)):
        row = dict(run5=family_spec['run_id'],case5=family_spec['case'],cycle15_sha256=original['cycle_sha256'],
                   cycle5_sha256=m['cycle_sha256'],index=i,sweep=u['direction'],theta_deg=u['theta_deg'])
        for k in ('membrane_J','bending_J','total_potential_J','drive_torque_Nm','projected_C_mm','projected_S_mm',
                  'projected_amplitude_ratio','surface_abs','fitted_alpha_mod180_deg','plus_center_force_N','minus_center_force_N'):
            for label,state in [('family15',u),('family5',v)]:
                row[k+'_'+label] = (state[k] if k in state else
                                      state['fingers'][int(k.startswith('minus'))]['outward_center_force_N'])
        rows.append(row)
    return doc,rows


def stagger_tables(base,coarse,original):
    spec = Q2_SOURCE
    receipt = base/spec['run_receipt']
    run = checked(receipt,spec['run_receipt_sha256'])
    if (str(run['run_id']),run['case'],run['source_sha'],run['solver_step']) != (spec['run_id'],spec['case'],spec['source_commit'],'success'):
        raise ValueError('Q2 source identity differs')
    data = {}
    for key in ('reported_field','audit'):
        name = spec[key+'_file']
        if run['outputs'][name]['sha256'] != spec[key+'_sha256']:
            raise ValueError('Q2 member receipt mismatch')
        data[key] = checked(receipt.parent/'output'/name,spec[key+'_sha256'])
    o,audit = data['reported_field'],data['audit']
    source_hashes = {Path(name).name: checksum for name, checksum in o['sha256'].items()}
    if len(source_hashes) != len(o['sha256']):
        raise ValueError('Ambiguous Q2 source basenames')
    if audit['original_receipt_sha256'] != original['receipt_sha256']:
        raise ValueError('Incorrect parent receipt')
    for k,name in [('cycle.json','cycle_sha256'),('states.npz','states_npz_sha256')]:
        if not source_hashes[k] == audit['original_output_sha256'][k] == original[name]:
            raise ValueError('Incorrect parent member: '+k)
    cases,rows = [],[]
    for e in o['cases']:
        r,s,h = e['polar_release'],e['spectrum'],e['held']
        t = r['pose_translation_mm']
        if coarse['states'][e['source_index']]['theta_deg'] != e['theta_deg']:
            raise ValueError('Incorrect parent phase')
        z = dict(offset_cells=e['offset_cells'],source_index=e['source_index'],theta_deg=e['theta_deg'],
                 held_potential_J=h['total_potential_J'],held_max_surface_strain=h['surface_abs'],
                 release_potential_J=r['total_potential_J'],release_contact_J=r['contact_J'],
                 release_finger_J=r['finger_J'],release_max_surface_strain=r['surface_abs'],
                 release_amplitude_ratio=r['projected_amplitude_ratio'],release_fitted_family_rms_mm=r['fitted_family_rms_mm'],
                 release_translation_mm=t,release_translation_norm_mm=hypot(*t),release_increment_rotvec_rad=r['pose_increment_rotvec_rad'],
                 release_pad_force_N=r['pad_force_N'],release_pad_area_mm2=r['pad_area_mm2'],expected_neutral_modes=s['expected_neutral_count'],
                 least_transverse_curvature=s['transverse_least'][0],transverse_residual=s['transverse_residual'],
                 transverse_tolerance=s['transverse_tolerance'],transverse_class=s['transverse_class'],stationary=r['stationary'])
        cases.append(z)
        rows.append(dict(run_id=spec['run_id'],source_cycle_sha256=original['cycle_sha256'],
            source_states_sha256=original['states_npz_sha256'],stagger_readback_sha256=spec['reported_field_sha256'],
            **{k:z[k] for k in ('offset_cells','source_index','theta_deg','held_potential_J',
                                'release_potential_J','release_contact_J','release_finger_J')},
            translation_x_mm=t[0],translation_y_mm=t[1],translation_z_mm=t[2],translation_norm_mm=hypot(*t),
            plus_force_N=r['pad_force_N'][0],minus_force_N=r['pad_force_N'][1],surface_abs=r['surface_abs'],
            release_fitted_family_rms_mm=r['fitted_family_rms_mm'],neutral_count=s['expected_neutral_count'],
            least_transverse_curvature=s['transverse_least'][0],transverse_residual=s['transverse_residual'],
            transverse_class=s['transverse_class']))
    doc = dict(schema='q151-contact-stagger-Q2-release-comparison-v1',source=spec,original_loaded_source=original,
               original_script_sha256=coarse['model_source_sha256'],executed_material_and_contact_sources_sha256=source_hashes,
               contact_nr=o['radial_panels'],contact_nt=o['angular_nodes'],scope=Q2_SCOPE,cases=cases,paired=o['paired'],
               accepted_full_hand_cycle=False)
    return doc,rows


def csv_value(s):
    try:
        return float(s)
    except ValueError:
        return s


def verify(output,published,name,doc):
    ref = json.loads((published/(name+'.json')).read_text())
    if digest(published/(name+'.csv')) != ref['csv']['sha256']:
        raise ValueError('Published CSV checksum mismatch')
    equivalent({k:v for k,v in doc.items() if k!='csv'},{k:v for k,v in ref.items() if k!='csv'},name)
    def readrows(path):
        with path.open(newline='') as stream:
            return [{k:csv_value(v) for k,v in row.items()} for row in csv.DictReader(stream)]
    equivalent(readrows(output/(name+'.csv')),readrows(published/(name+'.csv')),name+'/csv')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base',type=Path,default=BASE)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--verify-directory',type=Path)
    p=parser.parse_args()
    p.out.mkdir(parents=True,exist_ok=True)
    tables = []
    for name,prior,current,archive in FAMILY_CASES:
        coarse,_,original = source(p.base,prior)
        tables.append((name,*family_tables(p.base,coarse,original,prior,current,archive)))
        if prior == ORIGINAL:
            tables.append((Q2_FILE,*stagger_tables(p.base,coarse,original)))
    for name,doc,rows in tables:
        path=p.out/(name+'.csv')
        emit_csv(path,rows)
        doc['csv'] = dict(file=path.name,rows=len(rows),sha256=digest(path))
        emit_json(p.out/(name+'.json'),doc)
        if p.verify_directory:
            verify(p.out,p.verify_directory,name,doc)
        print(name,len(rows),'rows',flush=True)


if __name__=='__main__':
    main()
