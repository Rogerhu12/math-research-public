"""R862: receive all original bytes, recovering only an overwritten administrative bootstrap receipt."""
import argparse
import hashlib
import json
import os
from pathlib import Path,PurePosixPath
import shutil
import stat
import zipfile
from completed_artifact_prefetch_20261128 import REPO,receive,require,space
from r754_ranged_zip import RangedArchive


def digest(b):
    return hashlib.sha256(b).hexdigest()


def safe(member):
    name=member.filename;p=PurePosixPath(name)
    require(not p.is_absolute() and '..' not in p.parts and '\\' not in name and
            p.as_posix()==name.rstrip('/') and not member.flag_bits&1 and
            stat.S_IFMT(member.external_attr>>16) in (0,stat.S_IFREG,stat.S_IFDIR),
            'invalid compact archive member')
    return name


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--request',type=Path,required=True)
    arg=parser.parse_args();req=json.loads(arg.request.read_bytes());scope=req['scope']
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower(),
            'naturally completed compact receipt is used on the public runner')
    root=Path('completed-r860-natural-input');tmp=root.with_name(root.name+'.receiving')
    require(not root.exists() and not tmp.exists(),'ambiguous compact destination')
    tmp.mkdir();zip_path=tmp/'compact.zip'
    transfer=receive(scope['completed_compact_artifact'],zip_path)
    native=tmp/'input';native.mkdir()
    with zipfile.ZipFile(zip_path) as z:
        rows={safe(v):v for v in z.infolist()}
        require(len(rows)==len(z.infolist()),'duplicate compact archive names')
        tag='complete-r860-natural-provider.json'
        hits=[k for k in rows if k==tag or k.endswith('/'+tag)]
        require(len(hits)==1,'missing completed natural provider')
        member=hits[0];prefix=member[:-len(tag)]
        raw=z.read(member);pin=scope['completed_r860_provider']
        require(len(raw)==pin['bytes'] and digest(raw)==pin['sha256'],'completed natural provider differs')
        report=json.loads(raw)
        require(report['source']==scope['original_r860_artifact'] and report['new_scientific_units']==0 and report['prior_log_reads']==0 and report['paid_total']==3904 and
                report['accepted_per_space']==[6,7,1] and report['material_selected'] is None and report['previous_33']['events']=={'start':34,'saved':33,'failed':1},'unexpected transport ancestry')
        path='selected-original-units.json';data=z.read(prefix+path);p=report[path]
        require(len(data)==p['bytes'] and digest(data)==p['sha256'],'different selected-unit listing')
        names={k:{j:v[j] for j in ('bytes','sha256')} for k,v in json.loads(data).items()}
        index='all-original-member-inventory.json';iv=z.read(prefix+index);ip=report[index]
        require(len(iv)==ip['bytes'] and digest(iv)==ip['sha256'],'different complete original 3904 inventory')
        native_prefix=report['native_root']
        for original,entry in json.loads(iv).items():
            if original.startswith(native_prefix) and not entry.get('directory'):
                rel=original[len(native_prefix):]
                if not rel.startswith('units/'):names[rel]=entry
        names.update({'cost.jsonl':report['native_cost'],'final.json':report['native_final'],
                      'continuation.json':report['continuation'],'input-identity.json':report['identity'],
                      tag:pin,path:p,index:ip})
        space(native,sum(v['bytes'] for v in names.values()))
        repairs=[]
        for name,p in names.items():
            dest=(native/name).resolve()
            require(native.resolve() in dest.parents and prefix+name in rows and rows[prefix+name].file_size==p['bytes'],
                    'incomplete compact native member')
            dest.parent.mkdir(parents=True,exist_ok=True)
            h=hashlib.sha256();n=0
            with z.open(prefix+name) as f,dest.open('xb') as out:
                for block in iter(lambda:f.read(2**20),b''):
                    h.update(block);n+=len(block);out.write(block)
            if not (n==p['bytes'] and h.hexdigest()==p['sha256']) and name=='upload-bootstrap.json':
                # The metadata job's cp used the original receipt's basename.
                # Retain that actual newer receipt and recover the immutable
                # original from the already SHA-bound original scientific ZIP.
                bad=dest.read_bytes()
                preserved=native/'successor-administrative'/'r860-metadata-job-upload-bootstrap.json'
                preserved.parent.mkdir(parents=True,exist_ok=True)
                require(not preserved.exists(),'duplicate metadata administrative receipt')
                preserved.write_bytes(bad)
                ancestor=RangedArchive(scope['original_r860_artifact'],authenticated=True)
                original_name=report['native_root']+name
                with zipfile.ZipFile(ancestor) as original_zip:
                    infos=[x for x in original_zip.infolist() if x.filename==original_name]
                    require(len(infos)==1 and infos[0].file_size==p['bytes'],
                            'original administrative member missing or ambiguous')
                    restored=original_zip.read(original_name)
                require(len(restored)==p['bytes'] and digest(restored)==p['sha256'],
                        'actual original administrative receipt did not match its original inventory')
                dest.write_bytes(restored)
                repairs.append(dict(member=name,overwritten_metadata_receipt=dict(bytes=len(bad),sha256=digest(bad)),
                    restored_original=dict(bytes=len(restored),sha256=digest(restored)),
                    source=scope['original_r860_artifact'],original_member=original_name,
                    range_requests=ancestor.ranges,range_bytes=ancestor.bytes_received,strong_etag=ancestor.etag,
                    complete_original_zip_rehashed=False,original_member_sha256_verified=True,
                    scientific_evaluations=0,old_log_requests=0))
                n=len(restored);h=hashlib.sha256(restored)
            require(n==p['bytes'] and h.hexdigest()==p['sha256'],
                    'different original bytes in compact member: '+name)
        (native/'successor-administrative').mkdir(exist_ok=True)
        (native/'successor-administrative'/'original-receipt-repair.json').write_text(json.dumps(repairs,sort_keys=True)+'\n')
        print('R862_ORIGINAL_RECEIPT_REPAIR',json.dumps(repairs,sort_keys=True),flush=True)
    (native/'successor-administrative-transport.json').write_text(json.dumps(transfer,sort_keys=True)+'\n')
    native.rename(root);zip_path.unlink();tmp.rmdir()
    print('R862_COMPLETED_R860_COMPACT',len(names),scope['completed_compact_artifact']['artifact_sha256'],flush=True)
if __name__=='__main__':main()
