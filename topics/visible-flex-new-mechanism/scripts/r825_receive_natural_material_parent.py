"""Byte-only recovery of the selected naturally completed R809 state and the already-paid true caps.

All scientific arrays are transferred by their original receipts. No model
or parent scientific package is imported by this receiver.
"""
import hashlib,json,os,re,struct,time,zipfile
from pathlib import Path
from completed_artifact_prefetch_20261128 import receive,require,plain,verified_metadata
from r754_ranged_zip import RangedArchive


def digest(b):return hashlib.sha256(b).hexdigest()


def put(raw,record,directory):
    name=record['name'];require(Path(name).name==name and name not in ('','.','..'),'Unexpected output name.')
    require(len(raw)==record['bytes'] and digest(raw)==record['sha256'],'Wrong original bytes: '+name)
    p=directory/name
    if p.exists():require(p.read_bytes()==raw,'Duplicate destination has different bytes.')
    else:p.write_bytes(raw)


def names(z):
    info=z.infolist();mapping={}
    for row in info:
        require(row.filename not in mapping,'Duplicated ZIP member.');mapping[row.filename]=row
    return mapping


def find(z,inventory,rec):
    if 'member' in rec and rec['member'] in inventory:return rec['member']
    matches=[k for k in inventory if Path(k).name==rec['name'] and inventory[k].file_size==rec['bytes']]
    if len(matches)!=1:
        matches=[k for k,v in inventory.items() if v.file_size==rec['bytes'] and digest(z.read(k))==rec['sha256']]
    require(len(matches)==1,'Member not uniquely determined by its original bytes.')
    return matches[0]


def regular(tmp,report,spec,selected):
    p=tmp/'one-r825-transport.zip';tr=receive(spec,p);out=[]
    try:
        with zipfile.ZipFile(p) as z:
            inv=names(z)
            for rec,directory in selected:
                name=find(z,inv,rec);put(z.read(name),rec,directory);out.append(dict(member=name,**{k:rec[k] for k in ('bytes','sha256')}))
        report.append(dict(archive=tr,output=out))
    finally:
        if p.exists():p.unlink()


