"""Read two registered G5/256 meridian surveys of the same five L2 and L3 physical fields."""
import argparse
from pathlib import Path
import hashlib
import json


STRAINS = {'middle':'mid', 'exterior':'exterior', 'interior':'interior', 'both_faces':'surface'}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def checked(file, sha):
    data = file.read_bytes()
    require(hashlib.sha256(data).hexdigest()==sha, f'Changed signed source {file}')
    return json.loads(data)


def peak(case, level, name):
    p = case['sampled_peak_256'][level][name]
    locations = [dict(value=p['value'], q=p['q'], side=p['side'], azimuth_deg=p['azimuth_deg'], location=p['chart'])]
    traces = [t for t in case['exact_material_traces_256'] if t['level']==level]
    require(len(traces)==4 and len({(t['side'],t['q']) for t in traces})==4,'Incomplete original material traces')
    for t in traces:
        v = t['peaks'][STRAINS[name]]
        locations.append(dict(value=v['value'],q=t['q'],side=t['side'],azimuth_deg=v['azimuth_deg'],location=t['trace']))
    return max(locations, key=lambda row:row['value'])


def reduce_group(base, source):
    source_root = base/source['base']
    manifest = checked(source_root/'run.json',source['run_sha256'])
    member = 'outer_anchor_distributions.json'
    require(manifest['source_sha']==source['producer'] and manifest['solver_step']=='success' and
            manifest['outputs'][member]['sha256']==source['report_sha256'],'Wrong survey producer')
    doc = checked(source_root/'output'/member,source['report_sha256'])
    archive = doc['panel_archive']
    require(archive['half_order']==['even128','odd128'] and doc['coverage_per_half']==556 and
            not doc['new_equilibria'] and not doc['new_tangents'] and doc['read_only'] and
            manifest['outputs'][archive['member']]['sha256']==archive['sha256']==source['panels_sha256'] and
            set(source['actual_fields'])==set(doc['cases']), 'Incomplete measured range or source panel data')
    out = {}
    for name, c in doc['cases'].items():
        require(c['x_sha256']==source['actual_fields'][name] and len(set(c['x_sha256']))==2 and
                set(c['source_replays'])=={'L2_original_128','L3_original_128','L3_combined_256'},
                'Changed physical parent or source replay')
        levels = {}
        for level in ('L2','L3'):
            um,ub = c['integrated_256'][level]
            levels[level] = dict(membrane_J=um,bending_J=ub,total_J=um+ub,
                                 peaks={k:peak(c,level,k) for k in STRAINS})
        lo, hi = levels.values()
        pairs = {k:(lo[k],hi[k]) for k in ('membrane_J','bending_J','total_J')}
        pairs.update({k:(lo['peaks'][k]['value'],hi['peaks'][k]['value']) for k in STRAINS})
        gaps = {k:abs(a-b)/abs(b) for k,(a,b) in pairs.items()}
        replay = {label:max(abs(x) for x in row['absolute_difference']) for label,row in c['source_replays'].items()}
        out[name] = dict(h_mm=c['h_mm'],control=c['control'],actual_C_mm=c['actual_C_mm'],
                         source_points=c['point_sha256'],actual_fields=c['x_sha256'],
                         original_producers=c['original_producers'],measured=levels,
                         relative_to_L3=gaps,above_two_percent=[k for k,v in gaps.items() if v>.02],
                         maximum_source_replay_absolute=replay,
                         largest_net_panel={k:v[0] for k,v in c['largest_pointwise_energy_redistribution_panels'].items()})
    return out


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('base',type=Path)
    parser.add_argument('registration',type=Path)
    parser.add_argument('out',type=Path)
    args=parser.parse_args()
    registry=json.loads(args.registration.read_bytes())
    groups={s['family']:reduce_group(args.base,s) for s in registry['sources']}
    require(len(groups['H'])==4 and len(groups['D'])==1,'Different number of requested sources')
    args.out.write_text(json.dumps(dict(registration=registry,materials=groups,
        scope='Response differences in each original F15 meridian pair at common material G5/256. Peak values include both equators and both control rings.'),
        sort_keys=True,indent=2,allow_nan=False)+'\n')
