"""Read the accepted chronological H060 fixed/free source nodes and their already saved G5 material gradients."""
from hashlib import sha256
import json
from pathlib import Path

import numpy as np

from contact_F15_30deg_fine_4f20805d import check,raw
from contact_source_path_history_4f20805d import encoded
from contact_source_path_inputs_4f20805d import member,raw_arrays
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive


def read_path(q,old,folder):
    run,pack=branch_archive(q,folder)
    fields={}
    with pack as archive:
        def read_json(name):
            return json.loads(member(archive,run,name))
        def object_bytes(name):
            check(Path(name).name==name and len(name.split('.')[0])==64,'Invalid path-object name')
            blob=member(archive,run,'path_objects/'+name)
            check(sha256(blob).hexdigest()==name.split('.')[0],'Changed source path content')
            return blob

        summary=read_json('source_path_summary.json')
        ptr=read_json('source_path_progress.json')
        check(run['outputs']['source_path_summary.json']['sha256']==q['summary_sha256'] and
              run['outputs']['source_path_progress.json']['sha256']==q['pointer_sha256'] and
              run['script_sha256']==q['producer_sha256'] and
              summary['physical_model_sha256']==ptr['physical_model']==q['physical_model']==sha256(encoded(summary['operator'])).hexdigest() and
              summary['plan_sha256']==ptr['request_sha256']==q['source_path_plan_sha256'] and
              summary['source_anchor']==q['natural_frame_anchor'],'Different source path or its historical physical operator')
        op=summary['operator']
        A,W,H0=(old['frame'][k] for k in ('A','W','H0'))
        check(op['physical_A']==raw(A) and op['frozen_W']==raw(W) and
              A.shape==(6,4119) and W.shape==(4119,4113) and H0.shape==(4119,4119) and
              (op['h_mm'],op['K'],op['M'],op['gap'],op['end'],op['contact_grid'],op['kp'])
              ==(.6,24,28,'fixed','free',[96,3072],256.) and
              op['geometry']==old['physics']['geometry'],'Different fixed/free hand or signed displacement chart')
        zero=summary['natural_zero']['actual']
        check(zero['x_sha256']==raw(np.zeros(4119)) and zero['d_sha256']==raw(np.zeros(2)) and
              zero['total_potential_J']==zero['projected_inf']==0 and zero['proper_pose'],'Different natural starting field')
        registers=q['chronological_samples']
        check(registers and [item['index'] for item in registers]==list(range(1,len(registers)+1)),
              'Non-contiguous selected source-path prefix')
        zero_node=ptr['nodes']['0'];previous=json.loads(object_bytes(zero_node['summary']))['endpoint']
        for item in registers:
            i=item['index']
            node=ptr['nodes'][str(i)]
            record=json.loads(object_bytes(node['summary']))
            selected=node['selected']
            entry=ptr['candidates'][str(i)+'/'+selected]
            check(selected==record['selected_seed']==item['selected'] and node['summary']==item['node_summary'] and
                  record['endpoint']=='path_objects/'+item['state'] and record['source_predecessor']==previous and
                  entry['state']==item['state'] and entry['entry']==item['entry'] and entry['completed'] and
                  entry['x_sha256']==item['x_sha256'] and entry['d_sha256']==item['d_sha256'] and
                  entry['index']==record['index']==i and abs(record['theta_deg']-5.*i)<1e-10,
                  'Different actual selected node or predecessor')
            previous=record['endpoint']
            xdata=raw_arrays(archive,run,record['endpoint'])
            x,d=xdata['x'].copy(),xdata['d'].copy()
            final=record['actual'];details=json.loads(object_bytes(entry['entry']))
            check(x.shape==(4119,) and d.shape==(2,) and not np.any(d) and
                  raw(x)==final['x_sha256']==entry['x_sha256'] and raw(d)==final['d_sha256']==entry['d_sha256'] and
                  final==details['actual'] and final['operator_identity']==entry['operator_identity'] and
                  final['proper_pose'] and final['constraint_residual']<1.e-7 and final['projected_inf']<=2.e-5 and
                  final['source_rule']=='g5t512' and record['stationary_on_fine_rule'],'Different physical endpoint or source rule')
            name=ptr['same_field_material']['g5t512'][raw(x)]
            check(name==item['shell_object'],'Different saved material-gradient object')
            gdata=raw_arrays(archive,run,'path_objects/'+name)
            gs=gdata['gradient'].copy();m=json.loads(gdata['metadata'].item())
            check(gs.shape==x.shape and list(gs.shape)==m['shape'] and m['model']==ptr['physical_model'] and
                  m['rule']=='g5t512' and m['x_sha256']==raw(x) and m['gradient_sha256']==raw(gs) and
                  abs(m['energy_N_mm']/1000.-final['shell_J'])<2.e-12,'Different saved material force or energy')
            fields['chronological_'+format(i,'03d')]=dict(index=i,theta_deg=record['theta_deg'],x=x,d=d,
                final=final,shell_gradient=gs,shell_J=final['shell_J'],state=record['endpoint'],
                selected_seed=selected,source_predecessor=record['source_predecessor'],old_physical_model=ptr['physical_model'],
                old_operator_identity=entry['operator_identity'],old_spectrum_class=record.get('selected_spectrum_classification'),
                original_sampled_positive_chain=record.get('sampled_positive_chain_from_declared_anchor'),
                scope='Actual selected F15 source history at this index. Its stationary or spectral status is not transferred to the enlarged space.')
    return fields,op
