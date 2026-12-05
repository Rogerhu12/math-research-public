"""Read the continued 30-degree high-amplitude branch and its common-parent energy difference."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import receive_a30_measured_connected_branch_from_original_source_4f20805d as one
import receive_a90_actual_positive_neighbor_wall_archive_4f20805d as wall

source,require=one.source,one.source.require


def compare_roots(s,w,reference,ref_h):
    keys=('degree','h_mm','physical_dimension','fixed_section_dimension','original_wall_receipt',
          'common_middle_state','common_middle_x','common_middle_C_mm')
    require(s['role']=='saddle' and w['role']=='minimum' and all(s[k]==w[k] for k in keys),
            'Different fixed-wall parent or material space')
    if w['qualified_root'] is None:
        return None
    sad,well=s['qualified_root'],w['qualified_root']
    require(sad is not None and sad['C_mm']<s['common_middle_C_mm']<well['C_mm'] and
            sad['k_interval_N_per_mm'][1]<0<well['k_interval_N_per_mm'][0],
            'Different sides of the connected branch')
    own,=[r for r in reference if r['alpha_deg']==s['degree']]
    overall=max(reference,key=lambda r:r['Ub_Nmm'])
    scale=.001*(s['h_mm']/ref_h)**3
    denominators={'same_angle':scale*own['Ub_Nmm'],'whole_family':scale*overall['Ub_Nmm']}
    by={}
    for tag in ('G3','G5'):
        a,b=sad['by_rule'][tag],well['by_rule'][tag]
        require(a['fixed_section_positive'] and b['fixed_section_positive'] and a['k_N_per_mm']<0<b['k_N_per_mm'],
                'Different radial and fixed-amplitude inertia')
        av,bv=a['source_observables'],b['source_observables']
        du=av['energy_J']-bv['energy_J'];dm=av['membrane_J']-bv['membrane_J'];db=av['bending_J']-bv['bending_J']
        by[tag]=dict(saddle=av,well=bv,delta_U_J=du,delta_Um_J=dm,delta_Ub_J=db,decomposition_roundoff_J=du-(dm+db),
            saddle_k_N_per_mm=a['k_N_per_mm'],well_k_N_per_mm=b['k_N_per_mm'],
            saddle_force_N=a['relaxed_force_N'],well_force_N=b['relaxed_force_N'],
            normalized={k:dict(reference_J=d,R=du/d,dR_d_log_h=-2*dm/d) for k,d in denominators.items()})
    return dict(common_parent={k:s[k] for k in keys},well_state=well['state_sha256'],saddle_state=sad['state_sha256'],
                well_C_mm=well['C_mm'],saddle_C_mm=sad['C_mm'],reference_h_mm=ref_h,
                whole_family_reference_degree=overall['alpha_deg'],by_rule=by,
                saddle_resolution=sad['resolution'],well_resolution=well['resolution'],
                displacement_space_qualified=False,critical_thickness_mm=None)


def collect(z,p,prior,req):
    old=json.loads(one.registered(p['prior_minimum']))
    saddle=json.loads(one.registered(p['accepted_saddle']))
    measured=json.loads(z.read('original_30_degree_high_branch_recovery.json'))
    prefix=old['original_cursors']
    original=prefix['points/section-003/G5/progress.json']
    index=prefix['points/section-003/G5/states/blocks/full_section/index.json']
    require(old['archive_sha256']==prior['archive_sha256']==measured['source'] and
        old['qualified_root'] is None and len(old['measured_steps'])==2 and
        measured['G5_completed']==index['completed']==480 and measured['G5_total']==index['total']==556
        and measured['actual_state']==original and measured['source_entries']>0,
        'Different incoming third-section physical accumulator')
    bracket=json.loads(one.registered(req['bracket_receipt']))
    # The new execution deliberately retained the original solver byte identity in every physical checkpoint.
    identity=dict(p['archive'],producer_request=prior['physical_request'],producer_entry=prior['producer_entry'],
        role='minimum',h_mm=bracket['h_mm'],degree=30,old_native_columns=4632,added_columns=24,fixed_section_dimension=4648)
    current=one.collect(z,identity,req,bracket)
    n=min(len(current['measured_steps']),len(old['measured_steps']))
    require(current['control_contract']==old['control_contract'] and
            current['measured_steps'][:n]==old['measured_steps'][:n] and
            (current['qualified_root'] is None or n==2),'A previously measured physical parent was replaced')
    if current['qualified_root'] is not None:
        root=json.loads(z.read('connected_root.json'))['qualified_root']['measurement']
        states={}
        for order in (3,5):
            row=root['by_rule']['G'+str(order)]
            meta=source.read_state(z,row,order,root['C_mm'],identity)
            states[order]=dict(m=meta,member=row['state'],sha=row['state_sha256'])
        expected=wall.observation_reader(p)(states)
        require(all(root[k]==v for k,v in expected.items()),'The actual source states disagree on their root response')
    ref=p['reference']
    curve=json.loads(one.registered([ref['path'],ref['sha256']]))
    return dict(continued_minimum=current,accepted_saddle=p['accepted_saddle'],actual_cartesian_restart=measured,
                paired_barrier=compare_roots(saddle,current,curve,ref['wall_mm']),actual_integrations_in_reader=0)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--grid-dir',type=Path,required=True);ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--registration',required=True);ap.add_argument('--sha256',required=True)
    a=ap.parse_args()
    p=json.loads(one.registered([a.registration,a.sha256]))
    for k,v in p['operators'].items():one.registered([k,v])
    prior=json.loads(one.registered(p['physical_resume_plan']))
    job=json.loads(one.registered(p['execution_job']))
    original=json.loads(one.registered(prior['physical_request']))
    one.registered(p['execution_entry'])
    require(prior['role']==original['role']=='minimum' and prior['readback']==p['prior_minimum'] and
            job['name']==p['archive']['case'] and job['script']==Path(p['execution_entry'][0]).name and
            prior['physical_request'][1] in job['args'] and
            p['operators'][prior['producer_entry'][0]]==prior['producer_entry'][1], 'Different fixed-wall execution or physical request')
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path=Path(tmp)/'actual.zip'
        source.archive_download(p['archive'],path)
        with ZipFile(path) as z:out=collect(z,p,prior,original)
    source.save(a.out/'actual_a30_continued_high_root_and_connected_barrier.json',out)
    print(json.dumps(dict(root_status=out['continued_minimum']['source_status'],
        paired=out['paired_barrier'] is not None,measured_steps=len(out['continued_minimum']['measured_steps'])),
        allow_nan=False),flush=True)


if __name__=='__main__':
    main()