def sparse(spec,selected,report):
    original=verified_metadata(spec)
    with RangedArchive(spec,authenticated=True) as a,zipfile.ZipFile(a) as z:
        inv=names(z)
        require(len(inv)==spec['member_count'] and sum(q.file_size for q in inv.values())==spec['uncompressed_bytes'],
                'Incomplete or different immutable ZIP inventory.')
        copied=[]
        for key,rec,out in selected:
            name=find(z,inv,rec);put(z.read(name),rec,out);copied.append(dict(key=key,member=name,name=rec['name'],bytes=rec['bytes'],sha256=rec['sha256']))
        report.append(dict(verified_provider=original,strong_etag=a.etag,actual_range_bytes=a.bytes_received,
                           actual_ranges=a.ranges,recomputed_whole_zip=False,output=copied))


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()=='rogerhu12/math-research-public',
            'Only the public destination is authorized.')
    req=json.loads(Path(os.environ['R825_REQUEST']).read_bytes());p=req['completed_sources'];a=p['r809'];members=a['members']
    tmp=Path(os.environ['RUNNER_TEMP']);out=Path('r825-sources');out.mkdir(exist_ok=False)
    r809=out/'r809';r734=out/'r734';r773=out/'r773'
    for d in (r809,r734,r773):d.mkdir()
    ck=tmp/'r825-paid';ck.mkdir(exist_ok=True);start=time.monotonic()
    tr=dict(completed=False,original_log_reads=0,new_science=0,archives=[])
    try:
        regular(tmp,tr['archives'],p['r792_master_provider'],[(p['r792_master'],r809)])
        regular(tmp,tr['archives'],p['r792_final_provider'],[(p['r792_final'],r809)])
        regular(tmp,tr['archives'],p['r799_units_provider'],[(p['original_R799_units'],out)])
        regular(tmp,tr['archives'],p['r734_provider'],[(r,r734) for r in p['r734_members']])
        regular(tmp,tr['archives'],a['completed_metadata_copy'],[(members[k],r809) for k in ('final','units')])
        fc=members['config'];path=Path(a['original_configuration_path'])
        require(req['source_sha256'][str(path)]==fc['sha256'],'The actual selected R809 scientific options changed.')
        put(path.read_bytes(),fc,r809)
        final=json.loads((r809/members['final']['name']).read_bytes());sel=a['selected']
        require(final['kind'] in ('terminal','paid_partial') and final['error'] is None and final['fingerprint']==a['fingerprint'],
                'R809 has no genuine completed scientific receipt.')
        src={}
        for line in (r809/members['units']['name']).read_bytes().splitlines():
            v=json.loads(line);k=v['key'];require(v['fingerprint']==final['fingerprint'] and k not in src,'Mixed original R809 scientific identities.')
            src[k]=v['data']
        require(len(src)==final['retained_units'],'Incomplete original R809 paid ledger.')
        tag=sel['pair_key'].rsplit('_q_',1)[0]
        pattern=re.compile(re.escape(tag)+f"_i{sel['iteration']}_"+r'[0-9a-f]{16}_accepted')
        matches=[k for k,v in src.items() if pattern.fullmatch(k) and v==final['last_accepted']]
        require(len(matches)==1,'The full pinned terminal acceptance does not select one original unit.')
        acckey=matches[0];acc=src[acckey]
        raw=b''.join(struct.pack('<d',v) for v in acc['x'])
        require(acc==final['last_accepted'] and len(raw)==8*sel['dimension'] and digest(raw)==sel['x_sha256'],
                'Wrong accepted observation or original complete real parameter vector.')
        tag=acckey.split('_i')[0]
        expected=[sel['pair_key'],tag+'_native_full_rotation_grid',*sel['edge_keys']]
        require(len(expected)==4 and len(set(expected))==4 and all(k in src for k in expected),'Missing actual physical parent operand.')
        nat=[]
        for k in expected:
            r=src[k]
            require(r['kind']=='npz' and r['name']=='a_'+digest(k.encode())+'.npz','Wrong original native member key.')
            if 'selected_members' in sel:require(all(r[n]==sel['selected_members'][k][n] for n in ('bytes','name','sha256')), 'Wrong selected native receipt.')
            nat.append((k,r,r809))
        sparse(a,nat,tr['archives'])
        resolved=dict(original_fingerprint=final['fingerprint'],accepted_key=acckey,stage=sel['stage'],
                      iteration=sel['iteration'],pair_key=sel['pair_key'],
                      array_receipts={k:src[k] for k in expected})
        (r809/'r825-resolved-original-operands.json').write_text(plain(resolved)+'\n')
        # Native records are independent of the new optimization. Preserve every original f=1 cap lookup,
        # including earlier finer labels; either its exact old R773 file or the whole run must be present.
        spec=p['r773_provider'];arc=tmp/'one-r825-773.zip';provider=receive(spec,arc)
        try:
            with zipfile.ZipFile(arc) as z:
                inventory=names(z);d=p['r773_ledger'];lz=z.read(find(z,inventory,d));put(lz,d,r773)
                ledger=json.loads(lz);selected=[]
                require(ledger['fingerprint']==p['r773_fingerprint'],'Wrong R773 native curvature family.')
                for k,(size,sha) in ledger['kept'].items():
                    if not k.startswith('native_'):continue
                    rec=dict(name=k+'.npz',bytes=size,sha256=sha);name=find(z,inventory,rec);put(z.read(name),rec,r773);selected.append(rec)
                require(len(selected)>0 and len(selected)==sum(k.startswith('native_') for k in ledger['kept']),
                        'Incomplete authenticated R773 native lookup inventory.')
                if p.get('r773_native_count') is not None:
                    require(len(selected)==p['r773_native_count'],'Unexpected original native count.')
                tr['archives'].append(dict(archive=provider,native_count=len(selected),native_files=selected))
        finally:
            if arc.exists():arc.unlink()
        tr.update(completed=True,original_R809_kind=final['kind'],original_R809_next=final['next'],
                  original_R809_science_seconds=final['exclusive_science_seconds'],selected=sel,resolved=resolved)
    finally:
        tr['administrative_seconds']=time.monotonic()-start
        (ck/'transport.json').write_text(plain(tr)+'\n')
        print('R825_TRANSPORT',plain({k:v for k,v in tr.items() if k!='archives'}),flush=True)


if __name__=='__main__':main()
