"""One shared R879 chart tested on both complete label grids, with a separate independent chart."""
import numpy as np
from r851_native_paid_book import aid
from r895_two_registered_worlds_and_all_shape_columns import rows as new_rows
from r884_whole_changed_shell_and_all_mixed_observations import opposite,euclidean_separation
from r893_complete_directed_vertices_and_opposite_triangles import witness_pairs
from r893_moving_and_stationary_ordered_geometry import full_shell,all_tags as selected_geometry,physical_rows


def rotate(z,angle):
    c,s=np.cos(angle),np.sin(angle)
    x,y,h=np.moveaxis(z,-1,0)
    return np.stack((c*x-s*y,s*x+c*y,h),axis=-1)


def phase_weight(phase):
    if phase==0:return 1.
    if phase==np.pi/4:return .5
    if phase==np.pi/2:return 0.
    return float(np.cos(phase)**2)


def shape_columns(array,cols,free,factor):
    if free not in cols or factor==1:return array
    ans=array.copy();ans[...,cols.index(free)]*=factor
    return ans


def grid(model,joined,level):
    t=joined.cuts()
    mat=np.unique(np.r_[np.linspace(0,1,level['material_r']),t,model.law.knots])
    p=2*np.pi*(np.arange(level['material_phi'])+level['offset'])/level['material_phi']
    shell=np.unique(np.r_[model.gt,t])
    return mat,p,shell,np.asarray(model.gs,float)


def field(book,model,joined,q,a,b,k,sc,t,p,cols,level_key,phase):
    key=[level_key,joined.port_id,aid(q),float(a),float(b),k,sc,aid(t),aid(p),list(cols),float(phase)]
    return book.unit('R895_two_full_shoulders_one_chart_and_all_actual_columns',key,
                lambda:new_rows(book,model,joined,q,a,b,k,sc,t,p,cols,level_key,phase))


def endpoint_witnesses(book,shells,phases):
    rm=.75
    h=np.array([rm-rm**3/3,0.,rm*rm])
    points=[];indices=[]
    for shell,point in ((shells[0],h),(shells[-1],rotate(h,phases[-1]))):
        P,_,_,L,F=shell['mesh']
        ids=np.intersect1d(np.flatnonzero(L<=1),np.unique(F))
        idx=int(ids[np.argmin(np.linalg.norm(P[ids]-point,axis=-1))])
        indices.append(idx);points.append(P[idx])
    distances=opposite(book,shells[0],shells[-1],*points)
    return distances,[['opposite_face',idx,d['upper_face'],d['upper_bary']] for idx,d in zip(indices,distances,strict=True)]


def complete(book,model,joined,q,a,b,k,sc,net,level_key,level,opt):
    mt,mp,t,p=net
    shells=[];tags=[];markers=[]
    phases,phase_datum=joined.phase_plan(q,a,opt['phases'])
    for phase in phases:
        labels=np.mod(p-phase,2*np.pi)
        local_a=joined.amplitude(q,a,phase)
        mark=field(book,model,joined,q,local_a,b,k,sc,mt,np.mod(mp-phase,2*np.pi),[],level_key,phase)
        markers.append(mark['qualifier'])
        sol=field(book,model,joined,q,local_a,b,k,sc,t,labels,[],level_key,phase)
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
    return dict(gram=gram,whole_PL_Euclidean_lower=aligned,reports=reports,phase_plan=phase_datum,complete_released_exterior=deep,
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


def gates(v,original,reference_diameter):
    g=np.concatenate([np.asarray(original(dict(z,diameter_at_sampled_material_all_phases=reference_diameter)))
                      for z in v['reports']])
    # A negative outward lower bound can be unresolved on a regular world.
    # Keep this sufficient coverage score distinct from an observed intrusion.
    cover=np.ravel([1-np.asarray(z['complete_stationary_partner_slack_lower'])/
                    (2*z['radius_tested']**2) for z in v['reports']])
    return np.r_[g,cover]
