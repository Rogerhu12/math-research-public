"""Compare the actual saved H.2 endpoint with the measured signed-zero endpoint."""
import hashlib
import io
import json
from pathlib import Path
import sys
from zipfile import ZipFile
import numpy as np


def need(test, message):
    if not test:
        raise ValueError(message)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def raw(a):
    return sha(np.ascontiguousarray(a,dtype='<f8').tobytes())


registration,zip_path=map(Path,sys.argv[1:])
p=json.loads(registration.read_text());data=zip_path.read_bytes()
need(len(data)==p['artifact']['size_bytes'] and sha(data)==p['artifact']['sha256'],'Different ZIP')
project=Path(__file__).resolve().parents[1]
receipt=(project/p['actual_run_directory']/'run.json').read_bytes()
need(sha(receipt)==p['member_identities']['run.json']['sha256'],'Different producer receipt')
manifest=json.loads(receipt);outputs=manifest['outputs']
need(manifest['run_id']==p['run'] and manifest['source_sha']==p['source_sha'] and
     manifest['case']==p['case'] and manifest['solver_step']=='failure','Different physical producer')
with ZipFile(io.BytesIO(data)) as z:
    def member(path):
        b=z.read(path);need(len(b)==outputs[path]['bytes'] and sha(b)==outputs[path]['sha256'],path)
        return b
    def field(path):
        with np.load(io.BytesIO(member(path)),allow_pickle=False) as f:
            x=f['x'].copy();e=f['extra'].copy();meta=json.loads(f['metadata'].item())
        need(x.shape==(832,) and e.shape==(6,) and raw(x)==meta['x_sha256'] and raw(e)==meta['extra_sha256'],path)
        return (x,e),meta
    initial,m0=field(p['original_psi_seed_member'])
    terminal,mt=field(p['terminal_member'])
    ptr=json.loads(member('progress.json'));trace=json.loads(member('natural_direction.json'))
    need(mt['contract']==m0['contract']==ptr['contract']==trace['owner']['contract'] and ptr['observed']==mt['observed'] and
         trace['owner']['x']==raw(initial[0]) and trace['owner']['extra']==raw(initial[1]) and
         trace['admitted'] and trace['terminal_stationary'],'Different material shift seed or endpoint')
    observed=[trace['endpoint_x_sha256'],trace['endpoint_pose_sha256']]
    need(observed==[mt['observed']['x_sha256'],mt['observed']['extra_sha256']],'Different measured endpoint')
    measured=tuple(0.*v for v in initial)
    need(all(raw(m)==h and np.array_equal(m,t) and np.array_equal(t,np.zeros_like(t)) and not np.signbit(t).any()
             for m,t,h in zip(measured,terminal,observed)),'The two states differ beyond IEEE signed zeros')
    print(json.dumps(dict(zip_sha256=sha(data),field_member=p['terminal_member'],saved_x_sha256=raw(terminal[0]),
          saved_pose_sha256=raw(terminal[1]),measured_x_sha256=raw(measured[0]),measured_pose_sha256=raw(measured[1]),
          shape_negative_zero_count=int(np.count_nonzero(np.signbit(measured[0]))),
          pose_negative_zero_count=int(np.count_nonzero(np.signbit(measured[1]))),physical_coordinate_difference=0.)))
