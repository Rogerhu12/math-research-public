"""Read the two completed 223 grip archives and the completed 234 grip archive at their actual stopping points."""
import argparse
import json
from pathlib import Path
from zipfile import ZipFile
from tempfile import TemporaryDirectory

import read_H080_soft_sync_two_hand_releases_and_H020_free_actual_stops_4f20805d as original

require,signed,save=original.require,original.signed,original.save
CASES={'H040_soft_sync':('compliant-sync',.4,'compliant','synchronous',632,2),
       'H060_soft_free':('H060-compliant-free',.6,'compliant','free_yaw',633,2),
       'H080_fixed_sync':([.8,'fixed','sync'],.8,'fixed','synchronous',632,0)}


def collect(z,spec,bounds,out):
    failures=original.failed(z)
    # Preserve any producer spelling of its stopping diagnostic, including double underscores.
    for name in sorted(z.namelist()):
        if '/' not in name and name.startswith('failure') and name.endswith('.json') and name not in failures:
            b=z.read(name)
            failures[name]=dict(bytes=len(b),sha256=original.sha(b),original=json.loads(b))
    save(out/'original_failures.json',failures)
    raw_request=signed(spec['original_request'])
    if 'actual_archive' in raw_request:
        reg=raw_request['actual_archive'];opt='--plan'
    else:
        reg=raw_request;opt='--resume'
    j=signed(spec['original_job']);args=j['args']
    require(j['name']==spec['case'] and j['script']==Path(spec['entry'][0]).name and
            original.sha((original.held.BASE/spec['entry'][0]).read_bytes())==spec['entry'][1] and
            args[args.index(opt+'-sha256')+1]==spec['original_request'][1],'Different physical producer or incoming request')
    if 'source_path_progress.json' not in z.namelist():
        save(out/'result.json',dict(status='original_pointer_absent',archive_sha256=spec['archive_sha256'],stops=failures))
        return
    raw=z.read('source_path_progress.json');h=json.loads(raw)
    fixture,thickness,waist,pole,allowed,springs=CASES[spec['label']]
    model=h['physical_model']
    require(h['schema']=='q151-held-source-path-progress-v1' and model==reg['physical_model'] and
            model['fixture']==fixture and reg['allowed_shell']==allowed and reg['spring_coordinates']==springs and
            model['spring_coordinates']==springs and (spec['label']!='H040_soft_sync' or model['h_mm']==thickness) and
            h['request_sha256']==reg['source_registration_sha256'] and model['source_rule']=='g5t512',
            'Different original physical grip or material history')
    n=len(h['nodes']);rows=[];owner=original.sha(json.dumps(model,sort_keys=True).encode())
    require(sorted(map(int,h['nodes']))==list(range(n)) and all(h['nodes'].get(k)==v for k,v in reg.get('previous_nodes',{}).items()),
            'Different ordered original nodes')
    for i in range(n):
        rows.append(original.held.accepted(z,h,i,rows[-1] if rows else None,owner))
    prior=next(r for r in bounds['cases'] if (r['thickness_mm'],r['waist'],r['lower_pole'])==(thickness,waist,pole))
    first=prior['accepted_controls']
    require(first<=n and rows[first-1]['endpoint']==prior['current_endpoint'],'Different last published predecessor')
    save(out/'result.json',dict(case=spec['case'],archive_id=spec['archive_id'],archive_sha256=spec['archive_sha256'],
        thickness_mm=thickness,waist=waist,lower_pole=pole,physical_owner=owner,previous_count=first,
        previous_endpoint=rows[first-1]['endpoint'],accepted_count=n,pointer_sha256=original.sha(raw),accepted=rows[first:],
        next_control_candidates={k:c for k,c in h['candidates'].items() if c['index']==n},
        original_stop_members={k:v['sha256'] for k,v in failures.items()},new_equilibria=0,new_source_integrations=0))


def main(a):
    p=signed([a.plan,a.plan_sha256]);bounds=signed(p['published_loads'])
    require(bounds['accepted_case_control_pairs']==227,'Different previously received counts')
    for k,sha in p['operators'].items():
        require(original.sha((original.held.BASE/k).read_bytes())==sha,'Different original history reader')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    for spec in p['cases']:
        out=a.out/spec['label'];out.mkdir(exist_ok=True)
        with TemporaryDirectory(dir=a.grid_dir) as tmp:
            file=Path(tmp)/'signed.zip'
            original.archive.archive_download(spec,file)
            with ZipFile(file) as z:
                require(len(z.namelist())==len(set(z.namelist())),'Duplicate source name')
                collect(z,spec,bounds,out)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','grid-dir','out'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    main(parser.parse_args())
