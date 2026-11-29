"""Read real R879 material-label operands and carry every old column through the new world."""
import numpy as np
from r851_native_paid_book import aid
from r864_actual_fixed_label_inverse_and_six import meridian_preimages,material_jet
from r879_true_conformal_material_reference import material_box
from r884_two_full_shoulders_one_registered_position import material_gram
from r884_whole_changed_shell_and_all_mixed_observations import local_gram_qualifier


def retained(model,q,cols,k,scale,t,phi):
    t=np.asarray(t,float);phi=np.asarray(phi,float)
    token,_,solution=model.solution(q)
    c=solution['c'];dc=model.derivative(q,cols)
    source=np.asarray([material_box(model.book,model.law,float(v),float(v)) for v in t])
    original_target=source.mean(axis=2)
    bodies=[];directions=[];proofs=[];paid_gram=[];paid_cols=[]
    for angle in phi:
        key=token+[int(k),float(scale),aid(t),float(angle)]
        coords,proof=model.book.unit('R864_inverted_same_physical_two_coordinate_meridian',key,
                 lambda:meridian_preimages(model.space,c,scale,k,t,float(angle)))
        def values():
            result=[]
            for v,coordinate,metric in zip(t,coords,original_target,strict=True):
                args=(model.space,model.world,q,c,dc,k,scale,float(v),float(angle),coordinate,cols,*metric)
                row=material_jet(*args)
                if cols and (model.world.at_physical_knot(coordinate[0]) or
                             np.any(coordinate[0]==model.ref['t'][1:-1]) or np.any(coordinate[0]==model.breaks[1:-1])):
                    row['other_spatial_and_coordinate_six_columns']=material_jet(*args,side='left')['six_columns']
                result.append(row)
            return result
        rows=model.book.unit('R864_complete_material_six_and_Gram_on_fixed_original_world_labels',key+[list(cols)],values)
        bodies.append([r['six'] for r in rows]);directions.append([r['six_columns'] for r in rows]);proofs.append(proof)
        paid_gram.append([r['gram'] for r in rows]);paid_cols.append([r['gram_columns'] for r in rows])
    body=np.transpose(np.asarray(bodies),(2,1,0,3))
    directions=np.transpose(np.asarray(directions),(2,1,0,3,4))
    if body.shape!=(6,len(t),len(phi),3) or directions.shape!=body.shape+(len(cols),):
        raise ValueError("unexpected R879 material-jet axes")
    return body,directions,source,proofs,np.transpose(paid_gram,(1,0,2)),np.transpose(paid_cols,(1,0,2,3))


def new_rows(model,joined,q,amp,blend,k,scale,t,phi,columns):
    free=len(q)-10
    if any(i<0 or i>=free+2 for i in columns):raise ValueError("invalid complete shape direction")
    old=[i for i in columns if i<free]
    base,dc,source,inverse,old_gram,old_gram_cols=retained(model,q,old,k,scale,t,phi)
    c=joined.clock
    pkey=[c,joined.zcut,joined.port_id,float(amp),aid(np.asarray(t)),aid(np.asarray(phi))]
    pieces=model.book.unit('R884_real_cone_and_one_amplitude_column_on_material_coordinates',pkey,
                          lambda:joined.prepare(t,phi,amp))
    body,ca,cb=joined.material(base,pieces,blend)
    old_dc=joined.parent_columns(dc,pieces,blend)
    each={i:old_dc[...,j] for j,i in enumerate(old)}
    each[free]=ca;each[free+1]=cb
    d=np.stack([each[i] for i in columns],axis=-1) if columns else old_dc
    metric,columns_metric=material_gram(body,d,source[:,0].mean(axis=1),source[:,1].mean(axis=1))
    if blend==0:
        metric=old_gram
        for i,j in enumerate(columns):
            if j<free:columns_metric[...,i]=old_gram_cols[...,old.index(j)]
    return dict(body=body,direction=d,rows=metric,columns=columns_metric,
                qualifier=local_gram_qualifier(body,source[:,0],source[:,1]),
                source=source,old_inverse_proofs=inverse)
