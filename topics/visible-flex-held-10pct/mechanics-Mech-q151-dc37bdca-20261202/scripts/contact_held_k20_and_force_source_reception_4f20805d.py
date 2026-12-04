"""Extract the signed loaded field and verify its stored derivatives, without solving another equilibrium."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np


def require(condition,message):
    if not condition:raise ValueError(message)


def digest(value):
    return sha256(value).hexdigest()


def extract(plan,archive,base):
    signed=json.loads(plan.read_bytes())
    a=signed.get('checkpoint',signed.get('parent'))
    rb=(base/a['receipt_path']).read_bytes();run=json.loads(rb)
    require(digest(rb)==a['receipt_sha256'] and run['case']==a['case'] and run['source_sha']==a['source_sha'] and
            run['script_sha256']==a['producer_sha256'] and run['solver_step']==a['producer_solver_step'] and
            str(run['run_id'])==str(a['run']),'Different official run or numerical source')
    with archive.open('rb') as fp:
        from hashlib import file_digest
        require(archive.stat().st_size==a['zip_bytes'] and file_digest(fp,'sha256').hexdigest()==a['zip_sha256'],
                'Different actual hand archive')
    with ZipFile(archive) as z:
        verified={}
        def get(path):
            b=z.read(path);r=run['outputs'][path]
            require(len(b)==r['bytes'] and digest(b)==r['sha256'],'Different archive member '+path)
            verified[path]=r['sha256'];return b
        def arrays(path):
            with np.load(BytesIO(get(path)),allow_pickle=False) as obj:
                out={k:obj[k] for k in obj.files}
            require(all(digest(v.tobytes())==run['outputs'][path]['npy_raw_payload_sha256'][k+'.npy']
                        for k,v in out.items()),'Different raw NPZ '+path)
            return out
        def doc(path):return json.loads(get(path))
        fine_gradient=None
        if 'checkpoint' in signed:
            q=doc('ritz_summary.json');detail=doc('ritz_result.json');p=doc('progress.json');failure=doc('failure_small.json')
            require(q['detailed_sha256']==verified['ritz_result.json'] and detail['last_field']==q['last_field'] and
                    q['last_field']['state_sha256']==p['state_sha256']==a['endpoint_sha256'] and
                    q['target_frame_identity']==a['target_frame_identity'] and p['model_contract']['W_sha256']==q['target_frame_identity']['W_sha256'],
                    'Different physical continuation')
            prefix='';complete=False;data=arrays('latest_accepted_shell_g.npz');gs=data['shell_gradient']
            meta=json.loads(data['metadata'].item());o=p['observed']
            require(gs.shape==(1047,) and digest(gs.tobytes())==meta['raw_sha256']==signed['source_gradient']['raw_sha256'] and
                    meta['operator']==o['operator_identity'] and meta['state_sha256']==p['state_sha256'] and
                    meta['x_sha256']==p['x_sha256'] and meta['d_sha256']==p['d_sha256'] and
                    q['fine_full_allowed']==1043 and o['projected_inf']>2.e-5,'Different unfinished G5 gradient')
            extra=dict(measured_stage=q['stage'],interruption=failure,admissible_dimension=1043,
                       stored_shell_gradient_raw_sha256=meta['raw_sha256'],actual_target_frame=q['target_frame_identity'],
                       previous_state_sha256=p['previous'],terminal_spectrum=None,independent_peak_read=None)
        else:
            root=doc('single_force_progress.json');prefix='fields/h080-fixed-free-10/'
            t=doc(prefix+'terminal.json');s=doc(prefix+'spectrum.json');p=doc(prefix+'progress.json')
            f=doc('frames.json')
            require(root['stage']==t['stage']=='complete' and t['endpoint']==p['file'] and root['final']==t['final']==p['observed']
                    and t['spectrum_sha256']==verified[prefix+'spectrum.json'] and s['owner']==[p['x_sha256'],p['d_sha256'],t['operator']]
                    and s['spectrum']['dimension']==len(s['spectrum']['sorted_eigenvalues'])==633,'Different completed loaded field')
            def v(p,r):
                value=arrays(p+r['path'])['values'];require(list(value.shape)==r['shape'] and digest(value.tobytes())==r['raw_sha256'],'Different coefficient array')
                return value
            g={k:v(prefix,j) for k,j in t['gradient_arrays'].items()};W=v('',f['files']['W_free']);A=v('',f['files']['A_free']);H=v('',f['files']['H0'])
            fine_gradient=float(np.max(abs(W.T@(g['shell_gradient']+g['contact_gradient'])-g['projected_total'])))
            require(W.shape==(639,633) and A.shape==(6,639) and H.shape==(639,639) and
                    fine_gradient<2e-8 and np.array_equal(g['fixed_gap_travel'],np.zeros(2)),'Different projected physical gradient')
            o=t['final'];complete=True
            extra=dict(measured_stage=t['stage'],admissible_dimension=633,terminal_spectrum=t['spectrum_head'],
                       source_axes=t['source_axes'],independent_peak_read=t['face'],fingers=t['hand']['fingers'],
                       projected_reconstruction_inf=fine_gradient)
        data=arrays(prefix+p['file']);x,d=data['x'],data['d'];md=json.loads(data['metadata'].item())
        require(p['state_sha256']==verified[prefix+p['file']] and digest(x.tobytes())==p['x_sha256']==md['x_sha256']==a['x_sha256']
                and digest(d.tobytes())==p['d_sha256']==md['d_sha256']==a['d_sha256'] and
                np.array_equal(d,o['finger_travel_mm']) and md['observed']==o and md['model_contract']==p['model_contract'],
                'Different numerical field, finger displacements or source owner')
    return dict(schema='q151-signed-held-terminal-measurements-v1',run={k:a[k] for k in
             ('run','case','source_sha','job_id','artifact_id','zip_bytes','zip_sha256','receipt_path','receipt_sha256','producer_sha256')},
        archive_members=verified,rule=p['rule'],endpoint=p['file'],state_sha256=p['state_sha256'],x_sha256=p['x_sha256'],
        d_sha256=p['d_sha256'],complete_within_original_space=complete,observed=o,**extra)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--plan',required=True,type=Path);cli.add_argument('--archive',required=True,type=Path)
    cli.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    cli.add_argument('--out',required=True,type=Path);args=cli.parse_args()
    result=extract(args.plan,args.archive,args.base)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,indent=2,ensure_ascii=False,allow_nan=False)+'\n')
