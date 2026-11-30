"""Solve a new full physical shell from a fitted Gauss normal and its registered tangent phase."""
import argparse
import json
from copy import copy
from pathlib import Path
import numpy as np

from r885_complete_named_scientific_operands import sha,raw,put
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import Material
from r935_measured_free_cap_state_and_literal_open_tails import recover
from r935_free_translated_caps_and_cartesian_fields_over_a_measured_shell import Design,Body,Mesh,contacts,actual_witness,shape_scope
from r935_wide_shoulder_to_a_measured_pair_of_free_cap_poses import Wide
from r935_reconstruct_a_single_cartesian_surface_from_the_measured_normal_phases import physical_step
from r935_four_true_marked_circles_after_wide_shoulder_motion import certificate
from r935_spatial_half_turn_chords_and_all_phase_ball_rows import selected_chords
from r935_actual_long_shoulder_cartesian_curvature_contacts_and_image import Report,gram,geometry,inner_ball_diameter
from r935_common_material_witness_and_both_rolling_ball_center_sets import extent
from r935_matched_material_motion_and_unlabelled_body_inertia_on_the_equatorial_shell import material_displacement,certificate_derivative,squared_binary_lower
from r935_solve_the_cross_shoulder_splines_and_opposite_image import grid,merit,solve_step

KINDS=('metric','curvature','ball','inner_diameter','material_motion','material_chord')
FAIL=(ValueError,ArithmeticError,np.linalg.LinAlgError)


