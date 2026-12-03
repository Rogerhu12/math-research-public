"""Read signed source-path extrema and finger indentation on independent material grids, sharing geometry across candidates."""
import numpy as np

from contact_F15_30deg_fine_4f20805d import raw
from contact_source_path_history_4f20805d import encoded,put


def audit(history,indices,sh,ex,cp,control_at,rows,probe,guard,batch=4):
    from contact_F15_held_face_peaks_4f20805d import read_level,envelope,compare_envelopes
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
            if any(item[0]==key for item in pending):continue
            pending.append((key,i,name,x,d,entry,control))
    for first in range(0,len(pending),batch):
        chunk=pending[first:first+batch];states=[];fingers=[]
        for _,i,_,x,d,_,ctrl in chunk:
            guard();_,_,_,_,st=cp.value(x,ctrl.theta,d,ctrl.p.penalty)
            fit=ex.iso.evaluate(x,ctrl.theta,st)
            fingers.append(dict(fingers=st['fingers'],fit=fit))
            states.append(('loaded',i,{'fingers':st['fingers']},x,d))
        levels={}
        for nr,nt in ((24,512),(48,256),(48,512)):
            guard();levels[nr,nt]=read_level(sh,states,nr,nt)
        for j,(key,i,name,x,d,entry,ctrl) in enumerate(chunk):
            actual=entry['actual'];trace=entry.get('trace',{})
            mixed=trace.get('mixed_same_final_field')
            resolution='mixed rule and fine rule compared directly at the same field'
            axes={}
            if mixed is None:
                resolution='distinct physical branch shares an already computed source field'
            else:
                m=mixed['physics']
                defined=m['above_two_percent']
                nonzero_undefined=[k for k in m['zero_fine_denominator'] if m['items'][k]['coarse']!=0]
                if not mixed['stationary'] or defined or nonzero_undefined:
                    for label in ('radial_probe','angular_probe'):
                        guard();other=probe(label)
                        try:
                            q=ctrl.read(other,x,d)[2]
                            axes[label]=dict(rule=other.name,projected_inf=q['projected_inf'],
                                   stationary=ctrl.allowed(q),quantities=source_comparison(q,actual))
                        finally:
                            other.stream.close()
                    resolution='mixed-rule discrepancy triggered separate radial and angular source comparisons'
            fine=levels[48,512][j]
            result=dict(index=i,candidate=name,x_sha256=raw(x),d_sha256=raw(d),operator_identity=ctrl.operator_identity,
                mixed_source_same_field=mixed,separate_source_if_needed=axes,source_check=resolution,
                fine_envelope=envelope(fine),face_sampling=dict(radial=compare_envelopes(levels[24,512][j],fine),
                                 angular=compare_envelopes(levels[48,256][j],fine)),
                peak_coordinates=fine['extrema'],von_mises=fine['von_mises_MPa'],physical_fingers=fingers[j],
                source_equilibrium=actual,scope='A measured loaded state. The declared face envelopes refer to this field and its actual contact hotspots.')
            obj=history.obj(encoded(result),'.json')
            fields[key]=obj
            put(history.out/('source_faces_'+str(i).zfill(3)+'_'+name+'.json'),encoded(result))
            history.flush()
    return len(fields)
