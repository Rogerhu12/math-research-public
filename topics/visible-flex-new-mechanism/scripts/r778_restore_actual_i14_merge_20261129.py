"""Restore the first paid R778 job, preserving all byte receipts and the original solver fingerprint."""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sys
import time
import zipfile
from completed_artifact_prefetch_20261128 import receive,require,plain
from r773_original_bytes_prepare import unpack_index

ARCH='r778-immutable-first-parent.zip'
NOTE='r778-first-parent-hydration.json'
PREFIX='s01_t0_i14'
PENDING=PREFIX+'_merge_1cda731dbd2697f5'
FP='f93a3305b49901943882173fadd1cabcb155b0197c59000e1292a5831feaa060'
CHUNK=4*1024**2


def materialize(k,keys):
    m=re.match(r'^(s[0-9]+_t[0-9]+_i[0-9]+)_',k)
    if not m:return True
    successor=m[1]+'_successor'
    # solve() unconditionally uses the durable successor whenever present. No other iteration reads its side/column/leaf.
    return k==successor or successor not in keys


def stream(z,info,path=None):
    h=hashlib.sha256();n=0
    out=path.open('xb') if path is not None else None
    try:
        with z.open(info) as f:
            for b in iter(lambda:f.read(CHUNK),b''):
                n+=len(b);h.update(b)
                if out is not None:out.write(b)
    finally:
        if out is not None:out.close()
    return n,h.hexdigest()


def measured(d,spec):
    return len(d)==spec[0] and hashlib.sha256(d).hexdigest()==spec[1]


def merge_inputs(keys,meta):
    t,b,stop=meta['context'],meta['unit'],meta['key']
    require((t,b,stop)==({},'tsqr_merge',PENDING),'Other original unpaid boundary.')
    rg=re.compile(re.escape(PREFIX)+r'_leaf_([0-9]+)_([0-9]+)$')
    leaves=sorted((int(m[1]),int(m[2]),k) for k in keys if (m:=rg.fullmatch(k)))
    require(leaves and leaves[0][0]==0 and all(l[1]==r[0] for l,r in zip(leaves,leaves[1:])),'Original QR row partition differs.')
    arr=[l[2] for l in leaves]
    while len(arr)>1:
        nxt=[]
        for i in range(0,len(arr),2):
            if i+1==len(arr):nxt.append(arr[i]);continue
            a,b=arr[i:i+2];q=PREFIX+'_merge_'+hashlib.sha256((a+'|'+b).encode()).hexdigest()[:16]
            if q==stop:
                require(a in keys and b in keys and q not in keys,'Original child receipts or pending merge changed.')
                return [a,b],len(leaves)
            require(q in keys,'Earlier QR merge missing before the paid boundary.')
            nxt.append(q)
        arr=nxt
    raise ValueError('Pending merge not located in the complete original tree.')


