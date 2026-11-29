"""Receive the complete natural R799 source and its exact, already recovered R792 material master."""
import hashlib
import json
import os
from pathlib import Path
import time
import zipfile
from completed_artifact_prefetch_20261128 import plain,receive,require


def checked(raw,ref):
    require(len(raw)==ref['bytes'] and hashlib.sha256(raw).hexdigest()==ref['sha256'],'Incorrect scientific literal: '+ref['name'])
    return raw


def get_group(spec,items,out,tmp,name):
    archive=tmp/(name+'.zip')
    report=receive(spec,archive)
    result=[]
    try:
        with zipfile.ZipFile(archive) as z:
            names=z.namelist()
            require(len(names)==len(set(names)),'Repeated original ZIP member.')
            for field,ref in items.items():
                base=ref['name']
                require(Path(base).name==base and base not in ('','.','..'),'Invalid original exported member name.')
                if 'member' in ref:
                    path=ref['member']
                else:
                    matches=[n for n in names if Path(n).name==base]
                    if not matches:
                        by_size=[v.filename for v in z.infolist() if v.file_size==ref['bytes']]
                        matches=[n for n in by_size if hashlib.sha256(z.read(n)).hexdigest()==ref['sha256']]
                    require(len(matches)==1,'An original recovered member is not uniquely identifiable.')
                    path=matches[0]
                raw=checked(z.read(path),ref)
                destination=out/base
                if destination.exists():require(destination.read_bytes()==raw,'Conflicting ancestor member names.')
                else:destination.write_bytes(raw)
                result.append(dict(field=field,member=path,name=base,bytes=ref['bytes'],sha256=ref['sha256']))
            report['member_count']=len(names);report['uncompressed_bytes']=sum(v.file_size for v in z.infolist())
    finally:
        if archive.exists():archive.unlink()
    return dict(archive=report,members=result)


def original_accepted_arrays(spec,out):
    from r754_ranged_zip import RangedArchive
    from completed_artifact_prefetch_20261128 import verified_metadata
    provider=verified_metadata(spec);members=spec['members']
    with RangedArchive(spec,authenticated=True) as ar,zipfile.ZipFile(ar) as z:
        infos=z.infolist();names={v.filename for v in infos}
        require(len(infos)==len(names)==spec['member_count'] and sum(v.file_size for v in infos)==spec['uncompressed_bytes'],
                'Different whole original sparse ZIP inventory.')
        copied=[]
        for key in ('final','units'):
            v=members[key];dest=out/v['name']
            if not dest.is_file():
                raw=checked(z.read(v['member']),v);dest.write_bytes(raw)
        raw=checked((out/members['final']['name']).read_bytes(),members['final'])
        f=json.loads(raw);a=f['last_accepted']
        require(f['kind']=='paid_partial' and f['actual'] is None and f['fingerprint']==spec['fingerprint']
                and f['next']=='r799_s2_i14_complete_column_190' and (a['stage'],a['iteration'])==(2,13),
                'Different original accepted or unfinished state.')
        tag=f'r799_s2_i13_trial_{a["group"]}_{a["ridge"]}_{a["scale"]}_actual_geometry_'
        selected=['new_transfer_full_angle_projection',tag+'0',tag+'1']
        require(selected==spec['accepted_native_keys'],'The requested paid material does not correspond to the actual accepted trial.')
        units=checked((out/members['units']['name']).read_bytes(),members['units'])
        chosen={};seen=set()
        for row in units.splitlines():
            v=json.loads(row);key=v['key']
            require(key not in seen and v['fingerprint']==f['fingerprint'],'Mixed or repeated source science unit.')
            seen.add(key)
            if key in selected:chosen[key]=v['data']
            elif key=='r799_s2_i13_accepted':require(v['data']==a,'Conflicting accepted parameter and selection record.')
        require(len(seen)==f['retained_units'] and 'r799_s2_i13_accepted' in seen and set(chosen)==set(selected),
                'Incomplete original native scientific receipt.')
        for key in selected:
            rec=chosen[key];name='a_'+hashlib.sha256(key.encode()).hexdigest()+'.npz'
            require(rec['kind']=='npz' and rec['name']==name and name in names,'Different native array receipt.')
            raw=checked(z.read(name),rec);(out/name).write_bytes(raw)
            copied.append(dict(key=key,**rec))
        return dict(provider=provider,real_etag=ar.etag,original_zip_sha256_recomputed=False,original_full_size=ar.length,
                    checked_actual_members=copied,received_range_bytes=ar.bytes_received,ranges=ar.ranges)


def main():
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()=='rogerhu12/math-research-public',
            'Only the authorized public Actions job may prepare this scientific input.')
    req=json.loads(Path(os.environ['R809_REQUEST']).read_bytes());pins=req['completed_sources']
    tmp=Path(os.environ['RUNNER_TEMP']);out=Path('r809-sources');out.mkdir(exist_ok=False)
    ck=tmp/'r809-paid';ck.mkdir(exist_ok=True)
    t=time.monotonic();report=dict(new_science=0,original_log_reads=0,completed=False,archives=[])
    try:
        old=pins['r799'];members=old['members']
        if old.get('selected_source')=='actual_accepted_934':
            if 'completed_metadata_copy' in old:
                docs={k:{a:b for a,b in members[k].items() if a!='member'} for k in ('final','units')}
                report['archives'].append(get_group(old['completed_metadata_copy'],docs,out,tmp,'accepted-native-metadata'))
            report['archives'].append(original_accepted_arrays(old,out))
        else:
            require(set(members)=={'final','units','independent_six','config'},'Incomplete terminal source.')
            report['archives'].append(get_group(old,{k:members[k] for k in ('final','units','independent_six')},out,tmp,'r799-actual-completed'))
        data=pins['r792'];master=data['members']['master']
        recovered=data['completed_master_copy']
        report['archives'].append(get_group(recovered,{'master':{k:v for k,v in master.items() if k!='member'}},out,tmp,'r792-original-master-copy'))
        for parent in (old,data):
            cf=parent['members']['config'];source=Path(parent['original_configuration_path'])
            require(req['source_sha256'][str(source)]==cf['sha256'] and Path(cf['name']).name==cf['name'],'Wrong original source configuration.')
            (out/cf['name']).write_bytes(checked(source.read_bytes(),cf))
        final=json.loads((out/members['final']['name']).read_bytes());require(final['fingerprint']==old['fingerprint'],'Wrong natural R799 scientific endpoint.')
        report['original_science_seconds']=final['exclusive_science_seconds'];report['completed']=True
    finally:
        report['administrative_seconds']=time.monotonic()-t
        (ck/'transport.json').write_text(plain(report)+'\n');print('R809_TRANSPORT',plain(report),flush=True)


if __name__=='__main__':main()
