"""Rebuild the exact 1273..1333 signed append from actual retained NPZ files only."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np

EXPECTED = 'b87c10d1cf1057756684a83b6bf017837b03c144d584b6f0f63fcd3f69e2a653'
PREVIOUS = 'ef19bb5e8bf69019c91a47e2e380fa265e199cda462313f32bc33935abf3119a'
VERIFICATION = '4fe1202112f5af0f9169b4d99d35ee548602dcd9ecff7892a39acc9a91a8a0dd'
INVOCATION = 'd602b2e7b4a332022634e30da96424f64931270993a700b638f962e6010d5bdb'
RESOURCES = '38384a9034b3b077dd224246ed8f40ba93f87c17e54a0bbeb02fb185169fd179'
LOG = 'b2ceb38a7c93569d6a9bc3d20f89657bef7cc3f674a702e470b3d8e062e60750'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read_signed(path, expected):
    data=path.read_bytes()
    if sha(data)!=expected:raise ValueError('Changed historical receipt '+str(path))
    return data


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument('--bank',type=Path,required=True,help='Actual states/e16c6686387666b29c45 directory')
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    r=a.base/'results'
    prior=json.loads(read_signed(r/'free_shell_fold_K25_local_delta_4f20805d.json',PREVIOUS))
    checked=json.loads(read_signed(r/'free_shell_fold_K25_attempt3_verify_4f20805d.json',VERIFICATION))
    read_signed(r/'free_shell_fold_K25_attempt2_invocation_4f20805d.json',INVOCATION)
    read_signed(r/'free_shell_fold_K25_attempt2_resources_4f20805d.json',RESOURCES)
    read_signed(r/'free_shell_fold_K25_attempt2_solver_4f20805d.log',LOG)
    signature=prior['cache_directory_signature']
    if (prior['local_total']!=1272 or checked['last_delta_sha256']!=EXPECTED or checked['total']!=1333 or
        signature!=checked['cache_identity'] or a.bank.name!=signature):
        raise ValueError('Wrong original or local continuation signature')
    entries={}
    for file in a.bank.glob('*.npz'):
        with np.load(file,allow_pickle=False) as z:
            order=int(z['order'])
            if not 1273<=order<=1333:continue
            key=json.loads(str(z['key']))
            rec=json.loads(str(z['record']))
            if (set(z.files)!={'x','key','record','order'} or
                file.stem!=sha(json.dumps(key).encode())[:24] or not np.isfinite(z['x']).all() or not rec['stationary']):
                raise ValueError('Invalid local checkpoint '+str(file))
            name=f'states/{signature}/{file.name}'
            entries[name]=dict(key=key,npz_sha256=sha(file.read_bytes()),order=order,
                               raw_npy_payload_sha256={v+'.npy':sha(z[v].tobytes()) for v in z.files})
    if {v['order'] for v in entries.values()}!=set(range(1273,1334)) or len(entries)!=61:
        raise ValueError('The actual 61-file append is incomplete')
    skip={'signed_local_delta','terminal_status','source_invocation_sha256','source_log_sha256','source_resources_sha256','schema','local_total'}
    doc={k:v for k,v in prior.items() if k not in skip}
    doc.update(schema='q151-original-fold-chained-local-delta-v1',prior_local_delta_sha256=PREVIOUS,prior_local_total=1272,
               local_total=1333,new_sections=61,source_invocation_sha256=INVOCATION,source_log_sha256=LOG,source_resources_sha256=RESOURCES,
               signed_local_delta=entries,terminal_status='Original numerical subprocess returned -9 after 61 new stationary sections. Native lower-side roots are orders 1302 and 1314. Upper-side outward probes remain incomplete.')
    payload=(json.dumps(doc,indent=2,sort_keys=True)+'\n').encode()
    if sha(payload)!=EXPECTED:raise ValueError('The exact earlier numerical manifest was not recovered')
    if a.out.exists() and a.out.read_bytes()!=payload:raise ValueError('Conflicting destination')
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_bytes(payload)
    print(json.dumps(dict(bytes=len(payload),sha256=EXPECTED,sections=61)),flush=True)


if __name__=='__main__':main()
