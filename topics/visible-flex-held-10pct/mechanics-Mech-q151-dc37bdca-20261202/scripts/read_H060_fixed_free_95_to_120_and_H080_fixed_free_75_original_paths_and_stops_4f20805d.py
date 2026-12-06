"""Read the measured 0.6 mm fixed/free 95 to 120 degree continuation from its physical archive."""
import argparse
from hashlib import sha256
import inspect
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import FunctionType
from zipfile import ZipFile

import read_H060_fixed_free_4131_measured_259_archive_after_80_degrees_4f20805d as prior


original=prior.original
require=original.require


def measured(z, config, out):
    registration=original.signed(config['registration'])
    job=original.signed(config['job'])
    before=original.signed(registration['measured_90_and_pending_95'])['cases'][0]
    require(registration['through_index']==24 and job['args'][job['args'].index('--through-index')+1]=='24' and
            before['accepted_count']==19 and before['accepted'][-1]['index']==18 and
            before['coordinates']['shell']==4131 and before['coordinates']['allowed_shell']==4125,
            'Different original 4131-coordinate competition window')
    raw=z.read('measured_4131_window_restart.json')
    marker=json.loads(raw)
    old=before['accepted'][-1]
    pending=before['next_candidates']['19/source_predecessor']
    require(marker['archive']==registration['source_archive']==before['original_archive'] and
            marker['through_index']==24 and marker['accepted_count']==19 and
            marker['previous_endpoint']==old['endpoint'] and marker['material_gradient']==old['material_gradient'] and
            marker['pending']['state']==pending['state'] and marker['pending']['x_sha256']==pending['x_sha256'] and
            marker['pending_material']['raw_gradient']==pending['actual_material']['gradient_sha256'],
            'Different measured 95 degree candidate or original G5 gradient')
    code=inspect.getsource(original.validate_worker)
    constraint="args[args.index('--through-index')+1]=='144'"
    require(code.count(constraint)==1,'Different original trajectory registration')
    env=dict(original.validate_worker.__globals__)
    exec(compile(code.replace(constraint, "args[args.index('--through-index')+1]=='24'"),
                 __file__+'::bounded_owner','exec'),env)
    collector=FunctionType(original.h6.__code__,dict(original.h6.__globals__,validate_worker=env['validate_worker']),
                           original.h6.__name__,original.h6.__defaults__,original.h6.__closure__)
    collector(z,config,out)
    doc=json.loads((out/'chronological_readback.json').read_bytes())
    rows=[]
    for part in doc['accepted_parts']:
        data=(out/part['member']).read_bytes()
        require(len(data)==part['bytes'] and original.digest(data)==part['sha256'],'Different measured chronological part')
        rows.extend(json.loads(data))
    n=len(rows)
    require(19==doc['received_input_controls']<=n==doc['accepted_count']<=25 and
            all(rows[18][k]==old[k] for k in ('index','theta_deg','endpoint','source_predecessor','x','d','operator',
                                               'material_gradient','source_step_sha256')) and
            all(rows[i]['index']==i and abs(rows[i]['theta_deg']-original.both_legs(i))<1e-10 and
                rows[i]['source_predecessor']==rows[i-1]['endpoint'] for i in range(19,n)),
            'Different predecessor or index at the measured 95 to 120 degree controls')
    return doc, rows, dict(member='measured_4131_window_restart.json',bytes=len(raw),sha256=sha256(raw).hexdigest())


