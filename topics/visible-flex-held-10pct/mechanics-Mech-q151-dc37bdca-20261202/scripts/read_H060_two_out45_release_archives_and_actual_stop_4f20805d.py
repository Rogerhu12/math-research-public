"""Read both actual H060 releases and the original stopping evidence from the 45-degree parent."""
import argparse
from copy import copy
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
from unittest.mock import patch
from zipfile import ZipFile
import numpy as np

import read_H060_actual45_original_one_hand_release_4f20805d as reader
from contact_source_path_history_4f20805d import encoded

def main(a):
    reader.require(reader.digest(a.plan.read_bytes())==a.plan_sha256,'Changed actual two-hand archive registration')
    p=json.loads(a.plan.read_bytes())
    reader.require(reader.digest(Path(reader.__file__).read_bytes())==p['reader'] and
                   set(p['cases'])=={'waist','polar'},'Different original release reader or roster')
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    pair={}
    for kind in ('waist','polar'):
        single=p['cases'][kind]
        verify=reader.require
        spec=single['archive']
        verify(single['hand']==kind and single['original_request']==p['cases']['waist']['original_request'],
               'Different held branch for the two hands')
        args=copy(a);args.out=a.out/kind
        args.out.mkdir(parents=True,exist_ok=True)
        original=reader.archive_download
        dest=a.grid_dir/('release-'+str(spec['archive_id'])+'.zip')
        original(spec,dest)
        args.plan=a.grid_dir/('source_'+kind+'.json')
        args.plan.write_bytes(encoded(single))
        args.plan_sha256=reader.digest(args.plan.read_bytes())
        with ZipFile(dest) as z:
            names=z.namelist()
            verify(len(names)==len(set(names)),'Duplicate original release member')
            root='release_source/009-'+kind+'/'
            failure=[]
            for name in names:
                if '/' not in name and name.startswith('failure') and name.endswith('.json'):
                    b=z.read(name);error=json.loads(b)
                    failure.append(dict(member=name,bytes=len(b),sha256=reader.digest(b),details=error))
            info=dict(archive=spec,hand=kind,actual_failures=failure,parent_replay_present='release_parent_replay.json' in names,
                      progress_present=root+'progress.json' in names,contact_column_groups=[],original_quadrature_integrals=0)
            if info['progress_present']:
                raw_progress=z.read(root+'progress.json')
                state=json.loads(raw_progress)
                info.update(stage=state['stage'],complete=bool(state.get('complete')),
                            numerical_progress_sha256=reader.digest(raw_progress))
                n=4125 if kind=='waist' else 4131
                groups={}
                for name in sorted(v for v in names if v.startswith(root+'matrix_columns/') and v.endswith('.npz')):
                    part=Path(name).name
                    m=re.fullmatch(r'([0-9a-f]{64})-(0x[0-9a-f.]+p[+-][0-9]+)-([0-9]+)[.]npz',part)
                    verify(m is not None,'Invalid physical tangent column name')
                    prefix,t,first=m.group(1),float.fromhex(m.group(2)),int(m.group(3))
                    width=min(32,n-first)
                    verify(t>0 and 0<=first<n and first%32==0,'Different physical tangent column bounds')
                    raw_member=z.read(name)
                    with np.load(BytesIO(raw_member),allow_pickle=False) as f:
                        v=f['values'];recorded=f['raw_sha256'].item()
                        verify(v.shape==(n,width) and np.isfinite(v).all() and reader.raw(v)==recorded and
                               f['prefix'].item()==prefix and int(f['first'])==first,'Different contact derivative payload')
                    matched=[]
                    for label,attempt in state['attempts'].items():
                        for step in (t,2*t):
                            head=dict(operator=state['origin']['operator'],x=attempt['x_sha256'],
                                      extra=attempt['extra_sha256'],step=step,source='g5t512')
                            if sha256(encoded(head)).hexdigest()==prefix:
                                matched.append(dict(label=label,full_step=step))
                    group=groups.setdefault((prefix,t),dict(prefix=prefix,stored_step=t,current_attempts=matched,blocks=[]))
                    group['blocks'].append(dict(first=first,count=width,sha256=reader.digest(raw_member),raw_gradient_columns=recorded))
                for k,g in groups.items():
                    blocks=g.pop('blocks')
                    mini=dict(prefix=g['prefix'],stored_step=g['stored_step'],current_attempts=g['current_attempts'],
                       first_columns=[v['first'] for v in blocks],completed_columns=sum(v['count'] for v in blocks),
                       number_of_columns=n,members_digest=sha256(encoded(blocks)).hexdigest())
                    info['contact_column_groups'].append(mini)
            reader.save(args.out/'original_stopping_evidence.json',info)
        if info['parent_replay_present'] and info['progress_present']:
            def already_verified(actual,target):
                verify(actual==spec and target==dest and target.is_file(),'Different previously verified numerical ZIP')
            with patch.object(reader,'archive_download',already_verified):
                reader.main(args)
            result=json.loads((args.out/'actual_H060_one_hand_release_at_45.json').read_bytes())
            info['actual_parent']=result['actual_parent'];info['chosen']=result.get('chosen')
            info['attempts']={k:dict(x=v['x'],extra=v['extra'],projected_inf=v['gradient_inf'],
                final='observed' in v,spectrum=v.get('spectrum',{}).get('classification')) for k,v in result['attempts'].items()}
            info['selected_measurement']={k:result.get('observed',{}).get(k) for k in
                ('amplitude_ratio','projected_C_mm','projected_S_mm','total_potential_J','projected_inf','finger_N')}
            info['spectrum']=result.get('spectrum')
        pair[kind]=info
        reader.save(a.out/'actual_out45_two_release_status.json',pair)
        small={k:v for k,v in info.items() if k not in ('contact_column_groups','actual_failures','actual_parent')}
        small['failures']=[(v['member'],v['details'].get('type'),v['details'].get('message')) for v in failure]
        small['column_coverage']=[(v['stored_step'],v['completed_columns'],v['number_of_columns']) for v in info['contact_column_groups']]
        print('MEASURED_OUT45_RELEASE '+json.dumps(small,separators=(',',':')),flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for n in ('plan','out','grid-dir'):parser.add_argument('--'+n,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    main(parser.parse_args())
