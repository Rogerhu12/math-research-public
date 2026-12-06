"""Continue either measured 90-degree M13 trace from the original negative interior."""
import inspect
import json
from copy import copy
from pathlib import Path
from zipfile import ZipFile

import fold_a90_M13_connected_pair_from_measured_added_work_4f20805d as original
import read_a90_original_M13_connected_pair_and_source_cursors_4f20805d as reader

radial, branch, require = original.radial, original.branch, original.require


def recover(a, plan, proof, registration, temp):
    names = ['same_middle_M13']
    if plan['role'] == 'minimum':
        names.extend(['minimum-M13-01', 'minimum-M13-02', 'minimum-M13-03'])
    archive = temp/'actual-connected-M13.zip'
    reader.original.archive_download(registration,archive)
    restored = {}
    with ZipFile(archive) as z:
        require(len(z.namelist()) == len(set(z.namelist())), 'Repeated archived material source')
        def put(member, digest):
            if member not in restored:
                original.data.extract(z,a.out,member,digest)
                restored[member] = digest
            require(restored[member]==digest,'Different identities for the same source member')
            return a.out/member
        for name in names:
            spec = plan['nodes'][name]
            binding = proof['source_records'][name]
            require(spec[0].endswith('/'+binding['member']) and spec[1]==binding['sha256'],
                    'Different original M13 material node')
            node = reader.read_registered(spec)
            prefix = ('points',name)
            for member, entry in node['source_cursors'].items():
                parts=Path(member).parts
                require(parts[:2]==prefix and parts[2] in ('G3','G5') and
                        parts[3:]==('states','blocks','full_section','index.json'),'Different source directory')
                q=json.loads(put(member,entry['sha256']).read_bytes())
                total=328 if parts[2]=='G3' else 556
                expected=226 if name=='minimum-M13-03' else total
                require(q['phase']=='full_section' and q['completed']==entry['completed']==expected and
                        q['total']==entry['total']==total and q['contract_sha256']==entry['contract'],
                        'Different saved M13 source cursor')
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
                        m['profile_contract']==proof['contract'] and (m['K'],m['M'],m['angle_deg'],m['h_mm'])==(65,13,90,.00218)
                        and str(Path(pointer).parent/m['checkpoint_file'])==record['member'],
                        'Different actual field, source or predecessor')
                put(record['member'],record['checkpoint_sha256'])
    archive.unlink()
    radial.save(a.out/'original_M13_material_recovery.json',dict(role=plan['role'],
        contract=proof['contract'],source=registration['archive_sha256'],nodes=names,
        member_count=len(restored),member_digest=branch.nested.signature(restored)))


def run(a,p,tmp):
    registration=reader.read_registered(p['parent_archive'])
    proof=reader.read_registered(p['actual_readback'])
    require(radial.sha(Path(reader.__file__))==p['reader_sha256'] and
            radial.sha(Path(original.__file__))==registration['producer_entry'][1] and
            registration['archive_sha256']==proof['archive_sha256'] and
            proof['accepted_pair'] is None and proof['incomplete']['status']=='time_budget' and
            proof['interior'][-1]['G5_state']==p['middle'] and proof['interior'][-1]['force_sign']==-1 and
            proof['branches']['minimum']['root'] is None and len(proof['branches']['minimum']['steps'])==2 and
            all(step['accepted'] for step in proof['branches']['minimum']['steps']) and
            p['role'] in ('minimum','saddle'),'Different trajectory or resumed branch')
    parent=reader.read_registered(registration['producer_request'])
    expected=branch.nested.signature([registration['producer_request'][1],registration['producer_entry'][1],
                                      parent['work_receipt']])
    require(expected==proof['contract'],'Different physical identity')
    if a.resume:
        run_id,attempt,case,_,_=a.resume.split('/')
        mf=json.loads((a.base/'results/runs'/run_id/('extension-'+attempt+'-'+case)/'run.json').read_bytes())
        require(mf['script_sha256']==radial.sha(Path(__file__)) and a.request_sha in mf['job']['args'],
                'Different resumed M13 role')
        branch.bound(branch.restore,__file__=__file__)(a,expected,tmp)
    else:
        recover(a,p,proof,registration,tmp)
    radial.save(a.out/'execution.json',dict(request_sha256=a.request_sha,physical_contract=expected,
        original_request=registration['producer_request'],role=p['role'],original_readback=p['actual_readback']))
    # Preserve the previous numerical contract and its exact point-folder layout.
    # The original fixed-section solver returns each solved checkpoint before any material integration.
    body=inspect.getsource(original.run)
    changes=[
        ('    branch.bound(branch.restore,__file__=__file__)(a,ident,tmp)',
         "    require(ident==actual_contract,'Different original numerical contract')"),
        ('        for role in names:', '        for role in (selected_role,):'),
        ("            report['status']='incomplete_M13_connected_pair'",
         "            report['status']=report['branches'][selected_role]['status']"),
        ("        report['shared_middle']=detail",
         "        require(mid is not None and mid['sha']==actual_middle,'Different restored negative interior')\n"
         "        report['shared_middle']=detail")]
    for old,new in changes:
        require(body.count(old)==1,'Changed M13 connected-branch interface')
        body=body.replace(old,new)
    scope=dict(original.run.__globals__,actual_contract=expected,actual_middle=p['middle'],selected_role=p['role'])
    exec(compile(body,original.__file__+'::measured_role','exec'),scope)
    args=copy(a)
    args.request_sha=registration['producer_request'][1]
    return scope['run'](args,parent,tmp)


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
