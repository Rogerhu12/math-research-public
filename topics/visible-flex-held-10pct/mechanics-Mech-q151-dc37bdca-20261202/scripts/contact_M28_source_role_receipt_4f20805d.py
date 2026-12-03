"""Reproduce the source-identity check using the received native cycle, angle run and measured M28 pointer."""
import argparse
import json
from pathlib import Path

from contact_F15_30deg_fine_4f20805d import BASE,check,digest
from contact_F15_outgoing30_M28_pad_terminal_4f20805d import ANGLE_ROOT,old_model,source_roles


def receive(base, params):
    p=json.loads(params.read_bytes())
    original,q=p['original'],p['anchor']
    def path(of,name):
        return base/Path(of['receipt_path']).parent/'output'/name
    native_path=path(original,'cycle.json')
    pointer_path=path(q,'progress.json')
    official=json.loads((base/q['receipt_path']).read_bytes())
    check(digest(base/q['receipt_path'])==q['receipt_sha256']
          and digest(pointer_path)==official['outputs']['progress.json']['sha256'],'Different measured M28 pointer')
    local=json.loads((base/ANGLE_ROOT/'angle_path_run.json').read_bytes())
    check(digest(native_path)==local['cycle_sha256'],'Different original native cycle')
    pointer=json.loads(pointer_path.read_bytes())
    physical=old_model(pointer['model_contract'],q['kind'],q['theta_deg'],(48,1536,128))
    native=json.loads(native_path.read_bytes())['model_source_sha256']
    check(pointer['x_sha256']==q['x_sha256'] and pointer['d_sha256']==q['d_sha256'],'Different original M28 field')
    producer=physical['model']
    roles=source_roles(producer,native,{'source':original},base)
    negatives=[]
    for key in sorted(producer):
        changed=dict(producer)
        changed[key]='0'*64
        try:source_roles(changed,native,{'source':original},base)
        except ValueError:negatives.append(key)
    check(len(negatives)==8,'An altered producer file was accepted')
    missing=dict(native)
    del missing['ritz_tangent.py']
    try:source_roles(producer,missing,{'source':original},base)
    except ValueError:pass
    else:raise ValueError('A missing coefficient was accepted')
    failure_dir=base/'results/runs/47213375578/extension-1-contact-H060-fixed-free-30-K24-M28-finer-pads'
    failed=json.loads((failure_dir/'run.json').read_bytes());error=failure_dir/'output/failure.json'
    check(failed['source_sha']=='7c4c1360fe5800b57f072cd615f4410c2ccdc658' and
          digest(error)==failed['outputs']['failure.json']['sha256'] and
          json.loads(error.read_bytes())['message']=='Underlying shell implementation differs from source','Different failed attempt')
    return dict(schema='q151-held-M28-source-role-authentication-replay-v1',role_validation=roles,
        native_source=dict(run=original['run'],receipt_sha256=original['receipt_sha256'],member='cycle.json',
                           bytes=native_path.stat().st_size,sha256=digest(native_path)),
        M28_parent=dict(run=q['run'],source=q['source_sha'],member='progress.json',sha256=digest(pointer_path),
                        bytes=pointer_path.stat().st_size,x_sha256=pointer['x_sha256'],producer=q['producer_sha256']),
        failed_attempt=dict(run=failed['run_id'],source=failed['source_sha'],artifact=15778626218,zip_bytes=631,
            zip_sha256='06213c0149395264d96cc692cf8c8c65e5e3262da0b346706c65b08cdef1f251',
            failure_sha256=digest(error),old_model_match=producer==native,fine_pad_evaluations=0),
        actual_comparison=dict(shared_keys_equal=all(producer[k]==v for k,v in native.items()),
            producer_only=sorted(set(producer)-set(native)),native_only=sorted(set(native)-set(producer)),
            rejected_each_one_hash_perturbation=negatives,rejected_one_missing_coordinate_module=True),
        source_check_sha256=p['loader_sha256'],reception_script_sha256=digest(__file__),
        scope='Source-identity replay. The finer-pad equilibrium comparison is pending.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--records',type=Path,default=BASE)
    parser.add_argument('--plan',type=Path,default=BASE/'parameters/contact_H060_fixed_free_out30_M28_source_roles_finer_pad_4f20805d.json')
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    args.out.write_text(json.dumps(receive(args.records,args.plan),indent=2,allow_nan=False)+'\n')
