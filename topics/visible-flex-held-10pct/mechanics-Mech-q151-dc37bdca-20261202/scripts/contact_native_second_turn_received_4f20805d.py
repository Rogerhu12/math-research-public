"""Validate and summarize genuine complete second-turn transitions for an explicitly registered grip."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from zipfile import ZipFile
from contact_H060_source2048_H080_sync_pad_H020_second_turn_4f20805d import check,read,sha


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--plan',type=Path,required=True);ap.add_argument('--archives',type=Path,required=True);ap.add_argument('--out',type=Path,required=True)
    a=ap.parse_args();base=Path(__file__).resolve().parents[1];reg=json.loads(a.plan.read_bytes())
    check(sha(Path(read.__code__.co_filename).read_bytes())==reg['reader_sha256'],'Different full-transition reader')
    plan=dict(project_directory=str(base),archive_directory=str(a.archives),sources=reg['sources'])
    result={}
    for k,source in reg['sources'].items():
        item=read(plan,k);end=source['fixture']
        parent=item['original_first_turn_zip']
        with ZipFile(a.archives/(str(parent['artifact_id'])+'.zip')) as pack:
            first_data=pack.read('cycle.json')
        r0=json.loads((base/parent['receipt_path']).read_bytes())
        check(sha(first_data)==r0['outputs']['cycle.json']['sha256'],'Different signed native first cycle')
        model=json.loads(first_data)['parameters']
        check(end==f"h020-{model['gap']}-{model['end']}" and model['h']==.2,'Different held configuration')
        item['grip']=dict(h_mm=model['h'],gap=model['gap'],end=model['end'],finger_stiffness_N_mm=(
            model['finger_stiffness'] if model['gap']=='compliant' else None),Ritz_K=model['K'],Fourier_M=model['M'])
        if model['gap']=='fixed':
            check(all(v==0 for v in item['terminal_shape_and_contact']['finger_travel_difference_mm']),
                  'Different fixed-gap terminal relative travel')
        item['scope']='Measured second turn in the original native shell, contact and source discretization for this exact grip. Source accuracy, richer shape directions and time-dependent cyclic response remain separate.'
        result[k]=item
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(result,indent=2,sort_keys=True,allow_nan=False)+'\n',encoding='utf-8')


if __name__=='__main__':main()
