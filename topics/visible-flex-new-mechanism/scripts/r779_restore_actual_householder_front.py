"""Check every byte of the finished R779 checkpoint and restore the original 1800 s scientific continuation."""
import argparse
import ast
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import shutil
import struct
import time
import zipfile
from completed_artifact_prefetch_20261128 import REPO,digest,emit,plain,receive,require,space,utc,verified_metadata
from r760_completed_paid23_prefetch import CheckpointBytes,checked_member


def recover(check,stage,parent,reserve):
    provider=verified_metadata(check)
    if stage.exists():raise ValueError('An unverified previous restoration is already present.')
    rows={}
    with CheckpointBytes(check) as stream,zipfile.ZipFile(stream) as z:
        infos=z.infolist();names=[v.filename for v in infos]
        require(len(names)==len(set(names))==check['member_count'],'Different completed member table.')
        total=sum(v.file_size for v in infos);require(total==check['expanded_bytes'],'Different completed expanded size.')
        capacity=space(stage.parent,total+parent['artifact_bytes']+reserve)
        stage.mkdir()
        for v in sorted(infos,key=lambda q:q.header_offset):
            pp=checked_member(v);stream.hash_until(v.header_offset);file=stage.joinpath(*pp.parts)
            if v.is_dir():file.mkdir(exist_ok=True,parents=True);continue
            file.parent.mkdir(exist_ok=True,parents=True);sha=hashlib.sha256();n=0
            with z.open(v) as src,file.open('xb') as dest:
                for part in iter(lambda:src.read(2**20),b''):
                    dest.write(part);sha.update(part);n+=len(part)
            require(n==v.file_size,'Incomplete original member: '+v.filename)
            rows[v.filename]=(n,sha.hexdigest())
        stream.hash_until(stream.length)
        require(stream.hashed==stream.length and stream.ordered.hexdigest()==check['artifact_sha256']
                and stream.etag==check['strong_etag'],'Original complete checkpoint bytes or strong ETag differ.')
        report=dict(provider=provider,member_count=len(names),expanded_bytes=total,original_zip_sha256=stream.ordered.hexdigest(),
                    official_zip_bytes_hashed=stream.hashed,strong_etag=stream.etag,range_count=stream.ranges,
                    received_bytes=stream.bytes_received,measured_disk=capacity,additional_science_output_reserve=reserve,
                    duplicate_local_checkpoint_zip_bytes=0,scientific_evaluations=0)
    return rows,report


def columns_metadata(path):
    # Read the stored JSON byte array; do not import a numerical library or evaluate the matrix.
    with zipfile.ZipFile(path) as z:
        v=z.getinfo('meta.npy');require(v.file_size<2**20,'Unexpectedly large original batch metadata.')
        stream=z.open(v)
        with stream:
            pre=stream.read(8);require(pre[:6]==b'\x93NUMPY' and pre[6] in (1,2,3),'Incorrect original NPY metadata header.')
            size=struct.unpack('<H' if pre[6]==1 else '<I',stream.read(2 if pre[6]==1 else 4))[0]
            header=ast.literal_eval(stream.read(size).decode('latin1'))
            require(header['descr']=='|u1' and not header['fortran_order'] and len(header['shape'])==1,'Wrong packed JSON byte array.')
            encoded=stream.read();require(len(encoded)==header['shape'][0],'Short original metadata.')
    return json.loads(encoded)


