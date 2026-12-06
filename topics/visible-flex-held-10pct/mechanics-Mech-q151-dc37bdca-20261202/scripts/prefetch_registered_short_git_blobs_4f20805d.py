"""Optionally prefetch exact registered short Git blobs; original restoration still verifies every body."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import time

BATCH = 128
MAX_OBJECTS = 8192
BUDGET_SECONDS = 60.
PROBE_SOURCE = dict(run=47595795869, job=145912396759,
    source_commit='21ad5683033cfd43cb4c96b04638e0ec59269276',
    result_sha256='eab4f71abb9554d841a1e3e7878fea4bf73858c5ffecb545aee9321beb3dd4ca')


def _command(root, args, payload=None, timeout=20.):
    start = time.monotonic()
    try:
        result = subprocess.run(['git',*args],cwd=root,input=payload,
            stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=max(.1,timeout))
        raw, error = result.stdout, result.stderr
        code = result.returncode
        timed_out = False
    except subprocess.TimeoutExpired as exc:
        raw, error = exc.stdout or b'', exc.stderr or b''
        code, timed_out = None, True
    return raw, dict(returncode=code,timed_out=timed_out,seconds=time.monotonic()-start,
                     stderr_bytes=len(error),stderr_sha256=hashlib.sha256(error).hexdigest())


def _present(root, objects, timeout=20.):
    identifiers = list(objects)
    if not identifiers:
        return set(),dict(returncode=0,seconds=0.)
    query = ('\n'.join(identifiers)+'\n').encode('ascii')
    raw, status = _command(root,['--no-lazy-fetch','cat-file',
        '--batch-check=%(objectname) %(objecttype) %(objectsize)'],query,timeout)
    if status['returncode'] != 0:
        return None,status
    lines = raw.decode('ascii').splitlines()
    if len(lines) != len(identifiers):
        raise ValueError('Different exact-blob probe count')
    found = set()
    for oid,line in zip(identifiers,lines,strict=True):
        if line == oid+' missing':
            continue
        if line != oid+' blob '+str(objects[oid][0]):
            raise ValueError('Different registered blob type or size')
        found.add(oid)
    return found,status


SUMMARY_FILENAME = 'registered_blob_prefetch_summary.json'


def transport_summary(record, original):
    if (record.get('schema') != 'q151-optional-exact-registered-blob-prefetch-v1'
            or record.get('all_original_receipt_checks_completed') is not True
            or record.get('changes_original_verification') is not False
            or record.get('changes_worktree') is not False
            or record.get('original_fallback_retained') is not True
            or record.get('numerical_recomputations') != 0):
        return None
    keys = ('status', 'seconds', 'registered_bodies', 'eligible_entries', 'eligible_distinct_blobs',
            'initially_present_blobs', 'initially_missing_blobs', 'newly_available_blobs',
            'selected_blobs', 'selected_bytes', 'selected_registration_sha256',
            'immutable_donors_needed', 'immutable_donors_fetched', 'all_original_receipt_checks_completed')
    result = {key: record[key] for key in keys if key in record}
    result.update(schema='q151-sealed-blob-transport-summary-v1', original_member='registered_blob_prefetch.json',
                  original_bytes=len(original), original_sha256=hashlib.sha256(original).hexdigest(),
                  batch_count=len(record.get('batches', [])))
    return result


def save(record):
    # The existing workflow includes small q151-output JSON in its signed artifact.
    # Failure to save optional transport timing cannot change the original restoration.
    try:
        temp = os.environ.get('RUNNER_TEMP')
        if not temp:
            return
        folder = Path(temp)/'q151-output'
        folder.mkdir(parents=True,exist_ok=True)
        path = folder/'registered_blob_prefetch.json'
        pending = path.with_suffix('.tmp')
        original = (json.dumps(record,sort_keys=True,indent=2,allow_nan=False)+'\n').encode('utf8')
        pending.write_bytes(original)
        os.replace(pending,path)
        summary = transport_summary(record, original)
        if summary is not None:
            summary_path = folder / SUMMARY_FILENAME
            summary_tmp = summary_path.with_suffix('.tmp')
            summary_tmp.write_text(json.dumps(summary, sort_keys=True, indent=2, allow_nan=False)+'\n', encoding='utf8')
            os.replace(summary_tmp, summary_path)
    except (OSError,ValueError,TypeError):
        return


def prefetch(root, pending):
    started = time.monotonic()
    record = dict(schema='q151-optional-exact-registered-blob-prefetch-v1',original_probe=PROBE_SOURCE,
                  batch_limit=BATCH,object_limit=MAX_OBJECTS,budget_seconds=BUDGET_SECONDS,
                  changes_worktree=False,changes_original_verification=False,
                  original_fallback_retained=True,all_original_receipt_checks_completed=False,
                  batches=[],status='original_donor_path_retained')
    try:
        objects = {}
        candidates = 0
        for items in pending.values():
            for item,_ in items:
                if (item.get('git_mode') == '120000' or Path(item['path']).suffix not in ('.json','.csv','.md','.txt')
                        or type(item['bytes']) is not int or not 0 <= item['bytes'] < 100000):
                    continue
                oid, digest = item['git_blob'],item['sha256']
                if re.fullmatch('[0-9a-f]{40}',oid) is None or re.fullmatch('[0-9a-f]{64}',digest) is None:
                    raise ValueError('Different original blob identity')
                value = (item['bytes'],digest)
                if oid in objects and objects[oid] != value:
                    raise ValueError('Inconsistent original blob registrations')
                objects[oid] = value
                candidates += 1
        complete = sorted(objects)
        objects = {oid:objects[oid] for oid in complete[:MAX_OBJECTS]}
        record.update(eligible_entries=candidates,eligible_distinct_blobs=len(complete),
            selected_blobs=len(objects),selected_bytes=sum(v[0] for v in objects.values()),
            selected_registration_sha256=hashlib.sha256(json.dumps(objects,sort_keys=True,separators=(',',':')).encode()).hexdigest())
        if not objects:
            record['status']='no_eligible_missing_worktree_entries'
            return record
        found,probe = _present(root,objects)
        record['initial_object_probe']=probe
        if found is None:
            record['status']='no_lazy_probe_unavailable_original_fallback'
            return record
        missing = [oid for oid in objects if oid not in found]
        record['initially_present_blobs']=len(found)
        record['initially_missing_blobs']=len(missing)
        retrieved = 0
        for start in range(0,len(missing),BATCH):
            left = BUDGET_SECONDS-(time.monotonic()-started)
            if left <= .1:
                record['status']='prefetch_budget_reached_original_fallback'
                break
            batch = missing[start:start+BATCH]
            _,transfer = _command(root,['fetch','--quiet','--no-tags','--no-write-fetch-head',
                '--filter=blob:none','--depth=1','origin',*batch],timeout=min(20.,left))
            measured = dict(objects=len(batch),transfer=transfer)
            record['batches'].append(measured)
            if transfer['returncode'] != 0:
                record['status']='prefetch_transfer_failed_original_fallback'
                break
            left = BUDGET_SECONDS-(time.monotonic()-started)
            if left <= .1:
                record['status']='prefetch_budget_reached_original_fallback'
                break
            observed,after = _present(root,{oid:objects[oid] for oid in batch},timeout=min(20.,left))
            measured['post_transfer_probe']=after
            if observed is None:
                record['status']='post_transport_probe_unavailable_original_fallback'
                break
            measured['present_blobs']=len(observed)
            retrieved += len(observed)
            if len(observed) != len(batch):
                record['status']='some_original_blobs_unavailable_original_fallback'
                break
        else:
            record['status']='selected_original_objects_available'
        record['newly_available_blobs']=retrieved
        record['original_body_verification']='The unchanged original restore/verify loop runs after this optional transport.'
    except Exception as exc:
        record['status']='optional_prefetch_unavailable_original_fallback'
        record['exception']=type(exc).__name__
        if isinstance(exc,OSError):
            record['errno']=exc.errno
    finally:
        record['seconds']=time.monotonic()-started
        save(record)
    return record


def complete(record, registered_bodies, donors, donors_fetched):
    record.update(all_original_receipt_checks_completed=True,registered_bodies=registered_bodies,
                  immutable_donors_needed=donors,immutable_donors_fetched=donors_fetched,
                  numerical_recomputations=0)
    save(record)
