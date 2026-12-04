"""Compare the 3009- and 3168-coordinate fields at the same H150 phase-only control."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np


def read(root, filename, digest):
    data=(root/filename).read_bytes()
    if hashlib.sha256(data).hexdigest()!=digest:
        raise ValueError('Changed signed source '+filename)
    return json.loads(data)


def compare(base, p):
    docs={}
    for name,spec in p['sources'].items():
        folder=base/spec['folder']
        mf=read(folder,'run.json',spec['manifest_sha256'])
        if mf['source_sha']!=spec['producer'] or mf['solver_step']!='success':
            raise ValueError('Unqualified source producer')
        records={}
        for file,digest in spec['documents'].items():
            if mf['outputs'][file]['sha256']!=digest:
                raise ValueError('Archive receipt mismatch '+file)
            records[file]=read(folder/'output',file,digest)
        docs[name]=records
    c=docs['canonical']['points/cycle_001/point_result.json']
    src=docs['canonical']['source.json']
    w=docs['W2']['W2_result.json']
    if not (c['n_coeff']==3009 and w['representation']['new_dimension']==3168 and
            c['source_stationarity_both'] and w['source_stationary_all_rules'] and
            c['h_mm']==w['h_mm']==.1 and c['control']==w['control']==dict(degree=5.,target_mm=None)
            and c['material_ring_q']==w['representation']['actual_ring_q'] and
            c['actual_previous_parent']['field']['analytic_undeformed_A'] and
            w['actual_parent']['field']['x_sha256']==p['W1_parent_sha256']):
        raise ValueError('Different physical controls, fields or ancestry')
    rules=src['physical_rules'][1],w['actual_parent']['registered_rules'][1]
    grids=[np.arange(r['nt'])*2*np.pi/r['nt'] for r in rules]
    if not (all(r['order']==5 for r in rules) and rules[0]['axes']==rules[1]['axes'] and
            [len(g) for g in grids]==[128,256] and np.array_equal(grids[0],grids[1][::2]) and
            all(hashlib.sha256(g.tobytes()).hexdigest()==r['u_sha256'] for r,g in zip(rules,grids,strict=True))):
        raise ValueError('Different source meridian rule or angular grids')
    sampled=dict(w['G5'])
    sampled['maximum_surface_abs']=max(sampled['quadrature_exterior_abs'],sampled['quadrature_interior_abs'])
    rows={}
    for key in ('C_mm','total_J','membrane_J','bending_J','torque_Nm','S_constraint_reaction_N',
                'quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs'):
        x,y=c['G5'][key],sampled[key]
        err=abs(x-y)/abs(y)
        rows[key]=dict(canonical_G5_128=x,W2_G5_256=y,absolute_difference=abs(x-y),
                       relative_to_W2=err,within_2pct=bool(err<=.02))
    return dict(source=p,actual_phase_control=c['control'],h_mm=.1,material_ring_q=c['material_ring_q'],
                canonical_field=c['field'],W2_field=w['actual_field'],canonical_dimension=3009,W2_dimension=3168,
                canonical_phase_spacing_degrees=5,W2_phase_spacing_degrees=w['F_degrees'],
                common_G5_meridional_axes=True,canonical_128_equal_W2_even_256=True,
                peak_scope='Each original G5 material quadrature before adding exact traces',
                missing_common_angular_read='Canonical G5 odd 128 is required to compare on the identical 256-angle grid.',
                values=rows,quantities_above_2pct=[k for k,v in rows.items() if not v['within_2pct']],
                displacement_spaces_verified_nested=False,common_history_or_full_space_convergence_established=False,
                new_source_integrations=0,new_equilibrium_solves=0)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('base','plan','out'):parser.add_argument(name,type=Path)
    a=parser.parse_args()
    a.out.write_text(json.dumps(compare(a.base,json.loads(a.plan.read_bytes())),indent=2,allow_nan=False)+'\n')
