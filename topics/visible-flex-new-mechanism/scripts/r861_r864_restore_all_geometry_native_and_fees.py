"""Restore the complete classified R861/R864 geometry bytes and retain immutable earlier ledgers."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory
import time
from zipfile import ZipFile

from completed_artifact_prefetch_20261128 import REPO, receive, require, space
from r861_r864_complete_native_geometry_checkpoint import CASES, HEAD, ROOTS, TOP, paths, pin, plain, sha, write


def copy_checked(src, dest, expected):
    dest.parent.mkdir(parents=True, exist_ok=True)
    h = hashlib.sha256()
    size = 0
    with src, dest.open('xb') as out:
        for block in iter(lambda: src.read(1 << 20), b''):
            out.write(block)
            h.update(block)
            size += len(block)
    require(dict(bytes=size, sha256=h.hexdigest()) == expected, 'Changed original member ' + dest.name)


def verify_source(case, spec, saved):
    run, job, when, artifact, count, digest, request, req_sha, bindings, units, accepted, identity, qsha, length, literal_sha = CASES[case]
    original = dict(run_id=run, job_id=job, head_sha=HEAD, naturally_completed_at=when, expected_conclusion='success',
                    artifact_id=artifact, artifact_bytes=count, artifact_sha256=digest)
    raw = (Path(TOP)/request).read_bytes()
    require(sha(raw)==req_sha and len(json.loads(raw)['source_sha256'])==bindings and
            saved['source']==spec['original_source']==original and saved['literal_request']==pin(raw) and
            saved['identity']==identity and saved['current']==dict(dtype='<f8',shape=[346],sha256=qsha) and
            saved['native_units']==units and saved['accepted']==accepted and saved['completed']==(case=='864') and
            saved['printed_terminal']==dict(bytes=length,sha256=literal_sha) and saved['whole_geometry_pass'] is False,
            'Different original request or natural endpoint.')
    require((saved['unstarted'] is not None)==(case=='861') and (saved['next'] is not None)==(case=='861'),
            'Unexpected original scientific frontier.')


def restore(case, spec, dest, new_admin):
    started = time.monotonic()
    require(not dest.exists(), 'Restore destination is occupied.')
    tmp = dest.with_name(dest.name+'.receiving')
    require(not tmp.exists(), 'Previous incomplete restore requires inspection.')
    tmp.mkdir(parents=True)
    with TemporaryDirectory(prefix='original-geometry-capsule-',dir=os.environ.get('RUNNER_TEMP')) as scratch:
        work = Path(scratch)
        space(work,spec['capsule']['artifact_bytes']+spec['original_source']['artifact_bytes'])
        transport = receive(spec['capsule'],work/'capsule.zip')
        with ZipFile(work/'capsule.zip') as cap:
            members = paths(cap)
            names = {v['name'] for v in members}
            providers = [v for v in names if Path(v).name=='original-provider.json']
            require(len(providers)==1,'Expected one original full receipt.')
            pname = providers[0]
            prefix = pname[:-len('original-provider.json')]
            raw = cap.read(pname)
            require(pin(raw)==spec['provider_member'],'Different metadata capsule receipt.')
            rec = json.loads(raw)
            verify_source(case,spec,rec)
            history = tmp/'previous-natural'/str(CASES[case][0])
            history.mkdir(parents=True)
            (history/'original-provider.json').write_bytes(raw)
            inventory_name = 'all-original-file-hashes.json'
            for name,key in ((inventory_name,'inventory'),('all-original-member-index.json','index'),
                             ('complete-original-fee-groups.json','fee_groups')):
                copy_checked(cap.open(prefix+name),history/name,rec[key])
            hashes = json.loads((history/inventory_name).read_bytes())
            rows = json.loads((history/'all-original-member-index.json').read_bytes())
            require(len(rows)==rec['members'] and len(hashes)==rec['files'],'Incomplete original inventories.')
            for name in ROOTS:
                copy_checked(cap.open(prefix+'native/'+name),history/name,rec['original_roots'][name])
            text = 'complete-printed-terminal-without-lf.json'
            copy_checked(cap.open(prefix+'native/'+text),history/text,rec['printed_terminal'])
            src = rec['source']
            copy_checked(cap.open(prefix+'original.zip'),work/'original.zip',
                         dict(bytes=src['artifact_bytes'],sha256=src['artifact_sha256']))
        (work/'capsule.zip').unlink()
        space(tmp,rec['expanded_bytes'])
        with ZipFile(work/'original.zip') as arc:
            require(paths(arc)==rows,'Different original ZIP central directory.')
            base = rec['native_root']
            for member in sorted(arc.infolist(),key=lambda v:v.header_offset):
                if member.is_dir():
                    continue
                name=member.filename
                target = tmp/name[len(base):] if name.startswith(base) else history/'outside-native-root'/name
                copy_checked(arc.open(member),target,hashes[name])
        require(sum(1 for p in (tmp/'units').iterdir() if p.is_file())==rec['native_units'],
                'Incomplete full scientific NPZ collection.')
        if new_admin is not None:
            admin = history/'this-attempt-administration'
            require(new_admin.is_dir() and not admin.exists(),'Missing current administrative receipts.')
            shutil.copytree(new_admin,admin)
        write(history/'restore-receipt.json',dict(case=case,whole_capsule_transport=transport,
              whole_original_zip=rec['source'],all_units=rec['native_units'],events=rec['events'],
              source_seconds=rec['source_seconds'],original_current=rec['current'],original_next=rec['next'],
              original_unstarted=rec['unstarted'],original_fee_groups=rec['fee_groups'],
              original_log_requests=0,scientific_evaluations=0,administrative_seconds=time.monotonic()-started))
        tmp.rename(dest)


def reconcile(case, dest):
    run = CASES[case][0]
    history = dest/'previous-natural'/str(run)
    rec = json.loads((history/'original-provider.json').read_bytes())
    journal = dest/'cost.jsonl'
    first = None
    events = Counter()
    groups = defaultdict(lambda:defaultdict(lambda:dict(rows=0,exclusive_seconds=0.,bytes=0)))
    with (history/'cost.jsonl').open('rb') as old,journal.open('rb') as active:
        for block in iter(lambda:old.read(1<<20),b''):
            require(active.read(len(block))==block,'Prior ledger is not a literal prefix.')
        for line in active:
            row = json.loads(line);ev=row['event'];events[ev]+=1
            g=groups[row['run']][row['kind']+'/'+ev]
            g['rows']+=1;g['bytes']+=row.get('bytes',0);g['exclusive_seconds']+=row.get('seconds',0.)
            if first is None and ev=='start':
                first=[row['kind'],row['key']]
    cp=json.loads((dest/'checkpoint.json').read_bytes())
    require(cp['identity']==rec['identity'],'Changed scientific input.')
    out=dict(old_events=rec['events'],old_exclusive_seconds=rec['source_seconds'],old_wall=rec['source_wall'],
             new_events=dict(events),new_groups=groups,first_new_start=first,
             expected_first=rec['unstarted'],first_matches_expected=first==rec['unstarted'],
             current=cp['q_identity'],accepted=len(cp['accepted']),original_fee_groups=rec['fee_groups'])
    write(history/'following-native-account.json',out)
    if first is not None:
        require(first==rec['unstarted'],'First new scientific transaction differs from the retained exact frontier.')


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'Public Actions administrative transfer only.')
    sys.set_int_max_str_digits(1000000)
    p=argparse.ArgumentParser()
    p.add_argument('--case',required=True,choices=CASES);p.add_argument('--destination',type=Path,required=True)
    p.add_argument('--provider',type=Path);p.add_argument('--new-administration',type=Path)
    p.add_argument('--reconcile',action='store_true');a=p.parse_args()
    if a.reconcile:reconcile(a.case,a.destination)
    else:
        require(a.provider is not None,'A pinned completed provider is required.')
        restore(a.case,json.loads(a.provider.read_bytes()),a.destination,a.new_administration)


if __name__=='__main__':main()
