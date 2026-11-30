"""Recover one actual spatial state and evaluate finite three-dimensional members of its coefficient relaxation."""
import argparse
import json
from pathlib import Path
import numpy as np
from r885_complete_named_scientific_operands import raw,sha,put
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import Material
from r935_two_measured_gauss_fields_and_their_affine_spatial_blend import Body,Mesh
from r935_solve_two_registered_spatial_shots_on_the_same_full_shell import observe,FAIL,KINDS
from r935_solve_the_cross_shoulder_splines_and_opposite_image import grid,merit
from r935_shared_coefficient_metric_relaxation_and_finite_spatial_members import fit


def restore(F,c,files):
    from r935_fit_the_measured_cartesian_surface_using_finite_tangent_plane_curvature import restore as previous
    from r935_measured_free_cap_state_and_literal_open_tails import report
    base,old,_=previous(F,c,files[:-1])
    record=report(files[-1],c['current_tangent_parent'])
    S=Body(base.A,base.B,base.basis,np.asarray(record['current'],float))
    if (record['material']!=F.tag() or record['parent_scene']!=old['scene'] or
        record['scene']!=sha(raw(S.tag())) or record['steps']!=57 or record['initial_steps']!=52):
        raise ValueError('different incoming 57-step material or registered shape')
    return S,record



def run(c,files,out):
    out.mkdir(parents=True,exist_ok=True)
    book=PublicRun(c['seconds'],c['cache_mb']);F=Material(book,c['panels'])
    S,source=book.unit('recover the measured five finite Cartesian updates on the registered two-source shell',
                            [c['current_tangent_parent'],c['measured_spatial_parent']],lambda:restore(F,c,files))
    state=dict(material=F.tag(),measured_parent=c['current_tangent_parent'],parent_scene=source['scene'],
               initial_steps=57,models=[],trials=[],accepted=[],hold=[],continuous_qualification=False)
    def save():
        state.update(current=S.q.tolist(),scene=sha(raw(S.tag())),steps=57+len(state['accepted']),
                     calls=dict(book.calls),exclusive_ns=dict(book.work))
        put(out/'summary.json',state)
    gs=[grid(F,z,'actual two-branch full-body fit '+str(i)) for i,z in enumerate(c['axis_grids'])]
    ph=np.pi*np.asarray(c['axis_phases'])
    hg=grid(F,c['axis_hold'],'separate full tilted-cap geometry and material grid')
    hp=np.pi*np.asarray(c['axis_hold_phases'])
    def read(Y,g,p,grad=False,hold=False):
        return book.unit('measured complete Cartesian surface, two-sided ball and O(3) registration reads',
                        [Y.tag(),g.id,list(p),grad,hold,c['registered_motion']],lambda:observe(Y,g,p,c['registered_motion'],grad,hold))
    def independent():
        tag=sha(raw(S.tag()))
        if state['hold'] and state['hold'][-1]['scene']==tag:return
        # The complete verified parent already contains this identical interior/cap source and held-out grid.
        previous=source['hold'][-1] if source['hold'] else {}
        if (tag==source['scene'] and previous.get('scene')==tag and
            c['inherited_hold']==[c['axis_hold'],c['axis_hold_phases'],c['registered_motion']] and
            np.array_equal([x[0] for x in previous['whole']['material_sweep']],hp[hp!=0])):
            row=previous['whole'];how='exact parent observation'
        else:
            row=read(S,hg,hp,False,True)[0];how='fresh complete independent observation'
        state['hold'].append(dict(scene=tag,source=how,whole=row))
        save();print('INDEPENDENT_SHARED_COEFFICIENT_MEMBERS',state['steps'],how,row['summary'],flush=True)
    deadline=book.limit;independent()
    try:
        book.limit=deadline-c['axis_reserve']
        for it in range(c['cone_iterations']):
            center=S
            measured=[read(center,g,ph,True) for g in gs]
            base=[merit(m[0],c['physical_weights'],KINDS) for m in measured]
            D=max(m[0]['summary']['D'] for m in measured)
            accepted=False
            for attempt,cfg0 in enumerate(c['lifted_models']):
                cfg=dict(c,lifted_cartesian=cfg0)
                options,model=book.unit('global rank-constrained coefficient Gram relaxation and real physical member preselection',
                    [center.tag(),[g.id for g in gs],list(ph),cfg0,it,D],
                    lambda:fit(center,gs,ph,[m[1] for m in measured],cfg,D,it))
                state['models'].append(dict(center=sha(raw(center.tag())),setting=attempt,model=model));save()
                print('SHARED_COEFFICIENT_CANDIDATES',it,attempt,len(options),
                      model.get('rounding_rank'),model.get('history',[])[-1:] ,flush=True)
                for member,dq in options:
                    Z=center.trial(dq)
                    try:rows=[read(Z,g,ph)[0] for g in gs]
                    except FAIL as error:
                        state['trials'].append(dict(iteration=it,member=member,accepted=False,error=repr(error)));save();continue
                    scores=[merit(r,c['physical_weights'],KINDS) for r in rows]
                    ss=[r['summary'] for r in rows]
                    good=all(np.isfinite(x) and x<y-1e-8 for x,y in zip(scores,base))
                    good=good and all(z['duplicates']==0 and z['seam']<1e-7 and
                        z['k_tau']<=max(1.001,1.015*m[0]['summary']['k_tau']) and
                        z['registered_lower_over_D']>=m[0]['summary']['registered_lower_over_D']-.002
                        for m,z in zip(measured,ss))
                    state['trials'].append(dict(iteration=it,setting=attempt,member=member,accepted=bool(good),
                        scores=scores,center_scores=base,scope=ss,controls=Z.q.tolist()))
                    if good:
                        S=Z;accepted=True
                        state['accepted'].append(dict(index=len(state['trials'])-1,scene=sha(raw(S.tag())),controls=S.q.tolist()))
                    save();print('FULL_SHELL_COEFFICIENT_TRIAL',it,member['kind'],member['scale'],bool(good),
                         [[a[k] for k in ('eta','k_tau','squared_ball_margin','registered_lower_over_D','D')] for a in ss],flush=True)
                    if good:break
                if accepted:break
            if not accepted:break
        state['status']='finite shared coefficient search completed'
    except Budget:state['status']='scientific time limit'
    except FAIL as error:state['error']=repr(error);raise
    finally:
        book.limit=deadline
        try:
            independent()
            def snap(W,y,p,b,n):
                C=Mesh(W,hg,b);return dict(complete_six=C.Y,triangles=C.faces)
            state['meshes']=book.unit('write the three full meshes of the selected finite-cone field',
                         [S.tag(),hg.id],lambda:write_meshes(S,hg,[0.,np.pi/2,np.pi],out,snap))
        except (Budget,*FAIL) as error:state['terminal_output_error']=repr(error)
        save();print('SHARED_COEFFICIENT_BOTH_WINGS_FINAL',len(state['accepted']),len(state['trials']),
                     sum(book.calls.values()),sum(book.work.values()),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--config',type=Path,required=True)
    p.add_argument('--inputs',nargs='+',type=Path,required=True);p.add_argument('--output',type=Path,required=True)
    a=p.parse_args();run(json.loads(a.config.read_bytes()),a.inputs,a.output)
