"""Find exact native H060 history members in the three registered paired-work archives."""
import argparse
from hashlib import sha1, sha256
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import contact_measured_material_sources_over_positive_shoulder_subdomains_4f20805d as source

BASE = Path(__file__).resolve().parents[1]
HELPER = '6cc2e81bc3e4a28fa5b027f74afabf45edda4943aa60c63ef7e60ef69f73dfed'
IDS = (16123084372,16125619413,16098041805)
NATIVE = (15670344876,1337051,'31d53cd70618008583093104232e7a1dfda8a37c1d1818feb5e9b1df20a803e7')
STATES = (876385,'73470849b8b281d766ebed704789279f45092c7420f781d7b26c7d6df3efb52d')
CYCLE = (564003,'b78a263517d875fa2898917b5b5d097248374e7bdf3e3222c313501f5e894888')
OUT = 'H060_native_145_state_archive_member_inventory.json'


def check(ok,message):
    if not ok:
        raise ValueError(message)


def identity(data):
    return len(data),sha256(data).hexdigest()


def header(stream):
    version=np.lib.format.read_magic(stream)
    if version==(1,0):
        shape,fortran,dtype=np.lib.format.read_array_header_1_0(stream)
    else:
        check(version in ((2,0),(3,0)),'Unknown NPY header version')
        # The eleven native keys use primitive ASCII dtype descriptors in all supported formats.
        shape,fortran,dtype=np.lib.format.read_array_header_2_0(stream)
    check(not dtype.hasobject,'Unexpected object dtype')
    return tuple(shape),bool(fortran),dtype


def profile_npz(container,expected):
    files=container.infolist()
    if not files or not all(v.filename.endswith('.npy') for v in files):
        return False,False
    if len(files)!=11 or {v.filename for v in files}!=set(expected):
        return True,False
    for name,shape in (('x.npy',(145,627)),('d.npy',(145,2))):
        with container.open(name) as f:
            dims,_,_=header(f)
        if dims!=shape:
            return True,False
    return True,True


def verify_candidate(data,expected,q):
    size,sha=identity(data)
    file_hashes={}
    with ZipFile(BytesIO(data)) as z:
        for name in expected:
            with z.open(name) as f:
                header(f)
                h=sha256()
                for part in iter(lambda:f.read(1<<18),b''):
                    h.update(part)
            file_hashes[name]=h.hexdigest()
    with np.load(BytesIO(data),allow_pickle=False) as f:
        # The original raw() hashes C-contiguous logical bytes, preserving dtype including Unicode.
        raw={k+'.npy':source.raw(f[k]) for k in f.files}
        shapes={k:list(f[k].shape) for k in f.files}
        same=raw==expected
        history=False
        if same:
            cycle=(BASE/q['cycle_path']).read_bytes()
            check(identity(cycle)==CYCLE and sha1(b'blob '+str(len(cycle)).encode()+b'\0'+cycle).hexdigest()==
                  q['cycle_git_blob'],'Different Git copy of the original cycle')
            records=json.loads(cycle)
            history=(json.loads(f['metadata'].item())==records and f['x'].shape==(145,627) and
                     f['d'].shape==(145,2) and len(records['states'])==145 and
                     np.array_equal(f['theta_deg'],[r['theta_deg'] for r in records['states']]))
            check(history,'Original logical array hashes but different native history')
    exact=(size,sha)==STATES
    check(not exact or same,'Exact original container but different logical arrays')
    return dict(bytes=size,sha256=sha,exact_container=exact,shapes=shapes,
                logical_raw_sha256=raw,npy_data_payload_sha256=file_hashes,
                all_11_original_raw_hashes_match=same,all_11_npy_payloads_match=file_hashes==expected,
                original_cycle_and_native_history=history)


