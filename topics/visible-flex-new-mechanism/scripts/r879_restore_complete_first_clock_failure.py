"""Receive all bytes of R879's first allocation and restore the two physical ancestors."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
import time
from zipfile import ZipFile
from completed_artifact_prefetch_20261128 import REPO, receive, require
from r861_r864_complete_native_geometry_checkpoint import paths, plain, sha, write
from r861_r864_restore_all_geometry_native_and_fees import restore


def file_sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'Public completed-original receipt only')
    sys.set_int_max_str_digits(1000000)
    cli=argparse.ArgumentParser();cli.add_argument('--provider',type=Path,required=True)
    spec=json.loads(cli.parse_args().provider.read_bytes())
    old=Path(spec['original_request']);oldreq=json.loads(old.read_bytes())
    require(old.stat().st_size==spec['source_request_bytes'] and file_sha(old)==spec['source_request_sha256'] and
            len(oldreq['source_sha256'])==99,'different original scientific request')
    p=Path(spec['original_ancestor_provider'])
    require(file_sha(p)==oldreq['source_sha256'][str(p)],'different original ancestor selector')
    parents=json.loads(p.read_bytes());started=time.monotonic()
    out=Path('r879-paid-state');hist=out/'previous-natural'/str(spec['source']['run_id'])
    hist.mkdir(parents=True,exist_ok=False)
    native=hist/'all-original-members';native.mkdir()
    source=hist/'complete-original.zip'
    transport=receive(spec['source'],source)
    with ZipFile(source) as z:
        rows=paths(z);allhashes={}
        for member in z.infolist():
            dst=native/member.filename
            if member.is_dir():dst.mkdir(parents=True,exist_ok=True);continue
            dst.parent.mkdir(parents=True,exist_ok=True)
            h=hashlib.sha256();size=0
            with z.open(member) as inp,dst.open('xb') as outp:
                for chunk in iter(lambda:inp.read(2**20),b''):
                    outp.write(chunk);h.update(chunk);size+=len(chunk)
            require(size==member.file_size,'different original member size')
            allhashes[member.filename]=dict(bytes=size,sha256=h.hexdigest())
    roots=[path.parent for path in native.rglob('checkpoint.json') if
           (path.parent/'partial-readout.json').is_file() and (path.parent/'verified-python-source-bindings.json').is_file()]
    require(len(roots)==1,'ambiguous actual R879 paid state root')
    base=roots[0]
    literal=spec['scientific_terminal_without_lf'].encode()
    require(len(literal)==502 and sha(literal)==spec['scientific_terminal_without_lf_sha256'],'wrong original final literal')
    printed=json.loads(literal);final=json.loads((base/'final.json').read_bytes())
    cp=json.loads((base/'checkpoint.json').read_bytes())
    ident=json.loads((base/'input-identity.json').read_bytes())
    require(sha(plain(ident).encode())==printed['identity']==final['identity']==cp['identity'] and
            cp==final['current'] and final['domain_or_operator_error']==printed['error'] and
            final['old_complete_counts']==printed['parents']==[52170,129203] and
            final['new_scientific_units']==printed['new_units']==0 and
            final['new_scientific_seconds']==printed['new_exclusive_seconds']==0 and
            cp['q'] is None and cp['q_identity'] is None and cp['level']==0 and not cp['seeds'] and
            not cp['accepted'] and cp['next']==printed['next'] and
            final['next_unstarted_unit']==printed['first_unstarted'] is None,
            'different actually caught material failure or first warm state')
    ledger=base/'cost.jsonl'
    require((not ledger.exists() or not ledger.read_bytes()) and
            not list((base/'units').glob('*')),'unexpected first-allocation scientific data')
    account=base/'completed-parent-account'
    raw877=account/'R877'
    disk877=json.loads((raw877/'complete-transfer.json').read_bytes())
    require(disk877==final['complete_R877'] and disk877['source']==parents['R877'] and
            file_sha(raw877/'original.zip')==parents['R877']['artifact_sha256'] and
            disk877['all_saved']==1826,'different complete R877 original and existing material data')
    # The previous allocation already extracted all R877 material primitives.  Keep
    # their exact bytes and both transport receipts, without repeating the quadrature.
    shutil.copytree(raw877,Path('r879-completed-r877'),copy_function=os.link)
    newaccount=out/'completed-parent-account';newaccount.mkdir(exist_ok=False)
    shutil.copytree(account,newaccount,dirs_exist_ok=True,copy_function=os.link)
    for case in ('861','864'):
        data=account/('R'+case)
        recipient=Path('r879-completed-r'+case)
        restore(case,parents['R'+case],recipient,None)
        histories=list((recipient/'previous-natural').iterdir())
        require(len(histories)==1,'ambiguous restored geometry ancestor')
        for name in ('original-provider.json','all-original-file-hashes.json','cost.jsonl','checkpoint.json'):
            require(file_sha(histories[0]/name)==file_sha(data/name),'changed original geometry document '+case+'/'+name)
    (hist/'printed-terminal-original-without-lf.json').write_bytes(literal)
    write(hist/'all-archived-members.json',rows);write(hist/'all-original-member-sha256.json',allhashes)
    write(hist/'continuation-and-receipt.json',dict(source=spec['source'],transport=transport,
         original_99_bindings=len(oldreq['source_sha256']),old_scientific_identity=cp['identity'],original_q=cp['q'],
         old_first_warm_state=cp['next'],original_first_error=printed['error'],retained_first_science_units=0,
         archived_files=len(allhashes),paid_parent_counts=printed['parents'],new_science=0,
         old_logs_read=0,administrative_seconds=time.monotonic()-started))


if __name__=='__main__':main()
