"""Evaluate R910 fields on the new registered hard disk and enlarged stationary body."""
import numpy as np
from r851_native_paid_book import aid
from r884_whole_changed_shell_and_all_mixed_observations import euclidean_separation
from r893_complete_directed_vertices_and_opposite_triangles import witness_pairs
from r895_whole_right_strip_and_two_shoulder_physical_rows import (
    rotate,phase_weight,shape_columns,grid,endpoint_witnesses,gates)
from r917_three_registered_shoulders_all_true_rows_and_variations import field
from r910_changed_closed_shell_and_all_mixed_contacts import (
    full_shell,all_tags as selected_geometry,physical_rows)


def complete(book,model,joined,q,a,b,k,sc,net,level_key,level,opt):
    mt,mp,t,p=net
    shells=[];tags=[];markers=[];velocities=[]
    phases,phase_datum=joined.phase_plan(q,a,opt['phases'])
    for phase in phases:
        labels=np.mod(p-phase,2*np.pi)
        local_a=joined.amplitude(q,a,phase)
        mark=field(book,model,joined,q,local_a,b,k,sc,mt,np.mod(mp-phase,2*np.pi),[],level_key,phase)
        markers.append(mark['qualifier'])
        free=len(q)-10
        sol=field(book,model,joined,q,local_a,b,k,sc,t,labels,[336,free],level_key,phase)
        phase_key=[level_key,joined.port_id,aid(q),float(a),float(b),k,sc,aid(t),aid(p),float(phase)]
        def velocity():
            w=phase_weight(phase)
            wprime=0. if phase in (0.,np.pi/2) else -float(np.sin(2*phase))
            old_a=q[336];second=q[joined.endpoint_column]
            pos=sol['body'][0];v=np.cross(np.array([0.,0.,1.]),pos)-sol['body'][2]
            if wprime:
                # The parent column carries w, while the local gamma column
                # is stored before either endpoint chain-rule multiplier.
                v=v+wprime*old_a/w*sol['direction'][0,...,0]
                v=v+wprime*(a-second)*sol['direction'][0,...,1]
            return dict(world_material_velocity=rotate(v,phase),weight=w,dweight=wprime,
                        gamma=local_a,gamma_derivative=wprime*(a-second),
                        stationary_world_velocity=0.,material_angles=aid(p),radial_labels=aid(t))
        book.unit('R917_actual_time_velocity_at_all_registered_world_nodes',phase_key,velocity)
        velocities.append(phase_key)
        source=[level_key,joined.port_id,aid(q),float(a),float(b),k,sc]
        g=full_shell(book,source,t,p,sol['body'],phase,level['rim_order'],opt['radius'])
        shells.append(g);tags.append(selected_geometry(g,t,p,sol['body'],level['rim_order']))
    ordinary=shells[:len(opt['phases'])]
    hard,hard_tags=endpoint_witnesses(book,ordinary,opt['phases'])
    aligned=euclidean_separation(book,ordinary[0],ordinary[-1])
    ref=aligned['first']
    D=(ref['upper_numerator']/ref['scale'])
    candidates=witness_pairs(book,shells,phases)
    best=max(candidates,key=lambda z:z['lower'])
    i,j=best['source_phase_index'],best['target_phase_index']
    tags[i].append(['opposite_face',best['source_vertex'],best['upper_face'],best['upper_bary'],j,ref['vertices']])
    reports=[]
    for shell in shells:
        report=dict(shell['report'])
        report['single_mesh_quarter_turn_diagnostic']=report.pop('opposite_witness_distance_at_nodes')
        report['single_mesh_quarter_turn_pass_diagnostic']=report.pop('sampled_physical_pass')
        report['opposite_witness_distance_at_nodes']=best['lower']
        report['opposite_witness_measurement']='all incident source vertices against all actual target faces in both directions at all scheduled phases relative to phase zero'
        reports.append(report)
    gram=dict(peak=max(z['peak'] for z in markers),rms=float(np.sqrt(np.mean([z['rms']**2 for z in markers]))),by_phase=markers)
    phase_datum['requested_full_insertion']=(b==1.)
    deep=joined.exterior_certificate(q) if b==1. else None
    tag_data=dict(phases=phases,tags=tags) if joined.two_phase else tags
    return dict(gram=gram,paid_material_velocity_keys=velocities,whole_PL_Euclidean_lower=aligned,reports=reports,phase_plan=phase_datum,complete_released_exterior=deep,
                witnesses=candidates,best_whole_image_lower=best['lower'],reference_PL_diameter_upper=D,
                retained_two_directed_hard_point_measurements=hard,hard_point_material_tags=hard_tags,paid_full_mesh_keys=[g['key'] for g in shells],tags=tag_data,material_and_shell_grids=[aid(x) for x in net])