def observe(S,g,ph,reg,grad,hold):
    clouds=[Mesh(S,g,float(b)) for b in ph];c0=clouds[0]
    if c0.beta!=0 or clouds[-1].beta!=np.pi:raise ValueError('missing endpoint phase')
    D,ends,dD=extent(c0,grad)
    if dD is None:dD=np.zeros(S.basis.count)
    R=Report(6,grad);M=S.base.reference(g.y)['M']
    parts=[];regrows=[]
    for C in clouds:
        geom=Report(1,False) if hold else None
        geometry(R,C,D,dD);inner_ball_diameter(R,C,D,dD,ends)
        components=[]
        for ids in (C.upper,C.lower):
            tmp=copy(C);tmp.upper=ids;gram(R,tmp,M)
            G=C.g[ids].reshape(len(g.y),len(g.p),2,2)
            L=np.linalg.cholesky(M);I=np.linalg.inv(L)
            h=I[:,None]@G@I.transpose(0,2,1)[:,None]-np.eye(2)
            components.append(np.abs(h).max(axis=(0,1)).tolist())
        part=dict(beta=C.beta,gram_components=components,duplicates=int(C.duplicates),
                  seam_component_upper=C.seam,chi=int(C.full['chi']))
        if hold:
            geometry(geom,C,D,dD)
            part.update(k_tau=1+geom.peak['curvature'][0],ball=geom.peak['ball'][1]['squared_clearance'])
        parts.append(part)
        if C.beta==0:continue
        if not np.array_equal(C.faces,c0.faces):raise ValueError('different registered topology')
        info=S.book.unit('material matching on both components of O(3) for the complete two-branch shell',
            [S.tag(),g.id,C.beta,reg],lambda:material_displacement(c0.Y[:,0],C.Y[:,0],reg))
        regrows.append((C,info))
    C,am=max(regrows,key=lambda a:a[1]['lower'])
    R.peak['material_motion']=(1-am['lower']/(.3*D),dict(beta=C.beta,distance=am['lower']))
    if grad:
        for comp in am['components']:
            d=certificate_derivative(c0,C,comp);z=comp['lower']
            R.rows.append(('material_motion',1-z/(.3*D),-d/(.3*D)+z*dD/(.3*D**2)))
    contact=contacts(c0,D)
    # The witnessed upper is an actual additional radial ball violation, whenever negative.
    # The analytic lower is reported for its finite labels. Its uncertainty does not reject a candidate.
    u=contact['minimum_witnessed_upper'];tau=.1*D
    cross_rows=[]
    for rec in contact['rows']:
        val,der=actual_witness(c0,D,dD,rec,grad)
        if abs(val+rec['witnessed_upper']/tau**2)>1e-8*max(1.,abs(val)):
            raise ArithmeticError('transformed signed ball disagrees with its angular witness')
        if grad:R.rows.append(('ball',val,der))
        cross_rows.append(dict(source_part=rec['source_group'],target_part=rec['target_group'],sign=rec['sign'],
                               witness=rec['witness_at'],normalized_debit=val))
    if -u/tau**2>R.peak['ball'][0]:
        R.peak['ball']=(-u/tau**2,dict(measured_complete_phase_partner=min(contact['rows'],key=lambda z:z['witnessed_upper'])))
    chords=selected_chords(c0,clouds[-1],D,dD,grad)
    best_chord,der=max(chords,key=lambda row:row[0]['lower'])
    residual=1-best_chord['lower']/(.3*D)
    R.peak['material_chord']=(residual,best_chord)
    if grad:R.rows.append(('material_chord',residual,der))
    scope=dict(eta=float(R.peak['metric'][0]),k_tau=float(1+R.peak['curvature'][0]),
               squared_ball_margin=-tau*tau*R.peak['ball'][0],all_angle_lower=contact['minimum_lower'],
               all_angle_witness=u,registered_lower_over_D=am['lower']/D,D=D,
               seam=max(v.seam for v in clouds),duplicates=max(v.duplicates for v in clouds))
    scope.update(waist_or_cap_chord_lower_over_D=best_chord['lower_over_D'],physical_cap_frame=shape_scope(S),
                 actual_phase_zero_bounds=[c0.Y[:,0].min(axis=0).tolist(),c0.Y[:,0].max(axis=0).tolist()])
    part_end=(2*C.nr-1)*C.np;count=len(C.full['caps'][0]['six'])
    candidate=min(am['upper_components'],key=lambda v:v['upper'])
    X=c0.Y[:,0];Y=C.Y[:,0]
    diff=np.linalg.norm(Y-X@np.array(candidate['rotation']).T-candidate['translation'],axis=1)
    by_group=[float(a.max()) for a in (diff[:part_end],diff[part_end:part_end+count],diff[part_end+count:])]
    doc=dict(peak=R.peak,summary=scope,material_sweep=[[v.beta,a['lower'],a['upper_on_entire_finite_label_set']] for v,a in regrows],
             material_supports=am,max_errors_at_one_shared_rigid_fit=by_group,phase_fields=parts,actual_full_phase_partner_rows=cross_rows,ordered_material_chords=[r for r,_ in chords],
             all_phase_two_axis_contacts=contact,positive_shape_change_condition=certificate(S),
             continuous_qualification=False)
    if hold:doc['outward_sample_material_witness']=squared_binary_lower(X,Y,am)
    return doc,R.rows


