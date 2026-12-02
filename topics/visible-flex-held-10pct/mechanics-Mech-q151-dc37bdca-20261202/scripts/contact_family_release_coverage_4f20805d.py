"""Verify the two fixed-gap h=.2 family runs, their matched phase grid and unmatched release events.

python scripts/contact_family_release_coverage_4f20805d.py
Reads the two frozen native cycles and the published numeric tables. No shell solve or binary input.
"""
import argparse
import csv
import json
from pathlib import Path

import numpy as np

from contact_observed_tables_4f20805d import BASE, checked, curve_metric, digest, equivalent, source, values
from contact_phase_controls_summary_4f20805d import csv_value, released

NAME='contact_family5_h020_fixed_free_4f20805d'
SPECS=[
    {
        "run_id": "46923338874",
        "case": "contact-h020-fixed-free-L1",
        "source_commit": "a067014248261f9946eefe80df18ff9eae04c6db",
        "receipt_sha256": "cdad826647eaf8a327cb778aeb11cce4c21e55c7d791eedafa33cb476cfa5e8a"
    },
    {
        "run_id": "46935118573",
        "case": "contact-h020-fixed-free-family5-probe",
        "source_commit": "d0d27b4c2c5449a3249f6989d2590540999ca405",
        "receipt_sha256": "f5bdbdaf632febf80572f8f758ea593f3022df4693bf041f273db0312cb3d895"
    }
]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base',type=Path,default=BASE)
    args=p.parse_args()
    result=args.base/'results'
    doc=json.loads((result/(NAME+'.json')).read_text())
    native=[]
    for spec,field in zip(SPECS,('source_family15','source_family5')):
        data,_,meta=source(args.base,spec)
        for k in ('case','source_commit','receipt_sha256','cycle_sha256','states_npz_sha256'):
            if meta[k]!=doc[field][k]:
                raise ValueError('Family source identity differs: '+k)
        run=checked(args.base/meta['receipt'],spec['receipt_sha256'])
        if list(sorted(run['outputs']))!=['cycle.json','states.npz']:
            raise ValueError('Recheck field-readback coverage')
        native.append(data)
    old,new=native
    a,b=old['states'],new['states']
    key=lambda r:(r['direction'],r['theta_deg'])
    if list(map(key,a))!=list(map(key,b)) or len(a)!=doc['common_loaded_nodes']:
        raise ValueError('Mismatched drive grids')
    va,vb=values(a),values(b)
    computed={}
    for k in va:
        x=curve_metric(k,va[k],vb[k],a,b,np.arange(len(a)))
        for g in ('common_worst','local_worst','sweep_extrema_worst'):
            w=x[g]
            w['family15']=w.pop('L1')
            w['family5']=w.pop('L2')
            if 'fine_index' in w:
                w['family5_index']=w.pop('fine_index')
        computed[k]=x
    equivalent(computed,doc['metrics'],'metrics')
    phase_delta=np.array([(y['fitted_alpha_mod180_deg']-x['fitted_alpha_mod180_deg']+90)%180-90 for x,y in zip(a,b)])
    i=int(abs(phase_delta).argmax())
    equivalent(dict(absolute_deg=abs(phase_delta[i]),signed_deg=phase_delta[i],index=i,sweep=a[i]['direction'],
                    theta_deg=a[i]['theta_deg']),doc['largest_wrapped_fit_angle_difference_deg'],'phase')
    source_releases=[{(r['from_index'],r['release']):r for r in g['releases']} for g in native]
    union=list(dict.fromkeys((*source_releases[0],*source_releases[1])))
    matched=set(source_releases[0])&set(source_releases[1])
    equivalent(dict(family15=len(source_releases[0]),family5=len(source_releases[1]),matched=len(matched),
                    union=len(union)),doc['release_counts'],'release coverage')
    pairs=[]
    for idx,hand in union:
        before,after=(x.get((idx,hand)) for x in source_releases)
        pairs.append(dict(from_index=idx,release=hand,direction=a[idx]['direction'],theta_deg=a[idx]['theta_deg'],
                          family15=released(before) if before else None,family5=released(after) if after else None))
    equivalent(pairs,doc['releases'],'release rows')
    for end in doc['endpoints']:
        j=end['index']
        equivalent(dict(index=j,theta_deg=a[j]['theta_deg'],direction=a[j]['direction'],
                        family15_potential_J=a[j]['total_potential_J'],family5_potential_J=b[j]['total_potential_J'],
                        family15_C_mm=a[j]['projected_C_mm'],family5_C_mm=b[j]['projected_C_mm']),end,'endpoints')
    equivalent(dict(index=9,theta_deg=b[9]['theta_deg'],family15=a[9]['stability_check'],family5=b[9]['stability_check']),
               doc['spectral_at_outward_90'],'90-degree native spectra')
    table=result/doc['csv']['file']
    if digest(table)!=doc['csv']['sha256']:
        raise ValueError('CSV checksum differs')
    with table.open(newline='') as stream:
        rows=list(csv.DictReader(stream))
    if len(rows)!=len(a):
        raise ValueError('CSV state count differs')
    for i,(raw,u,v) in enumerate(zip(rows,a,b)):
        for k,value in raw.items():
            if k.endswith(('_family15','_family5')):
                q=u if k.endswith('_family15') else v
                name=k.rsplit('_',1)[0]
                number=(q[name] if name in q else q['fingers'][int(name.startswith('minus'))]['outward_center_force_N'])
                equivalent(number,float(value),f'CSV/{i}/{k}')
        for k,vv in dict(index=i,sweep=u['direction'],theta_deg=u['theta_deg'],run5=int(SPECS[1]['run_id']),
                case5=SPECS[1]['case'],cycle15_sha256=doc['source_family15']['cycle_sha256'],
                cycle5_sha256=doc['source_family5']['cycle_sha256']).items():
            equivalent(vv,csv_value(raw[k]),f'CSV/{i}/{k}')
    print('Matched',len(a),'loaded phases,',len(matched),'common and',len(union),'union release records')


if __name__=='__main__':
    main()