def restore(root,cfg):
    spec=cfg['archive'];path=root/ARCH;start=time.monotonic();report=dict(new_science=0,old_logs=0)
    if (root/'ledger.json').exists():raise ValueError('Ambiguous first-job science directory.')
    # Never accept the textual DOI/digest alone: receive checks metadata, strong ETag and entire actual 5.83 GB SHA.
    report['archive']=receive(spec,path)
    with zipfile.ZipFile(path) as z:
        ix=unpack_index(z);f=z.read(ix['final.json']);l=z.read(ix['ledger.json'])
        require(measured(f,cfg['first_final']) and measured(l,cfg['first_ledger']),'Different first-job original metadata.')
        final,ledger=map(json.loads,(f,l));keys=ledger['kept']
        require(len(ix)==34626 and sum(i.file_size for i in ix.values())==24064038097 and
                len(keys)==34622 and not ledger['retired'],'Incomplete first-job member manifest.')
        require(final['fingerprint']==ledger['fingerprint']==FP and final['kind']=='paid_partial' and final['next_unpaid']==PENDING
                and final['last']==ledger['latest_state']=={'key':PREFIX+'_header','trust':.0016714865055211183}
                and final['pending']==ledger['pending'] and final['counts']==ledger['counts']==cfg['first_counts']
                and final['seconds']==ledger['cumulative_seconds']==2340.519048195
                and final['previous_seconds']==634.859746706,'Original checkpoint identity or costs changed.')
        sem=ledger['semantic'];old=json.loads(Path(os.environ['R778_REQUEST']).read_bytes())
        require(sem['sources']==old['source_sha256'] and sem['originals']==old['completed_sources']
                and hashlib.sha256(json.dumps(sem,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()==FP,'Original scientific fingerprint differs.')
        require(set(ix)=={k+'.npz' for k in keys}|{'ledger.json','final.json','original-final.json','completed-input-transport.json'},
                'Unexpected member in retained original.')
        children,leaves=merge_inputs(keys,ledger['pending'])
        select={k for k in keys if materialize(k,keys)}
        needed=sum(keys[k][0] for k in select)
        require(shutil.disk_usage(root).free>=needed+2*1024**3,'Insufficient space for the exact active checkpoint.')
        for k,(n,h) in keys.items():
            require(re.fullmatch(r'[a-zA-Z0-9_-]+',k) is not None,'Invalid checkpoint source name.')
            name=k+'.npz';size,digest=stream(z,ix[name],root/name if k in select else None)
            require((size,digest)==(n,h),'Original unpaid/paid byte change: '+name)
        require(all((root/(k+'.npz')).is_file() for k in children),'Incomplete restored unpaid merge operands.')
        (root/'ledger.json').write_bytes(l)
        (root/'first-original-final.json').write_bytes(f)
        # The original scientific main writes final.json after the new allocation. Keep the first literal separate.
        report.update(original_parent_name=ARCH,materialized=sorted(select),materialized_bytes=needed,
                     all_34622_objects_verified=True,omitted_materialized_duplicates=len(keys)-len(select),
                     preceding_merged_or_leaf_operands=children,current_job_complete_row_leaves=leaves,
                     parent_scientific_seconds=final['seconds'],original_parent_scientific_seconds=final['previous_seconds'],
                     counts_open=final['counts'],pending=PENDING,initial_fp=FP,administrative_seconds=time.monotonic()-start)
        (root/NOTE).write_text(plain(report)+'\n')
    print('R778_FIRST_RESTORED',plain({k:v for k,v in report.items() if k!='materialized'}),flush=True)


def bundle(root,cfg):
    report=json.loads((root/NOTE).read_bytes());path=root/ARCH
    require(path.stat().st_size==cfg['archive']['artifact_bytes'],'Original archive lost before publication.')
    with zipfile.ZipFile(path) as z:
        old=json.loads(z.read('ledger.json'))['kept']
    now=json.loads((root/'ledger.json').read_bytes())
    require(now['fingerprint']==FP,'Different closing scientific fingerprint.')
    removed=0
    for k in report['materialized']:
        file=root/(k+'.npz');orig=old[k]
        if now['kept'].get(k)!=orig:continue
        require(file.stat().st_size==orig[0],'Missing original materialized work at close.')
        with file.open('rb') as fd:require(hashlib.file_digest(fd,'sha256').hexdigest()==orig[1],'Changed original receipt.')
        # The exact same bytes remain in the immutable ZIP in this very output artifact.
        file.unlink();removed+=1
    report.update(duplicate_extractions_removed_after_science=removed,kept_after=len(now['kept']),
        cumulative_scientific_seconds=now['cumulative_seconds'],closing_pending=now['pending'],
        output_contract='Original archive plus only new/changed raw typed objects and complete cumulative ledger.')
    (root/NOTE).write_text(plain(report)+'\n')
    print('R778_RESUME_BUNDLE',removed,len(now['kept']),now['cumulative_seconds'],flush=True)


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()=='rogerhu12/math-research-public',
            'Public Actions byte restoration only.')
    cfg=json.loads(Path(os.environ['R778_RESUME_REQUEST']).read_bytes())['previous_allocation']
    root=Path(os.environ['RUNNER_TEMP'])/'r778-paid';root.mkdir(exist_ok=True)
    if len(sys.argv)!=2 or sys.argv[1] not in ('restore','bundle'):raise ValueError('Expected restore or bundle.')
    (restore if sys.argv[1]=='restore' else bundle)(root,cfg)


if __name__=='__main__':main()