def verify(S,g):
    rng=np.random.default_rng(673);d=rng.uniform(-1,1,size=S.basis.count);d/=np.linalg.norm(d)
    err=[];step=2e-6
    for phase in (0.,.63,np.pi):
        C=Mesh(S,g,phase);ids=np.unique(np.r_[np.arange(0,len(C.Y),max(1,len(C.Y)//70)),C.upper[::37],C.lower[::37]])
        J=C.columns(ids);a,b=[Mesh(S.trial(x*step*d),g,phase) for x in (-1.,1.)]
        actual=(b.Y[ids]-a.Y[ids])/(2*step);pred=np.einsum('nkij,k->nij',J,d)
        err.append(np.max(abs(actual-pred)/np.maximum(1.,abs(actual)+abs(pred)),axis=(0,2)).tolist())
    return err


def run(c,files,out):
    out.mkdir(parents=True,exist_ok=True);book=PublicRun(c['seconds'],c['cache_mb']);F=Material(book,c['panels'])
    incoming=recover(F,c,files);d=Design(c['normal_spatial']);zero=np.zeros((2,d.n,3))
    def wide(t):return Body(Wide(incoming,t,c['wide_cap_span']),d,zero.copy())
    S=wide(0.);source_count=c['incoming_operations']
    state=dict(material=F.tag(),source=dict(steps=source_count,scene=incoming.summary['scene'],natural=incoming.card),
       current=None,accepted=[],trials=[],hold=[],phase_models=[],continuous_qualification=False)
    def save():
        state.update(current=S.q.tolist(),wide_pose_scale=S.parent.scale,selected_scene=sha(raw(S.tag())),
                     calls=dict(book.calls),exclusive_ns=dict(book.work))
        put(out/'summary.json',state)
    gs=[grid(F,z,'normal phase and Cartesian primitives '+str(i)) for i,z in enumerate(c['axis_grids'])]
    hg=grid(F,c['axis_hold'],'independent closed shell after the two tangent phase equations')
    ph=np.pi*np.asarray(c['axis_phases']);hp=np.pi*np.asarray(c['axis_hold_phases'])
    def read(Y,g,p,grad=False,hold=False):
        return book.unit('complete translated-cap surface and freely fitted normal-phase witnesses',
                         [Y.tag(),g.id,list(p),grad,hold,c['registered_motion']],lambda:observe(Y,g,p,c['registered_motion'],grad,hold))
    def evaluate(Y):return [read(Y,g,ph)[0] for g in gs]
    def scores(rows):return [merit(z,c['physical_weights'],KINDS) for z in rows]
    def admissible(rows):
        return all(row['summary']['duplicates']==0 and row['summary']['seam']<c['seam_limit'] for row in rows)
    def independent():
        scene=sha(raw(S.tag()))
        if state['hold'] and state['hold'][-1]['scene']==scene:return
        val=read(S,hg,hp,hold=True)[0];state['hold'].append(dict(scene=scene,whole=val))
        save();print('INDEPENDENT_ACTUAL_TANGENT_PHASE',source_count+len(state['accepted']),val['summary'],
                     val['positive_shape_change_condition'],flush=True)
    def compute(center,D0,adjust):
        try:
            step,report=book.unit('both material tangent phases and projected actual five-jet spatial fields',
                   [center.tag(),[g.id for g in gs],list(ph),D0,adjust,c['normal_fit']],
                   lambda:physical_step(center,gs,ph,D0,c['normal_fit'],Mesh,adjust))
        except FAIL as e:
            state['phase_models'].append(dict(start=sha(raw(center.tag())),actual_failure=repr(e)))
            save();return None
        state['phase_models'].append(dict(start=sha(raw(center.tag())),report=report));save()
        return step
    def record(Y,label,ref,stage):
        try:rows=evaluate(Y)
        except FAIL as e:
            state['trials'].append(dict(method=label,stage=stage,actual_error=repr(e)));save();return None
        sc=scores(rows);ok=admissible(rows) and all(np.isfinite(a) and a<b-1e-8 for a,b in zip(sc,ref))
        state['trials'].append(dict(method=label,stage=stage,wide_pose_scale=Y.parent.scale,q=Y.q.tolist(),
                compared=ref,scores=sc,beats_reference=bool(ok),scope=[r['summary'] for r in rows]))
        save();print('ACTUAL_NORMAL_PHASE_TRIAL',label,stage,ok,
                     [[r['summary'][k] for k in ('eta','k_tau','squared_ball_margin','registered_lower_over_D','D')] for r in rows],flush=True)
        return rows,ok
    def accepted(Y):
        return dict(index=len(state['trials'])-1,scene=sha(raw(Y.tag())),q=Y.q.tolist(),wide_pose_scale=Y.parent.scale)
    deadline=book.limit;save()
    try:
        state['previous_numerical_tail_comparison']=book.unit('new exact constant hard tails versus original natural 53 finite interpolation',
              [incoming.tag(),hg.id],lambda:incoming.comparison(hg,0.))
        independent();book.limit=deadline-c['axis_reserve'];best=scores(evaluate(S))
        state['derivative_check']=book.unit('signed actual two-jet derivatives of the material curves and both treated caps',
                 [S.tag(),gs[0].id],lambda:verify(S,gs[0]));save()
        if np.max(state['derivative_check'])>2e-5:raise ArithmeticError('actual complete surface derivative mismatch')
        for scale in c['wide_starts']:
            seed=wide(scale);state.setdefault('wide_endpoint_comparisons',[]).append(seed.parent.check())
            rows=evaluate(seed) if scale==0 else None
            if scale!=0:
                result=record(seed,'new broad cap placement from the measured first large trial',best,'new basin from 53')
                if result is None:continue
                rows,ok=result
                if ok:S=seed;best=scores(rows);state['accepted']=[accepted(seed)];save()
            D0=rows[0]['summary']['D']
            step=compute(seed,D0,True)
            if step is None:continue
            for f in c['opening_normals']:
                Y=seed.trial(f*step);result=record(Y,'new wide cap placement and normal-phase repair '+str(f),best,'new basin from 53')
                if result is None:continue
                trial,ok=result
                if ok:
                    S=Y;best=scores(trial);state['accepted']=[accepted(Y)];save();break
        for it in range(c['axis_iterations']):
            center=S;rows=evaluate(center);base=scores(rows);D0=rows[0]['summary']['D']
            improved=False
            for adjust in (True,False):
                step=compute(center,D0,adjust)
                if step is None:continue
                for f in c['axis_steps']:
                    Y=center.trial(f*step);result=record(Y,'normal and unit phase '+str(adjust)+' '+str(f),base,'from selected current world')
                    if result and result[1]:
                        S=Y;state['accepted'].append(accepted(Y));save();improved=True;break
                if improved:break
            if improved:continue
            active=[r for g in gs for r in read(center,g,ph,grad=True)[1]]
            step,info=book.unit('measured cap translations and interior Cartesian physical-partner minimax',
               [center.tag(),[g.id for g in gs],c['axis_trust']],lambda:solve_step(active,d.count,c['physical_weights'],c['axis_trust'],.0003,KINDS))
            state.setdefault('physical_models',[]).append(info);save()
            if step is None:break
            dq=step.reshape(2,d.n,3).copy()
            for side in dq:
                side[0]*=min(1.,c['normal_fit']['cap_step']/max(np.linalg.norm(side[0]),1.e-15))
                v=side[1:];v*=min(1.,c['normal_fit']['cartesian_sum']/max(np.sum(np.linalg.norm(v,axis=1)),1.e-15))
            for f in c['axis_steps']:
                Y=center.trial(f*dq.ravel());result=record(Y,'actual ordered-partner step '+str(f),base,'from selected current world')
                if result and result[1]:S=Y;state['accepted'].append(accepted(Y));save();improved=True;break
            if not improved:break
        state['status']='finite spatial search completed'
    except Budget:state['status']='science budget'
    except FAIL as e:state['error']=repr(e);raise
    finally:
        book.limit=deadline
        try:
            independent()
            def snap(W,y,p,b,n):
                cloud=Mesh(W,hg,b);return dict(complete_six=cloud.Y,triangles=cloud.faces)
            state['meshes']=write_meshes(S,hg,[0.,np.pi/2,np.pi],out,snap)
        except (Budget,*FAIL) as e:state['terminal_output_error']=repr(e)
        save();print('WHOLE_RECONSTRUCTED_GAUSS_NORMAL_AND_FITTED_UNIT_PHASE_FINAL',len(state['accepted']),len(state['trials']),
                     sum(book.calls.values()),sum(book.work.values()),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--config',type=Path,required=True);p.add_argument('--output',type=Path,required=True)
    p.add_argument('--inputs',nargs='+',type=Path,required=True);a=p.parse_args();run(json.loads(a.config.read_bytes()),a.inputs,a.output)
