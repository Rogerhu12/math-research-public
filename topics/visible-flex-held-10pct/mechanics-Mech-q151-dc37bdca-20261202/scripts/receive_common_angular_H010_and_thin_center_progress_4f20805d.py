"""Read the actual 0.1-mm angular comparison and the 90-degree center's independent budget stop."""
import argparse
import hashlib
import json
from pathlib import Path


def checked(file,sha):
    b=file.read_bytes()
    if hashlib.sha256(b).hexdigest()!=sha:
        raise ValueError(f'Different official receipt {file}')
    return json.loads(b)


def read(base,r):
    folder=base/r['directory']
    m=checked(folder/'run.json',r['run_sha256'])
    if m['source_sha']!=r['source'] or m['solver_step']!='success':
        raise ValueError('Wrong producer')
    for n,s in r['inputs'].items():
        if s!=m['outputs'][n]['sha256']:
            raise ValueError(f'Unregistered numerical result {n}')
    return m,{n:checked(folder/'output'/n,s) for n,s in r['inputs'].items()}


def angular(base,r):
    m,inputs=read(base,r)
    q=inputs['common_angular_read.json']
    covered=q['source_integration_blocks']
    g=q['gradient_archive']
    vals=q['crossed_quantities']
    if not (covered['completed_blocks']==556 and covered['dimension']==3009 and
            covered['physical_field_sha256']==r['x']==q['original_field']['x_sha256'] and
            g['sha256']==m['outputs'][g['member']]['sha256'] and covered['numerical_force_sha256']==g['odd'] and
            not q['extra_equilibrium_solves'] and not q['recomputed_natural_integrals'] and len(vals)==10):
        raise ValueError('Different 0.1-mm physical field or source gradient')
    return dict(field=q['original_field'],comparison_field=q['W2_field'],material_control_row=q['identity'],
                combined_source_projection=q['combined_phase_projection'],combined_source_pass=q['G5_256_complete_and_retained_stationarity'],
                gradient=g,source_blocks=covered['completed_blocks'],quantities=vals,
                angular_unresolved=[k for k,v in vals.items() if not v['canonical_angular_2pct']],
                cross_space_unresolved=[k for k,v in vals.items() if not v['common_grid_space_2pct']],
                sampled_peak_scope=q['peak_scope'],verified_nested=q['displacement_spaces_verified_nested'])


def center(base,r):
    m,docs=read(base,r)
    point=docs['G3/progress.json']
    index=docs['G3/states/blocks/full_section/index.json']
    reg=docs['material_registration.json']
    p=point['checkpoint_file']
    if not (docs['incomplete.json']['status']=='time_budget' and point['status']=='assembling_source_section' and
            (point['K'],point['M'],point['angle_deg'],point['order'])==(65,9,90,3) and point['x_sha256']==r['x'] and
            m['outputs']['G3/'+p]['sha256']==point['checkpoint_sha256'] and
            m['outputs']['G3/'+p]['npy_raw_payload_sha256']['x.npy']==point['x_sha256'] and
            (index['completed'],index['total'])==(272,328) and not any(n.startswith('G5/') for n in m['outputs'])):
        raise ValueError('Different physical stage or center checkpoint')
    trace=point['trace'][-1]
    fields=('outer','inner','h_mm','C_mm','x_sha256','projected_inf','force_N','k_N_per_mm',
            'fixed_section_lambda_min','physical_coefficients','all_fixed_coefficients')
    return dict(physical_branch='near-full local equilibrium and saddle',order=3,
                current={k:point[k] for k in ('x_sha256','checkpoint_file','checkpoint_sha256','h_mm','C_mm','status')},
                original_ring_q=point['original_ring_q'],source_section_blocks=[index['completed'],index['total']],
                last_complete_observation={k:trace[k] for k in fields},source_tolerances=point['solver_tolerances'],
                native_physical_directions=reg['retained'],additional_directions=len(reg['added_physical_labels']),
                complete_source_material_reconstruction=reg['all_35_pass_on_native_and_independent_samples'],
                natural_whitening_inf=reg['complete_natural_whitening_inf'],G3_center_solved=False,G5_started=False)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ('base','registration','out'):
        p.add_argument(arg,type=Path)
    args=p.parse_args()
    cfg=json.loads(args.registration.read_bytes())
    out=dict(registration=cfg,H010_phase5_source_angle=angular(args.base,cfg['angular']),
             near_full_a90_progress=center(args.base,cfg['center']))
    args.out.write_text(json.dumps(out,sort_keys=True,indent=2,allow_nan=False)+'\n')
