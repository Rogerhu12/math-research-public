"""Read the 4197-direction field, face locations and saved independent-source cursor."""
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np
import read_H020_H060_H080_registered_grip_paths_from_244_actual_archives_4f20805d as signed

require=signed.require
PART='field/independent/g5t8192/current_source_partial.npz'


def take(z,name):
    return json.loads(z.read(name))


def raw(a):
    return sha256(np.ascontiguousarray(a).tobytes()).hexdigest()


def index(z):
    result={}
    for name in z.namelist():
        path=Path(name)
        require(not path.is_absolute() and '..' not in path.parts and name not in result,'Unexpected original member')
        if name.endswith('/'):continue
        sha=sha256()
        with z.open(name) as f:
            for chunk in iter(lambda:f.read(4<<20),b''):sha.update(chunk)
        result[name]=dict(bytes=z.getinfo(name).file_size,sha256=sha.hexdigest())
    return result


def collect(z,p,a):
    reg=signed.previous.signed(p['original_resume'])
    require(p['original_resume'][1] in p['job']['args'] and
            p['job']['script']==Path(p['producer'][0]).name and
            sha256((signed.previous.BASE/p['producer'][0]).read_bytes()).hexdigest()==p['producer'][1]
            and p['archive']['archive_name'].endswith('-1-'+p['job']['name']),
            'Different numerical producer or restart request')
    members=index(z)
    o=a.out
    signed.compact.compact(o/'original_member_signatures.json',dict(archive=p['archive'],members=members))
    stops={name:dict(reference=members[name],observed=take(z,name)) for name in members
           if (name.startswith('failure') or name.startswith('incomplete')) and name.endswith('.json')}
    report=dict(archive=p['archive'],original_resume=p['original_resume'],observed_stops=stops,
                available_terminal='field/terminal.json' in members,new_equilibria=0,new_source_integrations=0)
    signed.compact.compact(o/'original_stop_and_source_cursor.json',report)
    if not report['available_terminal']:return
    t=take(z,'field/terminal.json');ptr=take(z,'field/progress.json')
    f=t['final'];co=ptr['model_contract'];n='field/'+ptr['file']
    require(t['endpoint_sha256']==ptr['state_sha256']==members[n]['sha256']==reg['endpoint_sha256']
        and t['operator']==reg['operator'] and f==ptr['observed'] and t['full_allowed']==4197
        and t['origin']==ptr['origin'] and t['origin']['index']==16
        and f['source_rule']=='g5t4096' and f['projected_inf']<=2.e-5 and
        co['coordinates']==[4191,4203] and co['allowed']==[4185,4197] and co['contact']==[96,3072,256.]
        and co['h']==.6 and f['operator_identity']==reg['operator'],'Different accepted held control')
    with np.load(BytesIO(z.read(n)),allow_pickle=False) as v:
        x,d=v['x'],v['d']
        require(x.shape==(4203,) and d.shape==(2,) and not d.any() and
              raw(x)==reg['x_sha256']==ptr['x_sha256'] and raw(d)==reg['d_sha256']==ptr['d_sha256'],
              'Different fixed-gap field')
    gp='field/saved_g5_'+reg['x_sha256']+'.npz'
    require(members[gp]['sha256']==reg['members'][gp],'Different original 4096 source')
    with np.load(BytesIO(z.read(gp)),allow_pickle=False) as v:
        md=json.loads(v['metadata'].item())
        require(raw(v['gradient'])==md['g']==reg['raw_material_gradient'] and md['x']==reg['x_sha256']
                and md['owner']==reg['operator'],'Different retained 4096 gradient')
    axes={}
    for tag,val in t['source_axes'].items():
        obs=val['actual']
        require(obs['x_sha256']==reg['x_sha256'] and obs['d_sha256']==reg['d_sha256'] and
                obs['operator_identity']==reg['operator'],'Different independent source control')
        grad=val['shell_gradient'];member='field/independent/'+tag+'/'+grad['path']
        require(members[member]['sha256']==grad['npz_sha256'],'Different independent derivative')
        axes[tag]=val
    require('g3t4096' in axes and axes['g3t4096']['stationary'],'Missing retained G3/4096 result')
    report.update(archive_terminal=members['field/terminal.json'],stage=t['stage'],original_state=members[n],
                  endpoint=reg['endpoint_sha256'],x=reg['x_sha256'],d=reg['d_sha256'],operator=reg['operator'],
                  accepted=f,received_axes=axes,terminal_face=t.get('face'),
                  retained_spectrum_fields={k:t[k] for k in ('spectrum','spectrum_head','effective_classification') if k in t})
    if 'phase_comparison.json' in members:
        phase=take(z,'phase_comparison.json')
        require(phase['plan_sha256']==reg['original_plan_sha256'] and phase['origin']['index']==16,'Different phase readback')
        report['phase_record']={k:phase[k] for k in ('stage','terminal_sha256','source_axes','spectrum_head','effective_classification') if k in phase}
    start='field/received_8192_tiles.json'
    if start in members:report['received_cursor']=take(z,start)
    if PART in members:
        with np.load(BytesIO(z.read(PART)),allow_pickle=False) as v:
            require(set(v.files)=={'sums','gradient','peaks','metadata'},'Different source partial member set')
            md=json.loads(v['metadata'].item());sid=json.loads(md['identity'])
            sums,gg,pk=v['sums'],v['gradient'],v['peaks']
            require(sid['endpoint']==reg['endpoint_sha256'] and sid['x']==reg['x_sha256']
                and sid['travel']==reg['d_sha256'] and sid['operator']==reg['operator'] and sid['h_mm']==.6
                and sid['size']==4203 and sid['execution']==p['scalar_execution'] and sid['W']==co['shell_allowed_sha256']
                and sid['A']==co['pose_rows_sha256'] and abs(sid['angle_rad']-np.deg2rad(80.))<1.e-11
                and sid['origin']==t['origin'] and type(md['next_tile']) is int and 0<md['next_tile']<=sid['tiles']
                and [raw(w) for w in (sums,gg,pk)]==md['payload']
                and sums.shape==(3,) and gg.shape==(4203,) and pk.shape==(3,2)
                and all(np.isfinite(w).all() for w in (sums,gg,pk)) and sums[2]>0
                and np.all(pk[:,0]<=pk[:,1]),'Different signed independent source cursor')
            if start in members:
                before=report['received_cursor']
                require(before['schedule']==sid['schedule'] and before['endpoint']==reg['endpoint_sha256']
                    and before['operator']==reg['operator'] and before['x']==reg['x_sha256']
                    and before['source']==sid['source'] and before['tiles']==sid['tiles']
                    and before['next_tile']<=md['next_tile'],'Different origin of measured source progress')
            report['current_cursor']=dict(next_tile=md['next_tile'],tiles=sid['tiles'],
                remaining=sid['tiles']-md['next_tile'],member=members[PART],identity=sid,payload=md['payload'])
    face='field/actual_strain_peaks_at_the_4197_field.json'
    if face in members:
        m=take(z,face);identity=m['identity'];record=m['measurement']
        require(identity['endpoint']==reg['endpoint_sha256'] and identity['operator']==reg['operator']
            and identity['x']==reg['x_sha256'] and identity['d']==reg['d_sha256']
            and identity['index']==16 and identity['fingers']==t['hand']['fingers']
            and identity['reader']==p['face_reader'] and m['extrema']==record['extrema'],
            'Different source of the measured strain extrema')
        for label in ('middle','exterior','interior'):
            lo,hi=[m['extrema'][label+'_'+word]['strain'] for word in ('min','max')]
            require(m['envelope'][label+'_max_abs_strain']==max(abs(lo),abs(hi)),'Different surface envelope')
        report['face']=dict(member=members[face],grid=identity['grid'],envelope=m['envelope'],extrema=m['extrema'])
    if 'g5t8192' in axes:
        require(axes['g5t8192']['actual']['source_rule']=='g5t8192','Different completed independent rule')
    signed.compact.compact(o/'original_stop_and_source_cursor.json',report)


def run(a,p):
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        body=Path(tmp)/'signed_source.zip'
        signed.source.archive.archive_download(p['archive'],body)
        with ZipFile(body) as z:collect(z,p,a)