def verify(stage,rows,check,parent):
    for key,pair in check['documents'].items():
        require(rows.get(key)==tuple(pair),'Incorrect immutable original '+key)
    def doc(k):return json.loads((stage/(k+'.json')).read_bytes())
    ident=doc('input-identity');term=doc('terminal');state=doc('continuation')
    fid=check['input_identity'];op=term.get('active_operation') or {};base=check['active_key'][:-2]
    sid=str(check['run_id'])+'-1'
    require(digest(plain(ident).encode())==fid and ident['settings']['R775_original']==parent and
            term['run']==sid and term['input_identity']==fid and term['original']==parent['input_identity'] and
            term.get('error') is None and term['accepted']==state['accepted']==check['accepted'] and
            op==dict(kind=check['active_kind'],key=check['active_key'],run=sid),'Incorrect input, accumulated state or operation.')
    q=state['q'];qid=base[3]
    require(len(q)==1082 and digest(struct.pack('<1082d',*q))==qid['sha256'] and state['current']['q']==qid and
            state['current']['phase']==base[0] and state['degree']==base[1] and state['r779_locked_parent_state']['original_incomplete_J_columns']==714,
            'The current all-material point or the 714 original paid columns differ.')
    material=doc('original-material/material-receipt')
    require(rows['original-material/material-receipt.json'][1]==ident['settings']['material_receipt_sha256'] and
            len(material['objects'])==21,'Different true inherited physical material.')
    for v in material['objects'].values():
        path='original-material/'+v['provider']+'/'+v['member']
        require(rows.get(path)==(v['bytes'],v['sha256']),'Wrong original physical member '+path)
    def name(kind,key):return kind+'-'+digest(plain([fid,kind,key]).encode())+'.npz'
    expected=set();counts=Counter();jac=set()
    with (stage/'cost.jsonl').open('rb') as stream:
        for line in stream:
            row=json.loads(line)
            if row['event']!='saved':continue
            kind,key=row['kind'],row['key'];file=name(kind,key)
            require(row['file']==file and file not in expected and rows.get('paid/'+file,(None,))[0]==row['bytes'],
                    'Incorrect original paid receipt '+file)
            expected.add(file);counts[kind]+=1
            if kind=='r775_true_column_batch':
                hdr=columns_metadata(stage/'paid'/file)
                require(hdr['semantic']==[fid,kind,key] and hdr['tree'][0]=='dict','Incorrect original scalar-column identity.')
                d={a[1]:b[1] for a,b in hdr['tree'][1] if a[0]==b[0]=='scalar'}
                path='jacobians/'+file[:-4]+'.npy'
                require(d['file']==path and rows.get(path)==(d['size'],d['sha256']),'Different uncompressed physical matrix '+path)
                jac.add(path)
    require(set(v[5:] for v in rows if v.startswith('paid/'))==expected and len(expected)==check['saved_count']
            and counts['r775_full_small_SVD']==check['completed_spectra'],'Wrong immutable paid count or complete spectra.')
    require(jac=={v for v in rows if v.startswith('jacobians/')},'Missing original matrix-file receipt.')
    m,n,block=base[-3:];a,b=check['active_key'][-2:];step=n-2
    for l in range(0,n,block):
        require(name('r775_true_column_batch',base+[l,min(l+block,n)]) in expected,'Missing original current column range.')
    for j in (0,n//3,2*n//3,n-1,216,217):
        require(name('r775_independent_signed_column',base+[j]) in expected,'Missing original independently checked column.')
    for l in range(0,a,step):
        require(name(check['active_kind'],base+[l,min(l+step,m)]) in expected,'Missing a previous raw and scaled leaf.')
    require((a,b)==(283*step,284*step) and name(check['active_kind'],check['active_key']) not in expected and
            name('r775_full_small_SVD',base+['complete']) not in expected,'The nominated first unpaid operation differs.')
    old=(stage/'previous-terminals');old.mkdir(exist_ok=True);target=old/(sid+'.json')
    if target.exists():require(target.read_bytes()==(stage/'terminal.json').read_bytes(),'Historical terminal collision.')
    else:shutil.copyfile(stage/'terminal.json',target)
    return dict(input_identity=fid,verified_cost_objects=len(expected),all_saved_counts=dict(counts),
                all_jacobian_files_verified=len(jac),retained_all_current_columns=n,retained_independent_columns=6,
                retained_current_completed_leaves=a//step,actual_next=op,prior_all_source_documents=check['documents'])


def main():
    p=argparse.ArgumentParser()
    for key in ('checkpoint-metadata','parent-metadata','parent-zip','state'):p.add_argument('--'+key,required=True)
    p.add_argument('--new-science-reserve-bytes',type=int,required=True);a=p.parse_args()
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower()
            and os.environ.get('GITHUB_RUN_ID','').isdigit(),'Use the specified public Actions receiver.')
    ck=json.loads(Path(a.checkpoint_metadata).read_bytes());parent=json.loads(Path(a.parent_metadata).read_bytes())
    require(ck['artifact_id']==15287211192 and parent['artifact_id']==15284171470 and a.new_science_reserve_bytes>0,
            'Wrong original R779 checkpoint, R775 ancestor or new-output reserve.')
    root=Path(a.state);stage=root.with_name(root.name+'.restoring')
    require(not root.exists(),'Do not replace an existing scientific state.')
    started=time.monotonic();report=dict(started_at=utc(),old_log_requests=0,scientific_evaluations=0,complete=False)
    rows,report['R779']=recover(ck,stage,parent,a.new_science_reserve_bytes)
    report['restore']=verify(stage,rows,ck,parent)
    stage.replace(root);folder=root/'transport';folder.mkdir(exist_ok=True)
    rece=folder/(os.environ['GITHUB_RUN_ID']+'-'+os.environ.get('GITHUB_RUN_ATTEMPT','1')+'-original-householder.json')
    rece.write_text(plain(report)+'\n')
    report['R775']=receive(parent,Path(a.parent_zip))
    report.update(complete=True,completed_at=utc(),administrative_seconds=time.monotonic()-started)
    rece.write_text(plain(report)+'\n');emit(report)


if __name__=='__main__':main()
