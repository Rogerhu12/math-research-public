"""Read the original H010 free-amplitude field, accepted steps, and its G5 source coverage."""
import argparse
import inspect
import json
from hashlib import sha1
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np
import read_H010_low30_4035_saved_material_state_and_radial_residual_4f20805d as prior

archive, physics, require = prior.archive, prior.physical, prior.require
REPORT = 'H010_low30_combined_shoulder_and_material_response.json'


def g3_reader():
    source = inspect.getsource(prior.measured)
    edits = [
        ("stop = docs['boundary_budget.json']", "stop = docs.get('boundary_budget.json')"),
        ("stop['parameter_sha256']==identity['request'] and stop['retained_current_field_and_stage']",
         "(stop is None or stop['parameter_sha256'] in (identity['request'],p['resumed_request']))"),
    ]
    for before, after in edits:
        require(source.count(before)==1,'Different original G3 field reader')
        source=source.replace(before,after)
    env=dict(prior.measured.__globals__)
    exec(compile(source,__file__+'::measured_G3', 'exec'),env)
    return env['measured']


def cursor(z,names,report,tag,x):
    rule=report['source_axes'][tag]
    member='actual_sources/%s/sources/G%d-%d-%s.npz'%(tag,rule['order'],rule['nt'],x)
    if member not in names:
        return dict(member=member,available=False)
    state=physics.owner.geometry.signature([report['contract'],tag])
    step=2048//rule['nt']
    blocks=[(chart,side,j,min(j+step,rule['axes'][chart]['nodes'])) for side in (1,-1)
            for chart in ('shoulder','cap') for j in range(0,rule['axes'][chart]['nodes'],step)]
    expected=physics.owner.column.chord.data.history.nested.signature(dict(state=dict(source=state,x=x),rule=rule,blocks=blocks))
    raw=z.read(member)
    with np.load(BytesIO(raw),allow_pickle=False) as bank:
        g=bank['gradient'];done=int(bank['done'])
        require(g.shape==(4035,) and set(bank.files)=={'contract','done','energy','peak','gradient','minarea'} and
                0<done<=len(blocks) and str(bank['contract'])==expected and
                all(np.isfinite(bank[k]).all() for k in ('energy','peak','minarea','gradient')),
                'Different original physical field, material axes or source range')
        return dict(member=member,available=True,bytes=len(raw),sha256=archive.digest(raw),contract=expected,
                    gradient_sha256=physics.radial.digest(g),completed=done,total=len(blocks),complete=done==len(blocks),
                    accumulated_energy_J=bank['energy'].tolist(),accumulated_peaks=bank['peak'].tolist(),
                    minimum_area_ratio=float(bank['minarea'][0]))


def stage(z,names,report):
    key='correction/G5_even/correction/progress.json'
    if key not in names:return None
    raw=z.read(key);record=json.loads(raw)
    cur=record['field'];member='correction/G5_even/'+cur['member']
    rows=record['history'];parent=record['parent_x']
    for i,row in enumerate(rows):
        require(i==row['iteration'] and row['parent']==parent,'Disconnected original even-G5 correction')
        parent=row['current']
    with np.load(BytesIO(prior.take(z,member,cur['sha256'])), allow_pickle=False) as data:
        require(record['contract']==physics.owner.geometry.signature([report['contract'],'G5_even'])
                and str(data['contract'])==record['contract'] and int(data['iteration'])==cur['iteration']==len(rows)
                and physics.radial.digest(data['x'])==cur['x_sha256']==parent and data['x'].shape==(4035,)
                and physics.radial.digest(data['g'])==cur['g_sha256'] and data['g'].shape==(4035,),
                'Different last even-G5 material state or source-stage identity')
    return dict(progress=key,progress_sha256=archive.digest(raw),contract=record['contract'],field=cur,member=member,
                parent_x=record['parent_x'],accepted_steps=len(rows),stop=record.get('stop'),
                last_projected_inf=rows[-1]['maximum_projected_force'] if rows else None)


