"""Collect compact source-traceable radial-fold and frozen-field comparisons."""
import argparse
import hashlib
import json
from pathlib import Path


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def short_state(s):
    keys=('total_J','membrane_J','bending_J','mid_abs','surface_abs','amplitude_reaction_N',
          'radial_stiffness_N_per_mm','hessian_min','negative_modes','projected_gradient',
          'constraint_residual_mm','registration_min_eigen_mm2','actual_reference_dual_upper')
    return {k:s[k] for k in keys if k in s}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--fold',type=Path,nargs='*',default=[])
    p.add_argument('--readback',type=Path,nargs='*',default=[])
    p.add_argument('--compare',action='append',default=[],
                   help='nr,nt,K,M/nr,nt,K,M compares available cases on that ordered pair')
    p.add_argument('--out',type=Path,required=True)
    args=p.parse_args()
    output=dict(schema='q151-free-fold-diagnostics-v1',folds=[],fixed_fields=[],comparisons=[],
                scope='Engineering finite-dimensional branch diagnostics. Each comparison names its spatial and quadrature levels.')
    sources={}
    def register(path,record):
        prov=dict(source_revision=record.get('source_revision'),run_id=record.get('run_id'),
                  scripts=record.get('script_sha256',record.get('scripts_sha256')),
                  inputs=record.get('input_sha256'))
        key=hashlib.sha256(json.dumps(prov,sort_keys=True).encode()).hexdigest()[:16]
        sources[key]=prov
        return dict(receipt=path.name,receipt_sha256=digest(path),source_key=key)
    indexed={}
    for path in args.fold:
        f=json.loads(path.read_text())
        if 'fold' not in f:
            output['folds'].append(dict(grid=f.get('grid'),angle_deg=f.get('angle_deg'),
                accepted=False,status=f.get('status'),**register(path,f)))
            continue
        root=f['fold']
        row=dict(grid=f['grid'],angle_deg=f['angle_deg'],h_mm=root['h_mm'],C_over_C0=root['C_over_C0'],
                 C0_mm=f['C0_mm'],locally_verified=f['bracket_verified'],state=short_state(root['state']),
                 step_relative_h=f['relative_step_change_h'],n_section_points=f['local_section_samples'],
                 parameters=f['parameters'],**register(path,f))
        row['sides']=[dict(h_mm=v['h_mm'],minimum_radial_reaction_N=v['min_reaction_N'],
            C_at_minimum_over_C0=v['min_reaction_C_over_C0'],
            roots=[dict(C_over_C0=z['C_over_C0'],**short_state(z['state'])) for z in v['stationary_roots']])
            for v in f['side_checks']]
        output['folds'].append(row)
        key=(tuple(f['grid']),f['angle_deg'])
        if key in indexed:
            raise ValueError(f'duplicate mesh/angle {key}')
        indexed[key]=row
    for cp in args.compare:
        mesh=[tuple(map(int,v.split(','))) for v in cp.split('/')]
        if len(mesh)!=2 or any(len(g)!=4 for g in mesh):
            raise ValueError('each comparison needs two four-integer discretizations')
        angles=sorted(set(a for g,a in indexed if g==mesh[0])&set(a for g,a in indexed if g==mesh[1]))
        for a in angles:
            low,high=(indexed[(m,a)] for m in mesh)
            changes={k:abs(low[k]-high[k])/abs(high[k]) for k in ('h_mm','C_over_C0')}
            output['comparisons'].append(dict(grids=mesh,angle_deg=a,finer_denominator_relative=changes,
                local_branch_and_adjacent_h_C_pass=bool(low['locally_verified'] and high['locally_verified']
                                                       and max(changes.values())<=.02)))
    for path in args.readback:
        d=json.loads(path.read_text())
        output['fixed_fields'].append(dict(grid=d['grid'],h_mm=d['h_mm'],angle_deg=d['angle_deg'],
            fraction=d['target_fraction'],C0_mm=d['C0_mm'],solver=short_state(d['solver']),
            independent=d['independent'],**register(path,d)))
    output['provenance']=sources
    output['folds'].sort(key=lambda r:(r['angle_deg'],r['grid']))
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(output,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()
