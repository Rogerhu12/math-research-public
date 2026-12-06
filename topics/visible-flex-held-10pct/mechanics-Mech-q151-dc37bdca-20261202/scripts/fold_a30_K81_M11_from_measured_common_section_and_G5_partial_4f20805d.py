"""Continue each 30-degree K81/M11 fixed-wall branch from its own signed source states."""
import inspect
import json
from copy import copy
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

import fold_a30_K81_M11_connected_roots_with_the_measured_retained_coordinates_4f20805d as measured
import read_a30_K81_M11_actual_connected_pair_and_material_cursors_4f20805d as reader

radial, branch, require = measured.radial, measured.branch, measured.require
read = reader.previous.read_registered

def recover(a, plan, proof, registration, temp):
    names = ['same_middle_M11']
    if plan['role'] == 'minimum':
        names.extend(['minimum-M11-01', 'minimum-M11-02'])
    archive = temp/'actual-connected-M11.zip'
    reader.archive.archive_download(registration,archive)
    restored = {}
    with ZipFile(archive) as z:
        require(len(z.namelist()) == len(set(z.namelist())), 'Repeated archived material source')
        def put(member, digest):
            if member not in restored:
                measured.original.archive.take(z,a.out,member,digest)
                restored[member] = digest
            require(restored[member]==digest,'Different identities for the same source member')
            return a.out/member
        for name in names:
            spec = plan['nodes'][name]
            binding = proof['source_records'][name]
            require(spec[0].endswith('/'+binding['member']) and spec[1]==binding['sha256'],
                    'Different original M11 material node')
            node = read(spec)
            prefix = ('points',name)
            for member, entry in node['source_cursors'].items():
                parts=Path(member).parts
                require(parts[:2]==prefix and parts[2] in ('G3','G5') and
                        parts[3:]==('states','blocks','full_section','index.json'),'Different source directory')
                q=json.loads(put(member,entry['sha256']).read_bytes())
                total=328 if parts[2]=='G3' else 556
                expected=62 if (name,parts[2])==('minimum-M11-02','G5') else total
                require(q['phase']=='full_section' and q['completed']==entry['completed']==expected and
                        q['total']==entry['total']==total and q['contract_sha256']==entry['contract'],
                        'Different saved M11 source cursor')
                for segments in q['members'].values():
                    end=0
                    for part in segments:
                        require(part['start']==end and end<=part['stop'] and
                                part['file']==part['sha256']+'.npz','Different source piece')
                        put(str(Path(member).parent/part['file']),part['sha256'])
                        end=part['stop']
            for pointer, record in node['latest_states'].items():
                require(Path(pointer).parts[:2]==prefix and Path(pointer).name=='progress.json',
                        'Different numerical checkpoint path')
                m=json.loads(put(pointer,record['progress_sha256']).read_bytes())
                require(m['checkpoint_sha256']==record['checkpoint_sha256'] and
                        m['x_sha256']==record['x_sha256'] and m['parent']==record['parent'] and
                        m['profile_contract']==proof['contract'] and (m['K'],m['M'],m['angle_deg'],m['h_mm'])==(81,11,30,.00365)
                        and str(Path(pointer).parent/m['checkpoint_file'])==record['member'],
                        'Different actual field, source or predecessor')
                put(record['member'],record['checkpoint_sha256'])
    archive.unlink()
    radial.save(a.out/'original_M11_material_recovery.json',dict(role=plan['role'],
        contract=proof['contract'],source=registration['archive_sha256'],nodes=names,
        member_count=len(restored),member_digest=branch.nested.signature(restored)))


def run(a,p,tmp):
    registration=read(p['parent_archive'])
    proof=read(p['actual_readback'])
    require(p['role'] in ('minimum','saddle') and radial.sha(Path(reader.__file__))==p['source_reader_sha256'] and
            radial.sha(Path(measured.__file__))==registration['producer_entry'][1] and
            registration['archive_sha256']==proof['archive_sha256'] and proof['archive_id']==registration['archive_id'] and
            proof['h_mm']==.00365 and proof['natural_reference']['reference_h_mm']==.05 and
            (proof['physical'],proof['fixed_C_S'])==(5628,5620) and proof['accepted_pair'] is None and
            proof['incomplete']['status']=='time_budget','Different original K81/M11 archive')
    middle=proof['interior'][-1]
    history=proof['branches']['minimum']
    require(middle['G5_state']==p['middle']==history['common_middle'] and middle['force_sign']==-1 and
            len(history['steps'])==1 and history['steps'][0]['accepted'] and history['root'] is None and
            history['steps'][0]['parent']==p['middle'] and history['steps'][0]['force_interval_N'][0]>0,
            'Different original common field or force bracket')
    original_request=registration['producer_request']
    physics=read(original_request)
    contract=branch.nested.signature([original_request[1],registration['producer_entry'][1],physics['added_work']])
    require(contract==proof['contract'],'Different original physical contract')
    if a.resume:
        run_id,attempt,case,_,_=a.resume.split('/')
        manifest=json.loads((a.base/'results/runs'/run_id/('extension-'+attempt+'-'+case)/'run.json').read_bytes())
        require(manifest['script_sha256']==radial.sha(Path(__file__)) and a.request_sha in manifest['job']['args'],
                'Different K81 role for resumed execution')
        branch.bound(branch.restore,__file__=__file__)(a,contract,tmp)
    else:
        recover(a,p,proof,registration,tmp)
    radial.save(a.out/'execution.json',dict(request_sha256=a.request_sha,physical_contract=contract,
        original_request=original_request,role=p['role'],original_readback=p['actual_readback']))
    original=measured.original
    code=inspect.getsource(original.run)
    changes=[
        ('    branch.bound(branch.restore,__file__=__file__)(a,ident,tmp)',
         "    require(ident==original_contract,'Different restored K81 material source')"),
        ('        report[\'shared_middle\']=detail',
         "        require(mid is not None and mid['sha']==measured_middle,'Different negative M11 middle')\n"
         "        report['shared_middle']=detail"),
        ('        for role in names:', '        for role in (selected_role,):'),
        ("            report['status']='incomplete_M11_connected_pair'",
         "            report['status']=report['branches'][selected_role]['status']")]
    for old,new in changes:
        require(code.count(old)==1,'Changed original K81 section continuation')
        code=code.replace(old,new)
    scope=dict(original.run.__globals__,original_contract=contract,measured_middle=p['middle'],selected_role=p['role'])
    exec(compile(code,__file__+'::K81_role','exec'),scope)
    args=copy(a)
    args.request_sha=original_request[1]
    with patch.object(original,'run',scope['run']):
        return measured.run(args,physics,tmp)


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