def read(a,p):
    plan=prior.registered(p)
    parent=json.loads(archive.original(archive.BASE/plan['source_registration'][0],plan['source_registration'][1]))
    earlier=json.loads(archive.original(archive.BASE/plan['actual_short_read'][0],plan['actual_short_read'][1]))
    old=prior.registered(parent)
    require(plan['maximum_actions']==24 and plan['current']==earlier['actual_field'] and old['h_mm']==.1 and old['degree']==30,
            'Different original field or continuation limit')
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path=Path(tmp)/'original.zip'
        archive.archive_download(p,path)
        with ZipFile(path) as z:
            names=set(z.namelist());require(len(names)==len(z.infolist()),'Duplicate member')
            marker=json.loads(z.read('measured_G3_continuation.json'))
            require(marker['new_request']==p['producer_request'][1] and marker['physical_plan']==parent['producer_request']
                    and marker['saved_field']==plan['current'] and marker['source_npz']==earlier['actual_G3']['source_sha256']
                    and marker['G3_steps']==120 and marker['maximum_actions']==24,'Different original G3 continuation')
            report=json.loads(z.read(REPORT));identity=json.loads(z.read('combined_identity.json'))
            require(archive.digest(z.read('combined_identity.json'))==parent['members']['combined_identity.json'][1]
                    and report['contract']==earlier['physical_contract'] and identity['control']==earlier['control'],
                    'Different measured shoulder and material space')
            present=[name for name in (REPORT,'combined_identity.json','boundary_budget.json') if name in names]
            progress=z.read(prior.PROGRESS)
            spec=dict(parent,resumed_request=p['producer_request'][1],members={k:[len(z.read(k)),archive.digest(z.read(k))] for k in present},
                      progress_size=len(progress),progress_git_sha1=sha1(b'blob '+str(len(progress)).encode()+b'\0'+progress).hexdigest())
            original=g3_reader()(z,spec,a.out)
            previous_rows=json.loads(progress)['history']
            require(len(previous_rows)>=120 and previous_rows[119]['current']==plan['current']['x_sha256']
                    and previous_rows[119]['source']['gradient_sha256']==plan['current']['g_sha256'] and
                    previous_rows[119]['maximum_projected_force']==plan['projected_inf'] and
                    len(previous_rows[119]['pcg_actions'])==3 and original['actual_embedded_work']==earlier['actual_embedded_work'] and
                    all(len(t['pcg_actions'])<=24 for t in previous_rows[120:]),
                    'Different source at the 120th retained iterate or changed embedded work')
            # prior.measured identifies the old physical producer internally. The data just read come from this archive.
            original['archive']={k:p[k] for k in ('run_id','job_id','archive_id','archive_bytes','archive_sha256','source_commit')}
            original['current_G5_assessed']=False
            archive.save(a.out/prior.RESULT,original)
            even=stage(z,names,report)
            result=dict(archive=original['archive'],original_stage=report.get('stage'),original_report_sha256=archive.digest(z.read(REPORT)),
                control=identity['control'],h_mm=.1,degree=30,dimensions=report['dimensions'],fixed_S_allowed=report['fixed_S_allowed'],
                contract=report['contract'],previous_request=parent['producer_request'],continuation=marker,
                G3_field=original['actual_field'],G3=original['actual_G3'],G3_history=original['history'],
                G5_even_correction=even,stops={k:json.loads(z.read(k)) for k in ('boundary_budget.json','failure.json') if k in names},
                new_integrations=0,new_equilibria=0)
            measured=report.get('actual_field')
            x=measured['x_sha256'] if measured else (even['field']['x_sha256'] if even else original['actual_field']['x_sha256'])
            sources={k:cursor(z,names,report,k,x) for k in physics.TAGS}
            result.update(latest_field_x=x,same_field_sources=sources,source_stationarity=None)
            if measured:
                with np.load(BytesIO(prior.take(z,measured['member'],measured['sha256'])),allow_pickle=False) as end:
                    require(str(end['contract'])==report['contract'] and physics.radial.digest(end['x'])==x and
                            all(sources[k]['complete'] and physics.radial.digest(end[g])==sources[k]['gradient_sha256']
                                for k,g in zip(physics.TAGS,('g3','g5_even','g5_odd'),strict=True)),'Different final material equilibrium sources')
                obs=report['source_observations']
                for k in physics.TAGS:
                    require(np.array_equal([obs[k][u] for u in physics.ENERGIES[:2]],sources[k]['accumulated_energy_J']) and
                            np.array_equal([obs[k][u] for u in physics.PEAKS[:3]],sources[k]['accumulated_peaks']),
                            'Different fine source energy or strain observations')
                require(report['source_stationarity']==all(obs[k]['qualified'] for k in ('G3','G5_even','G5_256')),
                        'Different original two-source qualification')
                result.update(measured_field=measured,source_stationarity=report['source_stationarity'],source_observations=obs,
                    G3_to_G5_even=report['G3_to_G5_even'],G5_even_to_G5_256=report['G5_even_to_G5_256'],
                    old_to_new_G5_even_same_rule=report['old_to_new_G5_even_same_rule'],
                    old_to_new_G5_256_with_equator_and_ring_traces=report['old_to_new_G5_256_with_equator_and_ring_traces'])
            archive.save(a.out/'H010_low30_4035_field_after_longer_source_search.json',result)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('grid-dir','out','request'):cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--request-sha',required=True)
    a=cli.parse_args();a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True)
    read(a,json.loads(archive.original(a.request,a.request_sha)))
