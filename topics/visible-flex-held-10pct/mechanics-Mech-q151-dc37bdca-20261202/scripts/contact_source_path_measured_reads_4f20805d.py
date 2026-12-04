"""Read signed source-path extrema and finger indentation on independent material grids, sharing geometry across candidates."""
import numpy as np

from contact_F15_30deg_fine_4f20805d import check,raw
from contact_source_path_history_4f20805d import encoded,put


def audit(history,indices,sh,ex,cp,control_at,rows,probe,guard,batch=4,*,face_grid=(48,512),known=None):
    from contact_source_face_axes_4f20805d import peak_batch
    from contact_multiple_source_tiles_4f20805d import evaluate_many
    known=known or {}
    from contact_source_predict_correct_4f20805d import source_comparison
    fields=history.doc.setdefault('physical_field_reads',{})
    pending=[]
    for i in indices:
        if str(i) not in history.doc['nodes']:continue
        for name,(x,d,m) in history.candidates(i).items():
            if not m['completed']:continue
            entry=m['entry'];ob=entry['actual']
            control=control_at(rows[i]['theta_deg'])
            if not control.allowed(ob):continue
            key=control.operator_identity+'-'+raw(x)+'-'+raw(d)
            if key in fields:continue
            if key in known:
                record=dict(known[key],index=i,candidate=name,operator_identity=control.operator_identity)
                fields[key]=history.obj(encoded(record),'.json')
                put(history.out/('source_faces_'+str(i).zfill(3)+'_'+name+'.json'),encoded(record));history.flush()
                continue
            if any(item[0]==key for item in pending):continue
            pending.append((key,i,name,x,d,entry,control))
    for first in range(0,len(pending),batch):
        chunk=pending[first:first+batch];states=[];fingers=[]
        for _,i,_,x,d,_,ctrl in chunk:
            guard();_,_,_,_,st=cp.value(x,ctrl.theta,d,ctrl.p.penalty)
            fit=ex.iso.evaluate(x,ctrl.theta,st)
            fingers.append(dict(fingers=st['fingers'],fit=fit))
            states.append(('loaded',i,{'fingers':st['fingers']},x,d))
        faces=peak_batch(sh,states,*face_grid,guard)
        # Different pad controls can share one immutable shell field in each source quadrature.
        # All final candidate gradients still use their own hand pose, finger travel and complete W.
        shell_states={raw(x):x for _,_,_,x,_,_,_ in chunk}
        by_field={key:{} for key,_,_,_,_,_,_ in chunk}
        for label in ('radial_probe','angular_probe'):
            other=probe(label)
            try:
                obtained,share=evaluate_many(other.stream,shell_states,dict(operator_family=history.model,rule=other.name))
                for key,_,_,x,d,entry,ctrl in chunk:
                    u,g,material=obtained[raw(x)]
                    other.bind_signed(x,u,g,material)
                    _,gradient,obs=ctrl.read(other,x,d)
                    quantities=source_comparison(obs,entry['actual'])
                    for k in ('contact_J','finger_J','C_over_C0','amplitude_ratio','drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm'):
                        co,fi=obs[k],entry['actual'][k]
                        quantities['items'][k]=dict(coarse=co,fine=fi,absolute_difference=abs(co-fi),relative_to_fine=abs(co-fi)/abs(fi) if fi else None)
                    for j in range(2):
                        for sensor in ('finger_N','finger_travel_mm'):
                            co,fi=obs[sensor][j],entry['actual'][sensor][j]
                            quantities['items'][sensor+'_'+str(j)]=dict(coarse=co,fine=fi,absolute_difference=abs(co-fi),relative_to_fine=abs(co-fi)/abs(fi) if fi else None)
                    quantities['above_two_percent']=[k for k,v in quantities['items'].items() if v['relative_to_fine'] is not None and v['relative_to_fine']>.02]
                    quantities['zero_fine_denominator']=[k for k,v in quantities['items'].items() if v['relative_to_fine'] is None]
                    by_field[key][label]=dict(rule=other.name,projected_inf=obs['projected_inf'],stationary=ctrl.allowed(obs),
                          complete_gradient_dimension=len(gradient),quantities=quantities,shared_material_fields=len(shell_states),
                          actual_geometry_tiles=share['new_geometry_tiles'])
            finally:other.stream.close()
        for j,(key,i,name,x,d,entry,ctrl) in enumerate(chunk):
            actual=entry['actual'];trace=entry.get('trace',{})
            result=dict(index=i,candidate=name,x_sha256=raw(x),d_sha256=raw(d),operator_identity=ctrl.operator_identity,
                mixed_source_same_field=trace.get('mixed_same_final_field'),separate_source_axes=by_field[key],
                source_check='Both independent source rules queried at this actual measured state.',
                physical_fingers=fingers[j],source_equilibrium=actual,**faces[j])
            obj=history.obj(encoded(result),'.json')
            fields[key]=obj
            put(history.out/('source_faces_'+str(i).zfill(3)+'_'+name+'.json'),encoded(result))
            history.flush()
    return len(fields)
