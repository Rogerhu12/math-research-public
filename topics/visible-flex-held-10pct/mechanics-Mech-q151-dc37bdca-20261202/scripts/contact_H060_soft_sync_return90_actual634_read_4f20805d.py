"""Read the recorded H060 soft/sync return 90-degree equilibrium from its signed archive."""
import argparse
import hashlib
import io
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np

RUN='47408445327'
CASE='contact-H060-soft-sync-return90-actual-634-current-G5-Newton'
RUN_SHA='45dc96be1f745a76f97d3a52662d1804edb3aa0eb7132147bc5f1684da0735b5'
ZIP_SHA='3ba9765f26c23e584ee678f8de1f7a049ad832264c6ec00bdeb015544ff9ccaf'


def digest(payload):
    return hashlib.sha256(payload).hexdigest()


def read(run,archive):
    if digest(run.read_bytes())!=RUN_SHA or digest(archive.read_bytes())!=ZIP_SHA:
        raise ValueError('The supplied manifest or equilibrium archive differs')
    manifest=json.loads(run.read_bytes())
    if manifest['run_id']!=RUN or manifest['case']!=CASE or manifest['solver_step']!='success':
        raise ValueError('Different soft/sync equilibrium')
    with ZipFile(archive) as files:
        def get(path):
            data=files.read(path)
            if digest(data)!=manifest['outputs'][path]['sha256']:
                raise ValueError('Different physical member '+path)
            return data
        def doc(name):
            return json.loads(get(name))
        terminal=doc('field/terminal.json')
        progress=doc('sync_newton_progress.json')
        spec=doc('field/spectrum.json')
        final=terminal['final']
        if not (terminal['stage']=='complete' and terminal['origin']['index']==126 and
                terminal['origin']['direction']=='decreasing' and final==progress['final'] and
                spec['owner']==[final['x_sha256'],final['d_sha256'],terminal['operator']] and
                terminal['spectrum_sha256']==manifest['outputs']['field/spectrum.json']['sha256']):
            raise ValueError('Different measured state or stability owner')
        members=['field/terminal.json','field/spectrum.json','field/progress.json','sync_newton_progress.json']
        endpoint='field/'+terminal['endpoint']
        members.append(endpoint)
        with np.load(io.BytesIO(get(endpoint)),allow_pickle=False) as values:
            for key,n in [('x',639),('d',2)]:
                v=values[key]
                if v.shape!=(n,) or digest(v.tobytes())!=final[key+'_sha256']:
                    raise ValueError('Different terminal '+key)
        for key,rec in terminal['gradient_arrays'].items():
            path='field/'+rec['path']
            members.append(path)
            with np.load(io.BytesIO(get(path)),allow_pickle=False) as values:
                a=values['values']
                if list(a.shape)!=rec['shape'] or digest(a.tobytes())!=rec['raw_sha256']:
                    raise ValueError('Different measured '+key)
    face=terminal['face']
    axes={k:dict(stationary=v['stationary'],projected_inf=v['actual']['projected_inf'],
                membrane_J=v['actual']['membrane_J'],bending_J=v['actual']['bending_J'],
                total_potential_J=v['actual']['total_potential_J'])
          for k,v in terminal['source_axes'].items()}
    return dict(source=dict(run=RUN,case=CASE,job=145305276762,source_sha=manifest['source_sha'],
         artifact_id=15889864231,zip_bytes=archive.stat().st_size,zip_sha256=ZIP_SHA,run_sha256=RUN_SHA),
         origin=terminal['origin'],dimensions=dict(shell_coefficients=639,control_rows=7,shell_allowed=632,independent_springs=2),
         actual=final,independent_source=axes,terminal_spectrum=terminal['spectrum_head'],
         face=dict(grid=face['grid'],envelope=face['envelope'],common_rule_radial=face['radial']['passes'],
                   common_rule_angular=face['angular']['passes'],
                   relative_to_fine={axis:{k:v['relative_to_fine'] for k,v in face[axis]['items'].items()}
                                     for axis in ('radial','angular')}),
         hand=terminal['hand'],world_finger_forces=progress['finger_vectors'],
         equilibrium_and_spectrum_members={name:manifest['outputs'][name] for name in members},
         scope='One returning soft-finger, synchronous-end 90-degree point at K12/M8, F15 plus twelve material directions. G5x512 and the two independent rules use the same 48x1536 finger grid with penalty 128. The finer finger discretization, neighbouring displacement spaces, step and complete chronology are separate comparisons.')


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('run','archive','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args()
    a.out.write_text(json.dumps(read(a.run,a.archive),indent=2,allow_nan=False)+'\n')
