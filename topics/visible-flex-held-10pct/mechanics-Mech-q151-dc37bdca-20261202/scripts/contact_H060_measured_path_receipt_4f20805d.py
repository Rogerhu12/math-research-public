"""Register a held source history from its signed workflow ZIP, including a newer unfinished candidate."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np

B = Path(__file__).resolve().parent.parent
ORIGINAL = 'contact_H060_phase_event_history_4f20805d.py'
NEXT = 'contact_H060_first_cycle_from_measured_candidate_4f20805d.py'
CHORD = 'contact_H060_measured_chronological_chord_4f20805d.py'


def check(test, reason):
    if not test:
        raise ValueError(reason)


def file_sha(path):
    from hashlib import file_digest
    with path.open('rb') as stream:
        return file_digest(stream,'sha256').hexdigest()


def raw(array):
    return sha256(np.ascontiguousarray(array).tobytes()).hexdigest()


def encoded(obj):
    return (json.dumps(obj,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()


def inspect_history(manifest, archive, registered, previous_driver, assets):
    run = json.loads(manifest.read_bytes())
    check(file_sha(manifest)==registered['receipt_sha256'] and file_sha(archive)==registered['zip_sha256']
          and archive.stat().st_size==registered['zip_bytes'], 'Different published manifest or archive')
    check(str(run['run_id'])==str(registered['run']) and run['source_sha']==registered['source_sha']
          and run['case']==registered['case'] and run['script_sha256']==previous_driver,
          'Different physical path producer')
    plan_sha=run['job']['args'][run['job']['args'].index('--plan-sha256')+1]
    with ZipFile(archive) as pack:
        def member(key):
            data=pack.read(key)
            item=run['outputs'][key]
            check(len(data)==item['bytes'] and sha256(data).hexdigest()==item['sha256'],'Changed signed member '+key)
            return data
        def stored(name):
            check(name and Path(name).name==name and len(name.split('.')[0])==64,'Invalid physical path object')
            path='path_objects/'+name
            # Some production manifests mirror only small files. The signed pointer and
            # complete ZIP still authenticate every content-addressed physical object.
            data=member(path) if path in run['outputs'] else pack.read(path)
            check(sha256(data).hexdigest()==name.split('.')[0],'Content address differs from the measured archive')
            return data
        ptr=json.loads(member('source_path_progress.json'));model=ptr['physical_model']
        check(ptr['request_sha256']==plan_sha,'Different physical-plan pointer')
        numbers=sorted(map(int,ptr['nodes']))
        check(len(numbers)>=2 and numbers==list(range(len(numbers))),'Incomplete natural-zero to five-degree source lineage')
        rows=[];candidates={}
        for role,meta in ptr['candidates'].items():
            with np.load(BytesIO(stored(meta['state'])),allow_pickle=False) as file:
                x,d=file['x'],file['d']
                check(x.shape==(4131,) and d.shape==(2,) and not np.any(d) and
                      raw(x)==meta['x_sha256'] and raw(d)==meta['d_sha256'],'Different actual shell or fixed-finger state')
            row=dict(state=meta['state'],x=meta['x_sha256'],d=meta['d_sha256'],rule=meta['rule'],
                     operator=meta['operator_identity'],complete=meta['completed'],shell_material={})
            for label,bank in ptr.get('same_field_material',{}).items():
                if row['x'] not in bank:
                    continue
                name=bank[row['x']]
                with np.load(BytesIO(stored(name)),allow_pickle=False) as mat:
                    hdr=json.loads(mat['metadata'].item());g=mat['gradient']
                    check(hdr['model']==model and hdr['rule']==label and hdr['x_sha256']==row['x']
                          and raw(g)==hdr['gradient_sha256'] and g.shape==(4131,), 'Different signed material field')
                    row['shell_material'][label]=dict(object=name,g=hdr['gradient_sha256'],shell_J=hdr['energy_N_mm']/1000.)
            if meta['completed']:
                entry=json.loads(stored(meta['entry']))
                check(entry['actual']['x_sha256']==row['x'] and entry['actual']['d_sha256']==row['d'] and
                      entry['actual']['operator_identity']==row['operator'],'Different completed candidate owner')
                row['full_projected_inf']=entry['actual']['projected_inf']
            candidates[role]=row
        for index in numbers:
            item=ptr['nodes'][str(index)];tiny=json.loads(stored(item['summary']));detail=json.loads(stored(item['detail']))
            cand=candidates[str(index)+'/'+item['selected']];obs=tiny['actual'];ep=tiny['endpoint']
            check(tiny['index']==detail['index']==index and tiny['actual']==detail['actual']
                  and tiny['detailed_sha256']==item['detail'].split('.')[0] and tiny['selected_seed']==item['selected']
                  and cand['complete'] and ep=='path_objects/'+cand['state'] and obs['x_sha256']==cand['x']
                  and (index==0 or tiny['source_predecessor']==rows[-1]['endpoint']),
                  'Wrong stored temporal edge, disposition or endpoint')
            rows.append(dict(index=index,theta_deg=tiny['theta_deg'],endpoint=ep,
                       parent_endpoint=tiny['source_predecessor'],selected=item['selected'],
                       operator=cand['operator'],x=cand['x'],residual=obs['projected_inf'],
                       stability=tiny.get('selected_spectrum_classification'),Um_J=obs['membrane_J'],Ub_J=obs['bending_J'],
                       total_J=obs['total_potential_J'],open_N=obs['finger_N'],upper_Nm=obs['upper_drive_torque_Nm'],
                       lower_Nm=obs['lower_drive_torque_Nm'],rho=obs['amplitude_ratio']))
        next_index=numbers[-1]+1
        pending={k:v for k,v in candidates.items() if int(k.split('/')[0])>=next_index}
        out=dict(**registered,pointer_sha256=run['outputs']['source_path_progress.json']['sha256'],
                 physical_model=model,physical_plan_sha256=plan_sha,previous_driver_sha256=previous_driver,
                 completed_node_objects_sha256=sha256(encoded(ptr['nodes'])).hexdigest(),
                 candidate_objects_sha256=sha256(encoded(ptr['candidates'])).hexdigest(),
                 last_completed_index=numbers[-1],successor_implementations=assets)
        receipt=dict(source=registered,received_completed=rows,retained_later_candidates=pending,
             last_complete_index=numbers[-1],original_pointer_sha256=out['pointer_sha256'],
             source_read_count={k:len(v) for k,v in ptr.get('same_field_material',{}).items()},
             physical_model=model,new_source_integrations=0)
    return out,receipt


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--registration',required=True,type=Path)
    ap.add_argument('--manifest',required=True,type=Path)
    ap.add_argument('--zip',required=True,type=Path)
    ap.add_argument('--successor',required=True,type=Path)
    ap.add_argument('--receipt',required=True,type=Path)
    args=ap.parse_args()
    r=json.loads(args.registration.read_bytes());model=Path(r['previous_driver'])
    check(model.name==str(model) and str(model) in (ORIGINAL,NEXT),'Unknown source path code')
    assets={n:file_sha(B/'scripts'/n) for n in (NEXT,CHORD)}
    out,receipt=inspect_history(args.manifest,args.zip,r,file_sha(B/'scripts'/model),assets)
    args.successor.write_bytes(encoded(out));args.receipt.write_bytes(encoded(receipt))


if __name__=='__main__':
    main()