def inventory(a,q,arc,old):
    pack=a.grid_dir/(str(arc['archive_id'])+'.zip')
    source.download(arc,pack)
    check(identity(pack.read_bytes())==(arc['archive_bytes'],arc['archive_sha256']),'Different donor archive')
    expected=old['npy_raw_payload_sha256']
    exact=[];logical=[];npz=[];rows=[]
    with ZipFile(pack) as z:
        infos=z.infolist()
        check(len(infos)==len({i.filename for i in infos}),'Duplicate donor member')
        for i in infos:
            if i.is_dir():
                continue
            row=dict(member=i.filename,bytes=i.file_size)
            data=None;candidate=False
            if i.file_size in (STATES[0],NATIVE[1]):
                data=z.read(i)
                _,row['sha256']=identity(data)
                rows.append(row)
                if (i.file_size,row['sha256'])==NATIVE[1:]:
                    with ZipFile(BytesIO(data)) as nested:
                        check(len(nested.namelist())==len(set(nested.namelist())),'Duplicate native archive member')
                        check(identity(nested.read('cycle.json'))==CYCLE,'Different nested native cycle')
                        data=nested.read('states.npz')
                    check(identity(data)==STATES,'Different nested original states')
                    row['nested']='states.npz'
                    candidate=True
            if not candidate:
                with z.open(i) as part:
                    magic=part.read(4)
                    if magic not in (b'PK\x03\x04',b'PK\x05\x06'):
                        if i.filename.lower().endswith('.npz'):
                            npz.append([i.filename,i.file_size,'invalid ZIP signature'])
                        continue
                    with ZipFile(part) as inner:
                        is_npz,candidate=profile_npz(inner,expected)
                        if is_npz or i.filename.lower().endswith('.npz'):
                            npz.append([i.filename,i.file_size])
            if not candidate:
                continue
            if data is None:
                data=z.read(i)
            if 'sha256' not in row:
                rows.append(row)
            v=verify_candidate(data,expected,q)
            row['states']=v
            if v['exact_container']:
                exact.append(i.filename)
            elif v['all_11_original_raw_hashes_match']:
                logical.append(i.filename)
    return dict(archive=arc,verified_donor=True,files=sum(not i.is_dir() for i in infos),npz_members=npz,
                candidates=rows,exact_members=exact,same_raw_other_containers=logical)


def encode(value):
    return (json.dumps(value,separators=(',',':'),allow_nan=False)+'\n').encode()


def separate_pages(out,row,key):
    items=row.pop(key,[])
    refs=[]
    page=[]
    def emit():
        data=encode(page)
        check(len(data)<100000,'Individual inventory page too large')
        name='H060_native_inventory_%d_%s_%d.json'%(row['archive']['archive_id'],key,len(refs))
        (out/name).write_bytes(data)
        refs.append([name,len(page),len(data),sha256(data).hexdigest()])
    for item in items:
        if page and len(encode(page+[item]))>65000:
            emit()
            page=[]
        page.append(item)
    if page:
        emit()
    row[key+'_pages']=refs


def run(a):
    check(source.digest(source.HERE)==HELPER and source.digest(a.plan)==a.plan_sha256,'Different reader or plan')
    q=json.loads(a.plan.read_bytes())
    audit=source.signed(q['audit'])['child']
    check((audit['id'],audit['zip_bytes'],audit['zip_sha256'])==NATIVE and
          audit['receipt_sha256']==q['receipt_sha256'],'Different original audit')
    old=audit['members']['states.npz']
    check((old['bytes'],old['sha256'])==STATES and len(old['npy_raw_payload_sha256'])==11 and
          (audit['members']['cycle.json']['bytes'],audit['members']['cycle.json']['sha256'])==CYCLE,
          'Different original cycle or coefficient signatures')
    check(tuple(arc['archive_id'] for arc in q['donors'])==IDS,'Different donor archives')
    doc=dict(original=NATIVE,states=STATES,cycle=CYCLE,cycle_git_blob=q['cycle_git_blob'],
             native_receipt=q['receipt_sha256'],donors=[],new_integrations=0)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    for arc in q['donors']:
        try:
            row=inventory(a,q,arc,old)
        except Exception as exc:
            row=dict(archive=arc,verified_donor=False,error=type(exc).__name__,reason=str(exc)[:800])
        doc['donors'].append(row)
    complete=all(r['verified_donor'] for r in doc['donors'])
    doc['all_donors_checked']=complete
    doc['exact_states_found']=True if any(r.get('exact_members') for r in doc['donors']) else False if complete else None
    doc['same_raw_other_container_found']=True if any(r.get('same_raw_other_containers') for r in doc['donors']) else False if complete else None
    if len(encode(doc))>=95000:
        for row in doc['donors']:
            if row['verified_donor']:
                for key in ('npz_members','candidates'):
                    separate_pages(a.out,row,key)
    body=encode(doc)
    check(len(body)<100000,'Inventory exceeds report size limit')
    (a.out/OUT).write_bytes(body)
    if not complete:
        raise ValueError('Incomplete donor inventory; see individual errors')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','grid-dir','out'):
        p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--plan-sha256',required=True)
    run(p.parse_args())
