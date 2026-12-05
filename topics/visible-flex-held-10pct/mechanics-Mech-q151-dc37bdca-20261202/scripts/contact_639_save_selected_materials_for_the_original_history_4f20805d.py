"""Retain the selected material search block and independently requested gradient reads."""
from hashlib import sha256
import json
import os
from unittest.mock import patch

import numpy as np


def keep_selected_matrix(stack, out):
    from contact_639_chronological_chord_and_halfturn_4f20805d import ChronologicalSearch
    from contact_F15_30deg_fine_4f20805d import check, raw
    from contact_previous_G5_early_trial_and_independent_material_4f20805d import install as early

    early(stack,out)
    advance=ChronologicalSearch.advance
    path=out/'selected_previous_G5_material.npz'

    def measured(search,control,predictor,fine,previous,native,theta_deg,index,*args,**kwargs):
        parent=previous[2]
        if search.matrix is None and path.is_file() and index>=2:
            with np.load(path,allow_pickle=False) as f:
                encoded=f['metadata'].item()
                check(sha256(encoded.encode()).hexdigest()==f['metadata_sha256'].item(),
                      'Changed previous G5 source header')
                meta=json.loads(encoded)
                record=meta['original_selector']
                same=(record['index']==index-1 and
                      record['terminal_x']==raw(previous[0]) and record['terminal_d']==raw(previous[1]) and
                      record['control']==parent['operator_identity'] and meta['terminal_endpoint']==parent['endpoint'])
                if same:
                    matrix=f['matrix'].copy()
                    check(record['source_rule']==fine.name=='g5t512' and
                          record['owner']==meta['material_owner'] and
                          meta['W']==raw(control.W) and meta['A']==raw(control.A) and
                          matrix.shape==(control.W.shape[1],)*2 and np.isfinite(matrix).all() and
                          raw(matrix)==record['matrix_raw_sha256'],'Changed adjacent G5 material block or physical space')
                    matrix.setflags(write=False)
                    search.matrix=(record,matrix)
        # The original selector still filters ordinary controls, current owner, true preceding
        # endpoint, direction of travel, contact-opening change and prior negative modes.
        result=advance(search,control,predictor,fine,previous,native,theta_deg,index,*args,**kwargs)
        selected=search.matrix
        if selected is not None:
            rec,matrix=selected
            if rec['source_rule']==fine.name:
                x,d,row=result
                check(row['stationary_on_fine_rule'] and row['selected_seed']=='source_predecessor' and
                      (rec['terminal_x'],rec['terminal_d'],rec['index'],rec['control'])==
                      (raw(x),raw(d),index,row['operator_identity']) and
                      rec['matrix_raw_sha256']==raw(matrix),'Different selected terminal G5 material direction')
                finish=kwargs.get('finish')
                history=getattr(finish,'__self__',None)
                if history is None:
                    return result
                terminal=history.doc['candidates'].get(str(index)+'/'+row['selected_seed'])
                if (not terminal or not terminal['completed'] or
                    (terminal['x_sha256'],terminal['d_sha256'])!=(raw(x),raw(d))):
                    return result
                meta=dict(original_selector=rec,material_owner=rec['owner'],terminal_endpoint='path_objects/'+terminal['state'],
                          W=raw(control.W),A=raw(control.A))
                encoded=json.dumps(meta,sort_keys=True,separators=(',',':'),allow_nan=False)
                tmp=path.with_suffix('.partial')
                try:
                    with tmp.open('wb') as sink:
                        np.savez(sink,metadata=encoded,metadata_sha256=sha256(encoded.encode()).hexdigest(),matrix=matrix)
                    os.replace(tmp,path)
                except OSError as err:
                    tmp.unlink(missing_ok=True)
                    print('Optional G5 search block could not be stored: '+str(err),flush=True)
        return result
    stack.enter_context(patch.object(ChronologicalSearch,'advance',measured))


def independent_reads(read,history,identity,model,p):
    from contact_previous_G5_early_trial_and_independent_material_4f20805d import record_independent_calls
    from contact_F15_30deg_fine_4f20805d import check
    material=dict(original_source=model['original_source'],native_seed=model['native_seed_source'],
                  natural_metric=model['H0'],chart=model['chart_source'])
    check(identity==sha256(json.dumps(history.model,sort_keys=True).encode()).hexdigest() and
          history.model==model and model['shape_dimension']==639,'Different independent material owner')
    return record_independent_calls(read,history,identity,
        dict(chart_source=model['chart_source'],material_capture=material),p.h)
