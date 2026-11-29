"""Stage read-only ancestor files at their original names and run the unmodified science driver.

The live checkpoint always remains a regular writable directory on the chosen
workspace volume. Immutable donor files are opened through the original ZIPs.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time
from zipfile import ZipFile

import completed_artifact_prefetch_20261128 as transport
from r760_completed_paid23_prefetch import checked_member
from r796_fast_verified_reusable_cartesian_archive import OrderedOriginal
from r827_prepare_immutable_cartesian_and_angular_donors import cartesian, angular, write, target_dirs

GIB=2**30
SCRIPTS=Path(__file__).resolve().parent
TOPIC=SCRIPTS.parent
CURRENT={'r811':'r811-paid-state','r850':'r850-paid-state'}
DONORS={
    'meridian':'r791-completed-meridian-provider-20261128.json',
    'cartesian':'r796-completed-Cartesian-provider-20261129.json',
    'angular':'r805-paid1-original-angular-provider-for-R811-20261129.json',
    'speed':'r827-first-original-cartesian-block-checkpoint-20261129.json'}
require=transport.require
plain=transport.plain
sha=transport.digest


def inputs(case):
    pre='r811' if case=='r811' else 'r827'
    dirs={k:Path(pre+'-original-r'+d) for k,d in
          [('meridian','791'),('cartesian','796'),('angular','805')]}
    if case=='r850':
        dirs['speed']=Path('r829-original-r827')
    return dirs


def receipt_file(case,name):
    return Path(os.environ['RUNNER_TEMP'])/('material-'+case+'-third-donor-status')/(name+'.json')


def write_receipt(file,body):
    file.parent.mkdir(parents=True,exist_ok=True)
    write(file,body)


def command(script,*args):
    return [sys.executable,str(SCRIPTS/script),*map(str,args)]


def speed(target,source,dirs,admin,bootstrap):
    import r827_restore_first_natural_cartesian_block as orig
    spec=json.loads(source.read_bytes())
    require(spec['run_id']==orig.RUN and spec['artifact_sha256']==orig.ARTIFACT
            and spec['input_identity']==orig.ID and spec['current_q']==orig.Q,
            'different speed donor')
    official=transport.verified_metadata(spec)
    tmp=target_dirs(target);files={}
    with OrderedOriginal(spec) as reader,ZipFile(reader) as z:
        entries=z.infolist();names=[e.filename for e in entries]
        require(len(names)==len(set(names))==spec['archive_members'] and
                sum(e.file_size for e in entries)==spec['uncompressed_bytes'] and
                sha(plain(names).encode())==spec['ordered_names_sha256'],'different original speed directory')
        for e in entries:checked_member(e)
        idx=[dict(name=e.filename,bytes=e.file_size,compressed=e.compress_size,CRC32=e.CRC,
                  local_header=e.header_offset,method=e.compress_type) for e in entries]
        index=plain(idx).encode()
        require({'bytes':len(index),'sha256':sha(index)}==spec['full_member_index'],'different speed inventory')
        reader.ordered()
        for e in sorted(entries,key=lambda x:x.header_offset):
            name=e.filename
            if e.is_dir():continue
            dest=None;digest=hashlib.sha256();size=0
            if not name.startswith('paid/'):
                path=tmp/name;path.parent.mkdir(parents=True,exist_ok=True);dest=path.open('xb')
            try:
                with z.open(e) as f:
                    for b in iter(lambda:f.read(2**20),b''):
                        if dest is not None:dest.write(b)
                        digest.update(b);size+=len(b)
            finally:
                if dest is not None:dest.close()
            require(e.file_size==size,'short original speed object')
            files[name]=[size,digest.hexdigest()]
        transfer=reader.verify()
    require(transfer['sha256']==orig.ARTIFACT and transfer['bytes']==spec['artifact_bytes'] and
            transfer['strong_etag']==spec['strong_etag'],'incomplete original R827 authentication')
    require(set(orig.ROOTS)<=set(spec['native_documents']) and
        all(files[n]==[d['bytes'],d['sha256']] for n,d in spec['native_documents'].items()),
        'different original speed metadata')
    account=orig.check_state(tmp,files,spec,{k:dirs[k] for k in ('meridian','cartesian','angular')})
    snap=tmp/'previous-natural'/str(orig.RUN);snap.mkdir(parents=True,exist_ok=False)
    for n in orig.ROOTS:shutil.copyfile(tmp/n,snap/n)
    ns=snap/'new-ancestor-administration';shutil.copytree(admin,ns)
    shutil.copyfile(bootstrap,ns/'new-upload-bootstrap.json')
    (snap/'full-original-member-inventory.json').write_bytes(index)
    write(snap/'all-original-member-hashes.json',files)
    write(snap/'restored-checkpoint-receipt.json',dict(source=spec,original=account,receipt=dict(
          provider=official,zip_sha256=transfer['sha256'],original_zip_bytes=transfer['bytes'],
          strong_etag=transfer['strong_etag'],restored_bytes=spec['uncompressed_bytes'],
          ordered_original_byte_transfer=transfer,paid_files_are_immutable_source_members=True),
          old_science_evaluations=0,new_science_evaluations=0,old_logs_read=0))
    tmp.rename(target)


def kernel_receipt(provider,folder):
    pin=json.loads(provider.read_bytes())['completed_kernel_read']
    tmp=folder/'hosted-kernel-read.zip'
    transport_report=transport.receive(pin['allocation'],tmp)
    with ZipFile(tmp) as z:
        names=z.namelist()
        require(len(set(names))==len(names) and z.testzip() is None,'kernel receipt archive is ambiguous')
        out={};measured={}
        for name in ('mount.json','reads.json','staged.json'):
            hits=[n for n in names if Path(n).name==name]
            require(len(hits)==1,'missing earlier kernel read witness '+name)
            data=z.read(hits[0])
            measured[name]={'bytes':len(data),'sha256':sha(data)}
            (folder/('kernel-'+name)).write_bytes(data);out[name]=json.loads(data)
    m=out['mount.json'];r=out['reads.json'];s=out['staged.json']
    require(m==pin['printed_closed_report'],'kernel mount report is not the actual completed report')
    require(m['status']=='closed' and m['errors']==0 and m['members_fetched_and_sha256_verified']>=4 and
            m['evicted_redundant_cache_entries']>=3 and m['declared_paid_members']==r['full_original_paths']==17741 and
            len(r['reads'])==4 and r['reads'][0]==r['reads'][-1] and r['science']==0 and
            s['all_native_root_bytes_checked'] and s['paid_members_waiting_for_immutable_reads']==17741,
            'earlier hosted kernel did not demonstrate all required original file operations')
    return dict(whole=transport_report,all_three_actual_member_hashes=measured)


def prepare(a):
    from types import SimpleNamespace
    dirs=inputs(a.case)
    if a.case=='r811':
        admin=a.ancestor_state
    else:
        admin=Path('r827-received-donor-administration')
    admin.mkdir(parents=True,exist_ok=True)
    verified=admin/'administrative-input';verified.mkdir(exist_ok=True)
    kernel=kernel_receipt(a.provider,verified)
    status=receipt_file(a.case,'prepare')
    require(not status.exists(),'duplicate donor preparation')
    pins={k:TOPIC/'computations'/DONORS[k] for k in dirs}
    subprocess.run(command('r796_receive_completed_meridian.py','--provider',pins['meridian'],
        '--parent',dirs['meridian'],'--state',admin),check=True)
    obj=SimpleNamespace(source=pins['cartesian'],target=dirs['cartesian'],
           snapshot=TOPIC/'computations'/'r796-real-material-cache-provider-for-axial-annuli-20261129.json')
    base=cartesian(obj)
    write_receipt(admin/'administrative-input'/'cartesian-native-verified-manifest.json',base)
    obj=SimpleNamespace(source=pins['angular'],target=dirs['angular'])
    ang=angular(obj)
    write_receipt(admin/'administrative-input'/'angular-native-full-verified-source.json',ang)
    if a.case=='r850':
        out=admin/'administrative-input';out.mkdir(exist_ok=True)
        shutil.copyfile(a.bootstrap,out/'native-upload-bootstrap.json')
        shutil.copyfile(Path(os.environ['RUNNER_TEMP'])/'material-python-closure.json',out/'material-python-closure.json')
        speed(dirs['speed'],pins['speed'],dirs,admin,a.bootstrap)
        subprocess.run(command('r829_stage_the_exact_completed_r827_parent.py','--provider',pins['speed'],
            '--speed',dirs['speed'],'--state',a.ancestor_state),check=True)
    write_receipt(status,dict(case=a.case,admin=str(a.ancestor_state),directories={k:str(v) for k,v in dirs.items()},
        completed_hosted_kernel=kernel,source_pins={k:sha(p.read_bytes()) for k,p in pins.items()},science_evaluations=0))


def serve(a):
    # Keep the daemon processes alive under this same Actions step. Only the
    # original common driver is given the original scientific request.
    dirs=inputs(a.case);state=Path(CURRENT[a.case])
    tag=Path(os.environ['RUNNER_TEMP']);out=receipt_file(a.case,'prepare').parent
    require((out/'prepare.json').is_file() and (state/'continuation.json').is_file(),'incomplete native restore')
    servers=[];start=time.monotonic();exc=None
    try:
        for label,target in dirs.items():
            if label=='meridian':continue
            source=TOPIC/'computations'/DONORS[label]
            manifest=target/'staged-member-sha256.json'
            d=json.loads(manifest.read_bytes());files={n:p for n,p in d.items() if n.startswith('paid/')}
            require(files and all(n.startswith('paid/') and len(Path(n).parts)==2 for n in files),
                    'ambiguous ancestor member names')
            cache=tag/('material-'+a.case+'-third-cache-'+label);cache.mkdir(exist_ok=False)
            m=target/'paid';statfile=out/(label+'.json')
            require(not list(m.iterdir()),'immutable mount path is occupied')
            opts=command('visible_verified_read_only_paid_zip.py','--source',source,'--members',manifest,
                         '--mount',m,'--cache',cache,'--bytes',GIB,'--receipt',statfile)
            for_env=dict(os.environ)
            for_env.pop('MR_TOKEN',None)
            proc=subprocess.Popen(opts,env=for_env)
            servers.append((proc,m,statfile))
            deadline=time.monotonic()+240
            while not os.path.ismount(m):
                require(proc.poll() is None and time.monotonic()<deadline,'original donor kernel mount did not start')
                time.sleep(.5)
            require({x.name for x in m.iterdir()}=={Path(n).name for n in files},'material path set differs')
            sample=min(files,key=lambda n:(files[n][0],n))
            with (target/sample).open('rb') as f:
                require(hashlib.file_digest(f,'sha256').hexdigest()==files[sample][1],'original kernel byte read differs')
        science_env=dict(os.environ)
        science_env.pop('GH_TOKEN',None)
        subprocess.run(command('run_inverse_rotational_metric_20261126.py','--request',a.scientific_request,
                              '--lane',a.lane),env=science_env,check=True)
    except BaseException as error:
        exc=error
    errors=[]
    for proc,m,statfile in reversed(servers):
        if os.path.ismount(m):
            if subprocess.run(['fusermount3','-u',str(m)]).returncode:errors.append('unmount '+str(m))
        try:proc.wait(timeout=20)
        except subprocess.TimeoutExpired:
            proc.terminate();proc.wait(timeout=15);errors.append('daemon '+str(m))
        try:
            r=json.loads(statfile.read_bytes())
            if r['status']!='closed' or r['errors'] or proc.returncode!=0:errors.append('unclean '+str(m))
        except (OSError,KeyError,ValueError):errors.append('missing report '+str(m))
    archive=state/'previous-natural'/str(a.source_run)/'original-donor-reads'
    archive.mkdir(parents=True,exist_ok=True)
    for f in out.glob('*.json'):shutil.copyfile(f,archive/f.name)
    write_receipt(archive/'summary.json',dict(elapsed=time.monotonic()-start,original_science_error=repr(exc) if exc else None,
                                             transport_errors=errors,own_state_was_regular=True))
    if exc:raise exc
    require(not errors,'original archive read or unmount failed: '+str(errors))


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==transport.REPO.lower(),
            'public hosted allocation only')
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['prepare','serve']);p.add_argument('--case',required=True,choices=CURRENT)
    p.add_argument('--provider',type=Path);p.add_argument('--ancestor-state',type=Path);p.add_argument('--bootstrap',type=Path)
    p.add_argument('--scientific-request',type=Path);p.add_argument('--source-run',type=int);p.add_argument('--lane')
    a=p.parse_args()
    if a.mode=='prepare':prepare(a)
    else:serve(a)


if __name__=='__main__':main()