def fixed_rows(book,model,joined,q,a,b,k,sc,net,level_key,level,opt,col,tags=None):
    mt,mp,t,p=net
    row=[];J=[];actual=[];poses=[];free=len(q)-10
    if isinstance(tags,dict):
        phases=tags['phases'];tags=tags['tags']
    else:
        phases,_=joined.phase_plan(q,a,opt['phases'])
    for i,phase in enumerate(phases):
        labels=np.mod(p-phase,2*np.pi)
        mult=phase_weight(phase);local_a=joined.amplitude(q,a,phase)
        mark=field(book,model,joined,q,local_a,b,k,sc,mt,np.mod(mp-phase,2*np.pi),col,level_key,phase)
        row.append(opt['Gram_weight']*mark['rows'].reshape(-1))
        J.append(opt['Gram_weight']*shape_columns(mark['columns'],col,free,mult).reshape(mark['rows'].size,len(col)))
        sol=field(book,model,joined,q,local_a,b,k,sc,t,labels,col,level_key,phase)
        source=[level_key,joined.port_id,aid(q),float(a),float(b),k,sc]
        g=full_shell(book,source,t,p,sol['body'],phase,level['rim_order'],opt['radius'])
        active=selected_geometry(g,t,p,sol['body'],level['rim_order']) if tags is None else tags[i]
        world_six=rotate(sol['body'],phase)
        direction=np.moveaxis(rotate(np.moveaxis(shape_columns(sol['direction'],col,free,mult),-2,-1),phase),-1,-2)
        mesh,_,_,L,_=g['mesh']
        active_ids=np.flatnonzero(L==1);first=int(active_ids[0]);ii,jj=np.divmod(active_ids-first,len(p))
        if np.any(ii>=len(t)) or not np.allclose(mesh[active_ids],world_six[0,ii,jj],atol=5e-12,rtol=0):
            raise ValueError("selected material six and actual rotating world mesh refer to different labels")
        poses.append((g,direction[0],first))
        local=[z for z in active if z[0]!='opposite_face']
        val,ds=physical_rows(g,t,p,world_six,direction,local,level['rim_order'],opt['radius'])
        row.append(opt['geometry_weight']*val);J.append(opt['geometry_weight']*ds);actual.append(active)
    if tags is None:
        shells=[pose[0] for pose in poses]
        best=max(witness_pairs(book,shells,phases),key=lambda z:z['lower'])
        ref=euclidean_separation(book,shells[0],shells[len(opt['phases'])-1])['first']
        actual[best['source_phase_index']].append(['opposite_face',best['source_vertex'],best['upper_face'],
                      best['upper_bary'],best['target_phase_index'],ref['vertices']])
    def vertex(pose,index):
        g,direction,first=pose;points,_,_,labels,_=g['mesh']
        if labels[index]!=1:return points[index],np.zeros((3,len(col)))
        i,j=divmod(index-first,len(p))
        return points[index],direction[i,j]
    # Freeze one actual attaining label/triangle and one reference diameter pair in a Newton step.
    (source,rec),=[(i,z) for i,ts in enumerate(actual) for z in ts if z[0]=='opposite_face']
    target=rec[4]
    point,dpoint=vertex(poses[source],rec[1]);delta=point.copy();deltas=dpoint.copy()
    for j,w in zip(rec[2],rec[3],strict=True):
        pos,dpos=vertex(poses[target],j)
        delta-=w*pos;deltas-=w*dpos
    left,dl=vertex(poses[0],rec[5][0]);right,dr=vertex(poses[0],rec[5][1])
    span=left-right;dd=dl-dr
    dist2=delta@delta+1.e-20;size2=span@span+1.e-20
    ratio=.3*np.sqrt(size2/dist2);z=24*(ratio-.985)
    penalty=np.logaddexp(0.,z)/24
    jac=(1./(1+np.exp(-max(-700.,min(700.,z)))))*ratio*((span@dd)/size2-(delta@deltas)/dist2)
    row.append(np.atleast_1d(opt['geometry_weight']*penalty))
    J.append((opt['geometry_weight']*jac).reshape(1,len(col)))
    marked=dict(phases=phases,tags=actual) if joined.two_phase else actual
    return np.concatenate(row),np.vstack(J),marked


