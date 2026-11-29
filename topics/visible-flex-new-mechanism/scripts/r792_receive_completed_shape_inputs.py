"""Administrative recovery of the exact R773 shell inputs and completed R734/R735 rays."""
import hashlib
import json
import os
from fractions import Fraction as F
from pathlib import Path
import time
import zipfile
from completed_artifact_prefetch_20261128 import receive,verified_metadata,require,plain
from r754_ranged_zip import RangedArchive
from r773_original_bytes_prepare import unpack_index
from r785_saved_bridge_rows import PACKS as ORIGINAL_PACKS,L0,B,LEFT,RIGHT,RHO,native_address
from r785_receive_paid_cap_inputs import checked

PACKS=dict(ORIGINAL_PACKS)
PACKS['prepared_8_32_7_4_13']=(7521054,'2bd6c321270a586c90be55d91b38d3a348bce5cee7f2fee8f9d68d8549884338')

def addresses():
    keys=set(PACKS)
    for n in (0,1):
        L=L0/2**n;d=L/B
        edges=(F(1,2),F(1,2)+d/2,F(1,2)+d,F(3,4)-d,F(3,4)+d,1-d,1-d/2,F(1))
        for lo,hi in zip(edges,edges[1:]):
            for i in range(5):
                x=L*(lo+(hi-lo)*i/4)
                if LEFT<=x<=RIGHT:
                    for side,rho in RHO.items():
                        for j in (2,3):keys.add(native_address(side,j,rho*(B-side*x))[1])
    return keys


def main():
    req=json.loads(Path(os.environ['R792_REQUEST']).read_bytes())
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()=='rogerhu12/math-research-public','Public Actions only.')
    start=time.monotonic();tmp=Path(os.environ['RUNNER_TEMP']);root=Path('r792-sources')
    root.mkdir(exist_ok=False);logs=tmp/'r792-paid';logs.mkdir(exist_ok=True)
    src=req['completed_sources'];report=dict(science=0,old_log_requests=0,completed=False,members=[])
    try:
        spec=src['r773'];verified=verified_metadata(spec)
        with RangedArchive(spec,authenticated=True) as arch,zipfile.ZipFile(arch) as z:
            ix=unpack_index(z);parent=root/'r773';parent.mkdir()
            for name in ('final.json','ledger.json'):
                n,h=src['r773_documents'][name];raw=checked(z,ix,name,n,h,parent)
                report['members'].append([name,n,h])
                if name=='ledger.json':ledger=json.loads(raw)
            if {k:list(v) for k,v in PACKS.items()}!=src['r773_prepared_originals']:raise ValueError('Wrong prepared input.')
            for key,s in PACKS.items():
                if tuple(ledger['kept'][key])!=s:raise ValueError('Original paid prepared source differs.')
            for key in sorted(addresses(),key=lambda name:ix[name+'.npz'].header_offset):
                n,h=ledger['kept'][key];checked(z,ix,key+'.npz',n,h,parent)
                report['members'].append([key+'.npz',n,h])
            report['parent']=dict(provider=verified,etag=arch.etag,ranges=arch.ranges,bytes=arch.bytes_received,
                                  full_zip_sha_recomputed=False)
        temp=tmp/'r792-shared-originals.zip';report['shared']=receive(src['r738_receiver'],temp)
        old=Path('topics/visible-flex-new-mechanism/computations/request-r745-thick-true-two-valley-kernel-20261128.json').read_bytes()
        require(hashlib.sha256(old).hexdigest()==src['r745_request_sha'],'Wrong shared-source member bindings.')
        files=json.loads(old)['completed_sources']['files']
        with zipfile.ZipFile(temp) as z:
            ix=unpack_index(z)
            for name in ('r738/r734-original-tail.jsonl','r738/r734-original-final.json','r735-central.jsonl','r735-final.json'):
                d=files[name];n,h=d['bytes'],d['sha256'];checked(z,ix,name,n,h,root);report['members'].append([name,n,h])
        temp.unlink();report['completed']=True
    finally:
        report['administrative_seconds']=time.monotonic()-start
        (logs/'transport.json').write_text(plain(report)+'\n');print('R792_TRANSPORT',plain(report),flush=True)


if __name__=='__main__':main()