def h6_window(a,p):
    config=p['physical']
    require(all(original.digest(Path(m.__file__).read_bytes())==p[k] for m,k in
                ((original,'reader'),(original.held,'held_reader'),(original.high,'high_source_reader'))),
            'Different original physical endpoint readers')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        folder=Path(tmp);verified=folder/'verified';verified.mkdir()
        path=folder/'original.zip';original.held.archive.archive_download(config['archive'],path)
        with ZipFile(path) as z:
            require(len(z.namelist())==len(set(z.namelist())),'Duplicate material source entry')
            doc,rows,marker=measured(z,config,verified)
            n=len(rows)
            stops={}
            for name,proof in doc['observed_stops'].items():
                data=original.checked(z,proof)
                stops[name]=dict(member=proof,diagnostic={k:data[k] for k in
                    ('type','error','message','reason','index','theta_deg','stage','status') if k in data}) if isinstance(data,dict) else proof
    added=rows[19:];parts=[]
    if added:
        filename='new_controls_019_to_%03d.json'%(n-1)
        file=a.out/filename;original.save(file,added);body=file.read_bytes()
        parts.append(dict(member=filename,first=19,stop=n,bytes=len(body),sha256=sha256(body).hexdigest()))
    result=dict(archive=config['archive'],original_pointer=doc['original_pointer'],window_restart=marker,
              received_archive=doc['incoming_prefix'],received_count=doc['incoming_count'],physical_model=doc['physical_model'],
              coordinates=doc['coordinates'],previously_published_controls=19,previous_endpoint=rows[18]['endpoint'],
              accepted_count=n,added_count=len(added),newly_received_parts=parts,last_accepted=rows[-1],
              interval_extrema=doc['interval_extrema'],next_candidates=doc['next_candidates'],
              existing_search=doc['existing_search'],original_stops=stops,first_return_reached=False,
              through_index=24,completed_requested_window=n==25,new_equilibria=0,new_source_integrations=0)
    original.save(a.out/'H060_fixed_free_4131_actual_95_to_120_window_and_stop.json',result)
    print(json.dumps(dict(accepted=n,previous=19,last_index=n-1,last_deg=rows[-1]['theta_deg'],
                          completed_window=n==25,stops=stops),allow_nan=False))

def h8_stop(a,config):
    job=original.signed(config['job'])
    req=original.signed(config['registration'])
    arc=config['archive']
    script,checksum=config['worker']
    require(original.digest((original.held.BASE/script).read_bytes())==checksum and
            job['script']==Path(script).name and job['args'][job['args'].index('--resume-sha256')+1]==config['registration'][1] and
            req['physical_model']['fixture']=='H080-fixed-free' and req['accepted_count']==15 and
            req['physical_model']['allowed_shell']==633 and req['physical_model']['spring_coordinates']==0 and
            req['requested_window']==dict(first_index=15,last_index=16,angles_deg=[75,80]) and
            arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+job['name'],'Different fixed-free window')
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path=Path(tmp)/'original_stop.zip'
        original.held.archive.archive_download(arc,path)
        with ZipFile(path) as z:
            names=z.namelist()
            require(len(names)==len(set(names)),'Duplicate held material archive member')
            stops={}
            for name in names:
                rel=Path(name)
                require(not rel.is_absolute() and '..' not in rel.parts,'Unexpected archive path')
                if rel.name.startswith('failure_') and name.endswith('.json') or rel.name in ('incomplete.json','selection.json'):
                    body=z.read(name)
                    require(len(body)<100000,'Unexpected size of original stop document')
                    doc=json.loads(body)
                    stops[name]=dict(bytes=len(body),sha256=original.digest(body),details=doc)
            pointer=None
            if 'source_path_progress.json' in names:
                h,reference=original.recorded(z,'source_path_progress.json')
                nodes=h['nodes']
                require(sorted(map(int,nodes))==list(range(len(nodes))),'Different saved source node order')
                pointer=dict(member=reference,number_of_stored_nodes=len(nodes),physical_model=h['physical_model'],
                             last_node=nodes.get(str(len(nodes)-1)),candidates_at_next_index={
                             k:v for k,v in h['candidates'].items() if v['index']==len(nodes)})
            summary=dict(archive=arc,registration=config['registration'],source_archive=req['archive_id'],
                         original_count=req['accepted_count'],actual_source_pointer=pointer,original_stops=stops,
                         archived_member_names=names,new_equilibria=0,new_source_integrations=0)
            original.save(a.out/'H080_fixed_free_actual_75_original_stop.json',summary)
            print(json.dumps(dict(case='H080',stop={name:{k:v['details'].get(k) for k in ('type','error','message')}
                             for name,v in stops.items() if isinstance(v['details'],dict)},pointer_present=pointer is not None),
                             allow_nan=False))


def main(a):
    p=original.signed([str(a.plan),a.plan_sha256])
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    errors={}
    for name,run,config in (('H080',h8_stop,p['fixed_free_75']),('H060',h6_window,p)):
        try:
            run(a,config)
        except Exception as exc:
            import traceback
            errors[name]=dict(type=type(exc).__name__,error=str(exc),traceback=traceback.format_exc()[-3000:])
            original.save(a.out/('read_error_'+name+'.json'),errors[name])
    require(not errors,'One of the original held archives could not be read: '+', '.join(errors))


if __name__=='__main__':
    args=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):args.add_argument('--'+key,type=Path,required=True)
    args.add_argument('--plan-sha256',required=True);main(args.parse_args())
