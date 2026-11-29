"""Restore the complete R856 shell-pair checkpoint and audit its next native cost entry."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from completed_artifact_prefetch_20261128 import REPO, receive, require, space
from r856_complete_natural_230_native_state import (
    DOCS, IDENTITY, OLD_COST, OLD_RUN, REQUEST, RUN, SOURCE, directory,
    npz_semantic, pin, plain, sha, write)


METADATA = dict(run_id=46269427417, job_id=141366757667,
    head_sha='0fb724a4071f7ece9885bdef1284d54e7d23d0f7',
    naturally_completed_at='2026-11-29T13:50:04Z', expected_conclusion='success',
    artifact_id=15312993949, artifact_bytes=742196156,
    artifact_sha256='a1be0d37e715df791951fff578e6a9a3b68ec601d4ceeebaf3f5198a5cf3d134')
SUMMARY = dict(bytes=2124, sha256='844b52eb4b77612973b611b7a2132c6bc1b8c388d477b36fc752a70da283abf4')
ANCESTOR_DIRS = dict(meridian='r827-original-r791', cartesian='r827-original-r796',
                     angular='r827-original-r805', speed='r829-original-r827',
                     axial='r850-original-paid-axial')
PREVIOUS = Path('previous-natural') / RUN
PROVIDER = 'complete-natural-230-provider.json'
BUNDLE = 'complete-original-230.zip'
HEADER = 'r856_every_ordered_normal_ball_pair_at_its_real_material_points'
QID = dict(dtype='<f8', shape=[3852], sha256='5dcdd96a7249446bbe3c90aa4cad8bb5dfd9e49d7827ae16d65e3c44ca5a1fb4')
FRONTIER = dict(run=RUN, kind=HEADER, key=[1.0,5,1,QID,1,317184,317440])


def copy_member(archive, name, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    digest=hashlib.sha256()
    with archive.open(name) as src, path.open('xb') as dest:
        for chunk in iter(lambda: src.read(1<<20), b''):
            digest.update(chunk)
            dest.write(chunk)
    return dict(bytes=path.stat().st_size,sha256=digest.hexdigest())


def metadata_archive(work, original, request_raw, summary_raw):
    receipt=receive(METADATA, work/'metadata.zip')
    output=work/'verified-metadata'
    output.mkdir()
    with ZipFile(work/'metadata.zip') as z:
        names=[r['name'] for r in directory(z) if not r['name'].endswith('/')]
        root,=[n[:-len(PROVIDER)] for n in names if Path(n).name==PROVIDER]
        inventory={}
        for n in names:
            path=original if n==root+BUNDLE else output/n
            inventory[n]=copy_member(z,n,path)
    provider_root=output/root
    p=json.loads((provider_root/PROVIDER).read_bytes())
    summary=json.loads(summary_raw)
    require(pin(summary_raw)==SUMMARY and summary['source']==SOURCE and
            summary['provider']==inventory[root+PROVIDER] and
            inventory[root+BUNDLE]==dict(bytes=SOURCE['artifact_bytes'],sha256=SOURCE['artifact_sha256']),
            'Different official metadata, provider or original scientific ZIP.')
    require(pin(request_raw)==REQUEST and (provider_root/'original-actual230-request.json').read_bytes()==request_raw
            and p['original_request']==REQUEST and p['original_source_binding_count']==230
            and p['source']==SOURCE and p['input_identity']==IDENTITY
            and p['native_documents']==summary['native_documents']
            and p['original_file_count']==summary['original_file_count']==1478
            and p['native_paid_objects']==summary['native_paid_objects']==1431
            and summary['old_saved']==5 and summary['current_run_saved']==1426
            and plain(p['exact_next_unpaid_operation'])==plain(summary['exact_next_unpaid_operation'])==plain(FRONTIER),
            'Changed metadata, source bindings, scientific counts or unpaid shell pair.')
    for filename, key in [('complete-original-directory.json','directory'),
         ('complete-original-member-sha256.json','inventory'),('complete-paid-native-index.json','native_index'),
         ('all-original-fees-by-run-and-kind.json','all_fees'),
         ('all-unclosed-starts-and-failed-units.json','unfinished_fee_records')]:
        require(p[key]==inventory[root+filename], 'Different metadata member '+filename)
        if key in summary:
            require(p[key]==summary[key], 'Different original summary for '+key)
    write(output/'current-metadata-transport.json',receipt)
    write(output/'all-metadata-member-pins.json',inventory)
    (output/'original-provider-summary.json').write_bytes(summary_raw)
    return output,provider_root,p


def restore(a):
    request_raw=a.original_request.read_bytes()
    summary_raw=a.summary.read_bytes()
    anc=a.new_ancestor_administration
    out=a.state
    require(not out.exists() and anc.is_dir() and not (anc/'paid').exists()
            and not (anc/'cost.jsonl').exists(), 'Ambiguous input or destination.')
    out.parent.mkdir(exist_ok=True,parents=True)
    with TemporaryDirectory(dir=out.parent,prefix='r856-original230-') as d:
        work=Path(d);archive=work/BUNDLE
        output,admin,p=metadata_archive(work,archive,request_raw,summary_raw)
        original=json.loads((admin/'complete-original-member-sha256.json').read_bytes())
        paid=json.loads((admin/'complete-paid-native-index.json').read_bytes())
        base=p['original_prefix']
        stage=work/'restored';stage.mkdir()
        space(stage,p['all_original_uncompressed_bytes'])
        with ZipFile(archive) as z:
            rows=directory(z)
            require(rows==json.loads((admin/'complete-original-directory.json').read_bytes())
                    and len(rows)==p['original_archive_members'], 'Different original ZIP directory.')
            seen=set()
            for m in z.infolist():
                n=m.filename
                require(n.startswith(base),'Unexpected source outside the original scientific root.')
                if m.is_dir():continue
                rel=n[len(base):]
                path=stage/rel
                observed=copy_member(z,n,path)
                require(dict(observed,crc32=m.CRC)==original[n], 'Changed original member '+rel)
                seen.add(n)
                if rel.startswith('paid/'):
                    row=paid[rel]
                    identity=[IDENTITY,row['kind'],row['key']]
                    require(plain(npz_semantic(path.read_bytes()))==plain(identity) and
                            all(row[k]==v for k,v in original[n].items()) and
                            rel=='paid/'+row['kind']+'-'+sha(plain(identity).encode())+'.npz',
                            'Different restored native operand or metadata '+rel)
            require(seen==set(original) and {n[len(base):] for n in seen if n.startswith(base+'paid/')}==set(paid),
                    'Incomplete checkpoint inventory.')
        term,st,inp,parents=[json.loads((stage/n).read_bytes()) for n in
              ('terminal.json','continuation.json','input-identity.json','original-parent-costs-and-independent-frontiers.json')]
        require(sha(plain(inp).encode())==term['input_identity']==st['identity']==IDENTITY and
                term['accepted']==st['accepted']==0 and term['phase_index']==st['index']==0 and
                term['reason']=='exact_next_unpaid_at_clock' and term['error'] is None and
                plain(term['next'])==plain(FRONTIER) and p['current']==term['current'] and
                p['saved_control_current']==st['current'] and p['records']==st['records']==term['records']
                and p['retained']==st['retained']==term['retained'] and
                p['original_parent_costs_and_independent_frontiers']==term['parents']==parents,
                'Different source, parent, saved decision state or original memory frontier.')
        for n in DOCS:
            raw=(stage/n).read_bytes()
            require(raw==(admin/'native'/n).read_bytes() and pin(raw)==
                    {k:p['native_documents'][n][k] for k in ('bytes','sha256')},'Different native document '+n)
        expected={name:sha((Path(path)/'completed-provider-receipt.json').read_bytes()) for name,path in ANCESTOR_DIRS.items()}
        require(expected==inp['settings']['receipts'], 'Different original five physical ancestor receipts.')
        oldcost=(stage/'previous-natural'/OLD_RUN/'cost.jsonl').read_bytes()
        cost=(stage/'cost.jsonl').read_bytes()
        require(pin(oldcost)==OLD_COST and cost.startswith(oldcost) and
                len(cost.splitlines())==p['total_cost_rows'],'Lost a prior fee or the original five-object failure.')
        def present(lo):
            key=FRONTIER['key'][:-2]+[lo,lo+256]
            name='paid/'+HEADER+'-'+sha(plain([IDENTITY,HEADER,key]).encode())+'.npz'
            return name in paid
        require(all(present(lo) for lo in range(0,317184,256)) and not present(317184),
                'Different completed ordered-pair prefix or requested operation already paid.')
        hist=stage/PREVIOUS
        hist.mkdir(parents=True,exist_ok=False)
        for n in DOCS:
            shutil.copyfile(stage/n,hist/n)
        shutil.move(str(output),str(hist/'complete-metadata'))
        shutil.move(str(anc),str(hist/'new-ancestor-administration'))
        write(hist/'original-saved-unit-names.json',sorted(paid))
        write(hist/'restore-receipt.json',dict(original=SOURCE,metadata=METADATA,identity=IDENTITY,
              restored_native_units=len(paid),old_paid_units=5,current_run_saved=1426,
              checked_complete_shell_prefix_pairs=317184//256,first_unpaid=FRONTIER,
              separately_retained_currents=p['memory_vs_saved_frontier_relations'],
              native_cost=pin(cost),physical_ancestor_receipts=expected,old_log_reads=0,new_scientific_units=0))
        stage.rename(out)
    print('R856_ORIGINAL_1431_RESTORED',plain(dict(identity=IDENTITY,next=FRONTIER,restored=1431)),flush=True)


def audit(a):
    hist=a.state/PREVIOUS
    require(hist.is_dir(),'No verified R856 source to audit.')
    raw=(a.state/'cost.jsonl').read_bytes()
    prefix=(hist/'cost.jsonl').read_bytes()
    require(raw.startswith(prefix),'An old scientific debit changed.')
    current=os.environ['GITHUB_RUN_ID']+'-'+os.environ['GITHUB_RUN_ATTEMPT']
    first=None
    for line in raw[len(prefix):].splitlines():
        row=json.loads(line)
        require(row['run']==current,'Different new cost namespace.')
        if first is None and row['event']=='start':first=row
    if first is not None:
        require(plain([first['kind'],first['key']])==plain([FRONTIER['kind'],FRONTIER['key']]),
                'New science did not start at the saved unpaid pair.')
    write(hist/'actual-first-new-operation.json',dict(expected=FRONTIER,first_new_start=first,
          original_cost=pin(prefix),new_cost_lines=len(raw[len(prefix):].splitlines()),
          old_scientific_evaluations=0))


if __name__=='__main__':
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'Use the full hosted checkpoint under its original native source identity.')
    p=argparse.ArgumentParser();p.add_argument('action',choices=('restore','audit'))
    p.add_argument('--state',type=Path,required=True)
    p.add_argument('--original-request',type=Path);p.add_argument('--summary',type=Path)
    p.add_argument('--new-ancestor-administration',type=Path);args=p.parse_args()
    if args.action=='restore':
        require(all((args.original_request,args.summary,args.new_ancestor_administration)),'Missing restore inputs.')
        restore(args)
    else:audit(args)
