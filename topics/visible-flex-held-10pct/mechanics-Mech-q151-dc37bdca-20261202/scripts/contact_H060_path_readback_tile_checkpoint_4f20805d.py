"""Persist independent axis and surface readbacks as soon as a block of measured held states is available."""
from hashlib import sha256
import json
from pathlib import Path
from zipfile import ZipFile
import numpy as np
from contact_F15_30deg_fine_4f20805d import check,raw
from contact_source_path_history_4f20805d import encoded,put
from contact_source_predict_correct_4f20805d import source_comparison


def recover_reads(history,grid,registration):
    if registration is None:return
    pack=grid/'source-path-restart'/(str(registration['artifact_id'])+'.zip')
    # The history loader has verified the full ZIP and signed progress pointer before this call.
    names={member for stage in history.doc.get('partial_measured_field_reads',{}).values() for member in stage.values()}
    if not names:return
    with ZipFile(pack) as archive:
        for name in names:
            check(Path(name).name==name and len(name.split('.')[0])==64,'Invalid partial readback member')
            data=archive.read('path_objects/'+name)
            check(sha256(data).hexdigest()==name.split('.')[0],'Different registered readback stage')
            put(history.dir/name,data)


def sample(history,indices,sh,ex,cp,control_at,rows,probe,guard):
    from contact_source_face_axes_4f20805d import peak_batch
    from contact_multiple_source_tiles_4f20805d import evaluate_many
    final=history.doc.setdefault('physical_field_reads',{})
    partial=history.doc.setdefault('partial_measured_field_reads',{})
    cases={}
    for i in indices:
        if str(i) not in history.doc['nodes']:continue
        for name,(x,d,meta) in history.candidates(i).items():
            if not meta['completed']:continue
            entry=meta['entry'];ctrl=control_at(rows[i]['theta_deg'])
            check(ctrl.operator_identity==entry['actual']['operator_identity'] and ctrl.allowed(entry['actual']),
                  'Different signed actual readback candidate')
            key=ctrl.operator_identity+'-'+raw(x)+'-'+raw(d)
            if key not in final and key not in cases:
                cases[key]=(i,name,x,d,entry,ctrl)
    def store(key,role,obj):
        stages=partial.setdefault(key,{})
        stages[role]=history.obj(encoded(obj),'.json');history.flush()
    def load(key,role):
        return json.loads(history.bytes(partial[key][role]))
    keys=list(cases)
    for start in range(0,len(keys),4):
        block=keys[start:start+4]
        needed=[k for k in block if 'face' not in partial.get(k,{})]
        if needed:
            states=[];hands=[]
            for key in needed:
                i,name,x,d,entry,ctrl=cases[key];guard()
                _,_,_,_,st=cp.value(x,ctrl.theta,d,ctrl.p.penalty)
                hands.append(dict(fingers=st['fingers'],fit=ex.iso.evaluate(x,ctrl.theta,st)))
                states.append(('loaded',i,{'fingers':st['fingers']},x,d))
            values=peak_batch(sh,states,96,512,guard)
            for key,hand,val in zip(needed,hands,values):
                store(key,'face',dict(physical_fingers=hand,**val))
        for role in ('radial_probe','angular_probe'):
            needed=[k for k in block if role not in partial.get(k,{})]
            if not needed:continue
            other=probe(role)
            try:
                distinct={raw(cases[k][2]):cases[k][2] for k in needed}
                identity=dict(operator_family=history.model,rule=other.name)
                checkpoint=history.out/'axis_work'/(sha256(encoded(dict(identity=identity,fields=list(distinct)))).hexdigest()+'.npz')
                checkpoint.parent.mkdir(exist_ok=True)
                values,info=evaluate_many(other.stream,distinct,identity,checkpoint=checkpoint,
                                          restore=checkpoint if checkpoint.is_file() else None)
                for key in needed:
                    i,name,x,d,entry,ctrl=cases[key];u,g,materials=values[raw(x)]
                    other.bind_signed(x,u,g,materials)
                    _,gradient,obs=ctrl.read(other,x,d)
                    source=entry['actual'];comparison=source_comparison(obs,source)
                    scalar=('contact_J','finger_J','C_over_C0','amplitude_ratio','drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm')
                    values_to_compare=[(k,obs[k],source[k]) for k in scalar]
                    values_to_compare += [(k+'_'+str(j),obs[k][j],source[k][j]) for k in ('finger_N','finger_travel_mm') for j in range(2)]
                    for k,co,fi in values_to_compare:
                        comparison['items'][k]=dict(coarse=co,fine=fi,absolute_difference=abs(co-fi),
                                                   relative_to_fine=abs(co-fi)/abs(fi) if fi else None)
                    comparison['above_two_percent']=[k for k,v in comparison['items'].items() if v['relative_to_fine'] is not None and v['relative_to_fine']>.02]
                    comparison['zero_fine_denominator']=[k for k,v in comparison['items'].items() if v['relative_to_fine'] is None]
                    store(key,role,dict(rule=other.name,projected_inf=obs['projected_inf'],stationary=ctrl.allowed(obs),
                        complete_gradient_dimension=len(gradient),projected_gradient_sha256=raw(gradient),shell_gradient_sha256=raw(g),
                        quantities=comparison,shared_material_fields=len(distinct),actual_geometry_tiles=info['new_geometry_tiles']))
                checkpoint.unlink(missing_ok=True)
            finally:other.stream.close()
        for key in block:
            i,name,x,d,entry,ctrl=cases[key]
            record=dict(index=i,candidate=name,x_sha256=raw(x),d_sha256=raw(d),operator_identity=ctrl.operator_identity,
                mixed_source_same_field=entry.get('trace',{}).get('mixed_same_final_field'),source_equilibrium=entry['actual'],
                separate_source_axes={k:load(key,k) for k in ('radial_probe','angular_probe')},**load(key,'face'))
            member=history.obj(encoded(record),'.json');final[key]=member
            put(history.out/('source_faces_%03d_%s.json'%(i,name)),encoded(record))
            del partial[key];history.flush()
    return len(final)
