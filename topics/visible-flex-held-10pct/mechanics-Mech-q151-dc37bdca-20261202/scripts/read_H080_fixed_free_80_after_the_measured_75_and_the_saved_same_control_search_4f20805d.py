"""Read the held 75 and 80 degree controls from their original material fields."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_two_fixed_free_windows_and_the_soft_synchronous_120_degree_control_4f20805d as prior

require = prior.require


def field(z, row):
    obs = json.loads(z.read('source_step_%03d.json' % row['index']))['actual']
    keys = ('projected_inf', 'constraint_residual', 'amplitude_ratio', 'projected_C_mm',
            'projected_S_mm', 'membrane_J', 'bending_J', 'total_potential_J', 'quadrature_strain_extrema')
    return dict(row, **{key: obs[key] for key in keys})


def stops(z):
    answer = {}
    for name in z.namelist():
        path = Path(name)
        if path.suffix == '.json' and (path.name.startswith('failure') or path.name in
                ('unresolved.json', 'incomplete.json', 'selection.json') or
                (len(path.parts)>1 and any(k in path.name for k in ('progress','cursor','partial','last_shell_H')))):
            record, source = prior.high.recorded(z, name)
            keys = ('type','error','reason','stage','index','done','next_tile','completed','total')
            answer[name] = dict(source=source, values={k:record[k] for k in keys if isinstance(record,dict) and k in record})
    return answer


def receive(a):
    case = prior.compact.signed([str(a.plan), a.plan_sha256])
    for path, signature in case['readers']:
        require(prior.digest((prior.compact.BASE/path).read_bytes())==signature, 'Changed chronological reader: '+path)
    req, args = prior.verify_request(case)
    model = req['physical_model']
    require(model['fixture']=='H080-fixed-free' and model['source_rule']=='g5t512' and
            (model['shape_dimension'], model['allowed_shell'], model['spring_coordinates'])==(639,633,0) and
            (model['A'], model['W'])==(req['control_rows_sha256'],req['allowed_frame_sha256']) and
            req['accepted_count']==16 and req['requested_window']==dict(first_index=15,last_index=16,angles_deg=[75,80]) and
            args[args.index('--registration-sha256')+1]==req['source_registration_sha256'] and
            args[args.index('--through-index')+1]=='144','Different registered fixed-gap history')
    checkrow = prior.compact.full_schedule_reader()
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        before, after = (Path(tmp)/name for name in ('received.zip','measured.zip'))
        download = prior.compact.held.archive.archive_download
        download(req,before)
        download(case['archive'],after)
        with ZipFile(before) as old, ZipFile(after) as z:
            require(all(len(v.namelist())==len(set(v.namelist())) for v in (old,z)), 'Duplicate member')
            parent, ref = prior.high.recorded(old,'source_path_progress.json')
            require(ref['sha256']==req['pointer_sha256'] and parent['physical_model']==model and
                    parent['request_sha256']==req['source_registration_sha256'] and
                    sorted(map(int,parent['nodes']))==list(range(16)) and
                    all(parent['nodes'][k]==v for k,v in req['previous_nodes'].items()), 'Changed incoming pointer')
            # The material writer hashes its native model, including float-valued pad entries.
            owner=sha256(json.dumps(parent['physical_model'],sort_keys=True).encode()).hexdigest()
            require(owner=='1dc7950abe962b35f1a9372f0fa89c58e0970e03bc3f2dcc97b16a75e39286a4','Changed archived material owner')
            last=None
            for i in range(16):
                last=checkrow(old,parent,i,last,owner)
            seed=prior.unfinished(old,parent,owner,16)['16/source_predecessor']
            require(last['endpoint']==req['last_accepted_endpoint'] and
                    all(seed['record'][k]==v for k,v in req['unfinished_candidates']['16/source_predecessor'].items()) and
                    seed['actual_material']['raw_gradient']==case['incoming_80_gradient'], 'Changed original 80-degree search')
            doc=dict(archive=case['archive'], producer=case['worker'], request=case['request'], job=case['job'],
                     incoming_archive_id=req['archive_id'], incoming_pointer=ref, incoming_80=seed,
                     original_stops=stops(z), new_integrations=0, new_equilibria=0,
                     incoming_75=field(old,last), accepted_80=None, force_comparison_at_75=None)
            if 'source_path_progress.json' not in z.namelist():
                doc.update(stage='source pointer absent from the new archive', accepted_count=None)
                return doc
            h,ref = prior.high.recorded(z,'source_path_progress.json')
            n=len(h['nodes'])
            require(h['schema']==parent['schema']=='q151-held-source-path-progress-v1' and h['physical_model']==model and
                    h['request_sha256']==parent['request_sha256'] and n in (16,17) and
                    sorted(map(int,h['nodes']))==list(range(n)) and all(h['nodes'][k]==v for k,v in parent['nodes'].items()),
                    'Changed incoming accepted nodes or control schedule')
            current_owner=sha256(json.dumps(h['physical_model'],sort_keys=True).encode()).hexdigest()
            require(current_owner==owner,'Changed material owner in the continued archive')
            rows=[]
            for i in range(n):
                rows.append(checkrow(z,h,i,rows[-1] if rows else None,current_owner))
            require(rows[15]==last,'Changed actual 75-degree field or source')
            doc.update(current_pointer=ref,accepted_count=n,pending=prior.unfinished(z,h,current_owner,n),
                       stage='80 degrees accepted' if n==17 else '80 degrees pending')
            if n==17:
                doc['accepted_80']=field(z,rows[16])
                forces=[r['observed']['finger_N'] for r in rows[14:17]]
                means=[sum(f)/2 for f in forces]
                doc['force_comparison_at_75']=dict(angles_deg=[70,75,80], finger_N=forces, mean_finger_N=means,
                       mean_change_75_to_80_N=means[2]-means[1],
                       local_peak_among_these_controls=means[1]>=max(means[0],means[2]))
            return doc


def publication(a, case):
    import re
    import shutil
    import urllib.error
    import urllib.request

    rec = case['archive']
    recover = prior.compact.held.archive.recover
    job = recover.metadata('/actions/jobs/'+str(rec['job_id']))
    step = next(s for s in job['steps'] if s['number']==12)
    require(job['run_id']==rec['run_id'] and job['head_sha']==rec['source_commit'] and
            step['name']=='Commit the small numerical receipts' and step['conclusion']=='failure',
            'Different receipt publication')
    answer = dict(job_id=job['id'], step=step['name'], conclusion=step['conclusion'], reason=None)
    endpoint = '/actions/runs/%s/attempts/%s/logs' % (rec['run_id'],job['run_attempt'])
    opener = urllib.request.build_opener(recover.NoRedirect())
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        try:
            response = opener.open(recover.api_request(endpoint), timeout=30)
        except urllib.error.HTTPError as exc:
            if exc.code not in (301,302,303,307,308): raise
            response = urllib.request.urlopen(exc.headers['Location'],timeout=40)
        path = Path(tmp)/'workflow_logs.zip'
        with response, path.open('wb') as stream:
            shutil.copyfileobj(response,stream)
        job_name = prior.compact.signed(case['job'])['name']
        with ZipFile(path) as z:
            matches = [i for i in z.infolist() if job_name in str(Path(i.filename).parent)
                       and Path(i.filename).name.endswith(step['name']+'.txt')]
            if len(matches)!=1 or matches[0].file_size>=100000: return answer
            m=matches[0]
            raw=z.read(m)
            answer['member']=dict(name=m.filename,bytes=len(raw),sha256=sha256(raw).hexdigest())
            lines=[line for line in raw.decode('utf-8').splitlines()
                   if re.search(r'error|fatal:|rejected|exceed|over (?:the )?limit|too large|cannot|would grow',line,re.I)
                   and not re.search(r'git config|token|authorization|credential|password|set -|##.group|Process completed with exit code',line,re.I)
                   and not re.search(r'raise |(^|\s)if |print\(',line) and len(line)<1000]
            if lines:answer['reason']=lines[-3:]
    return answer


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('out','grid-dir','plan'):parser.add_argument('--'+key,required=True,type=Path)
    parser.add_argument('--plan-sha256',required=True)
    a=parser.parse_args()
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    try:
        result=receive(a)
    except Exception as exc:
        prior.compact.save(a.out/'failure_H080_fixed_free_80_read.json',dict(type=type(exc).__name__,error=str(exc)))
        raise
    prior.compact.save(a.out/'actual_H080_fixed_free_80_after_75.json',result)
    try:
        evidence=publication(a,prior.compact.signed([str(a.plan),a.plan_sha256]))
    except Exception as exc:
        evidence=dict(step='Commit the small numerical receipts',conclusion='failure',reason=None,
                      diagnostic_status=type(exc).__name__)
    prior.compact.save(a.out/'observed_job_receipt_publication.json',evidence)
