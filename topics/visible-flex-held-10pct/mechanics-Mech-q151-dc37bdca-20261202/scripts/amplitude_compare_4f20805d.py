"""Compare the same measured stationary states on two Ritz or path grids."""
import argparse
import hashlib
import json
from pathlib import Path


def key(kind,row):
    control=(round(row['degree'],9),)
    if kind=='amplitude':
        control+=(round(row['C_over_C0'],8),)
    return (row['branch'],*control)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--coarse',type=Path,required=True)
    p.add_argument('--fine',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    args=p.parse_args()
    lo,hi=(json.loads(v.read_text()) for v in (args.coarse,args.fine))
    for field in ('size','h_mm','kind'):
        if lo[field]!=hi[field]:
            raise ValueError(f'incompatible {field}')
    kind=hi['kind']
    maps=[{key(kind,r):r for r in q['states']} for q in (lo,hi)]
    for data,table in zip((lo,hi),maps):
        if len(data['states'])!=len(table):
            raise ValueError('duplicate path states; compare each history independently')
    common=sorted(set(maps[0])&set(maps[1]))
    if not common:
        raise ValueError('no matching samples')
    # Zero tolerances apply only when BOTH samples lie inside the numerical
    # zero band. The fine level supplies every nonzero relative denominator.
    metrics={'total_J':(.01,1e-10),'membrane_J':(.02,1e-10),'bending_J':(.02,1e-10),
             'mid_abs':(.02,1e-8),'surface_abs':(.02,1e-8),
             'exterior_min':(.02,1e-8),'exterior_max':(.02,1e-8),
             'interior_min':(.02,1e-8),'interior_max':(.02,1e-8)}
    if kind=='cycle':
        metrics.update(C_mm=(.02,1e-7),torque_Nm=(.01,1e-8))
    for table in maps:
        for row in table.values():
            row['exterior_abs']=max(abs(row['exterior_min']),abs(row['exterior_max']))
            row['interior_abs']=max(abs(row['interior_min']),abs(row['interior_max']))
            row['face_min']=min(row['exterior_min'],row['interior_min'])
            row['face_max']=max(row['exterior_max'],row['interior_max'])
    metrics.update({m:(.02,1e-8) for m in ('exterior_abs','interior_abs','face_min','face_max')})
    results={}
    for metric,(tol,zero) in metrics.items():
        worst=None;max_abs=0.;failures=0;zeros=0;undefined=0
        for k in common:
            a,b=(tab[k][metric] for tab in maps)
            err=abs(a-b)
            max_abs=max(max_abs,err)
            if max(abs(a),abs(b))<=zero:
                zeros+=1
                continue
            if b==0:
                failures+=1;undefined+=1
                if worst is None or worst.get('relative') is not None:
                    worst=dict(key=k,coarse=a,fine=b,relative=None,absolute=err)
                continue
            rel=err/abs(b)
            if rel>tol:
                failures+=1
            if worst is None or (worst.get('relative') is not None and rel>worst['relative']):
                worst=dict(key=k,coarse=a,fine=b,relative=rel,absolute=err)
        results[metric]=dict(tolerance=tol,both_zero_absolute_band=zero,zero_count=zeros,
                             undefined_relative_count=undefined,failed_count=failures,
                             max_absolute=max_abs,worst=worst,passed=failures==0)
    main_fields=['total_J','membrane_J','bending_J','mid_abs','surface_abs',
                 'exterior_abs','interior_abs','face_min','face_max']
    if kind=='cycle':
        main_fields+=['C_mm','torque_Nm']
    stationary={name:sum(not table[k]['stationary'] for k in common) for name,table in zip(('coarse','fine'),maps)}
    saddle={name:sum(bool(table[k].get('negative_modes')) for k in common) for name,table in zip(('coarse','fine'),maps)}
    changed_active=[k for k in common if kind=='cycle' and maps[0][k]['boundary_active']!=maps[1][k]['boundary_active']]
    digest=lambda path:hashlib.sha256(path.read_bytes()).hexdigest()
    result=dict(schema='q151-point-matched-solver-comparison-v1',kind=kind,size=hi['size'],h_mm=hi['h_mm'],
                coarse_raw_angles_deg=list(lo['raw_angles_deg']),fine_raw_angles_deg=list(hi['raw_angles_deg']),
                same_phase_snapshot_space=lo['raw_angles_deg']==hi['raw_angles_deg'],
                coarse_grid=[lo[k] for k in ('nr','nt','K','M')],fine_grid=[hi[k] for k in ('nr','nt','K','M')],
                coarse_count=len(maps[0]),fine_count=len(maps[1]),shared_count=len(common),
                coarse_only_count=len(set(maps[0])-set(maps[1])),fine_only_count=len(set(maps[1])-set(maps[0])),
                unconverged_stationarity=stationary,transverse_saddles=saddle,changed_active_set=changed_active,
                metrics=results,required_reported_fields=main_fields,
                matched_solver_field_gates_pass=bool(not any(stationary.values()) and not any(saddle.values())
                    and not changed_active and all(results[m]['passed'] for m in main_fields)),
                source_sha256={'coarse':digest(args.coarse),'fine':digest(args.fine),'reader':digest(Path(__file__))},
                scope='Explicit comparison of matched observed states. If snapshot lists differ, these numbers also measure the change in phase trial space. Native field sampling, branch identity and step checks are separate.')
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()
