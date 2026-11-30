"""Two real continuations of the 800b shell with finite material-displacement and curvature bounds."""
import argparse
import json
from pathlib import Path
import numpy as np
from r885_complete_named_scientific_operands import raw,sha,put
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import Material
from r935_measured_free_cap_state_and_literal_open_tails import recover,report
from r935_wide_shoulder_to_a_measured_pair_of_free_cap_poses import Wide
from r935_free_translated_caps_and_cartesian_fields_over_a_measured_shell import Design,Body,Mesh
from r935_solve_the_cross_shoulder_splines_and_opposite_image import grid
from r935_displacement_for_two_cartesian_endpoint_arrays_and_the_davenport_pencils import exact_finite_certificate
from r935_finite_rigid_displacement_curvature_and_complete_cartesian_model import fit,true_mesh
from r935_solve_the_measured_gauss_map_tangent_phase_and_entire_closed_shell import observe,FAIL


def recover_current(F,c,files):
    c28=c['current_normal_parent'];a=report(files[-1],c28)
    incoming=recover(F,c,files[:-1]);design=Design(c['normal_spatial'])
    def body(scale,q):return Body(Wide(incoming,scale,c['wide_cap_span']),design,np.asarray(q,float))
    S=body(a['wide_pose_scale'],a['current'])
    if (a['selected_scene']!=sha(raw(S.tag())) or a['material']!=F.tag()
            or a['source']['scene']!=incoming.summary['scene']):raise ValueError('different physical endpoint')
    candidates=[]
    for i,row in enumerate(a['trials']):
        scopes=row.get('scope',[])
        if len(scopes)==2 and row['stage']=='new basin from 53' and row['wide_pose_scale']==1:
            fraction=min(v['registered_lower_over_D'] for v in scopes)
            if fraction>=c['initial_macro_floor']:
                candidates.append((max(v['k_tau'] for v in scopes),i,row))
    if not candidates:raise ValueError('missing measured high-discrepancy trial')
    _,i,ch=min(candidates,key=lambda x:(x[0],x[1]));A=body(ch['wide_pose_scale'],ch['q'])
    return S,A,dict(selected=a['selected_scene'],selected_count=53+len(a['accepted']),
                    anchor_trial=i,anchor_method=ch['method'],anchor_wide_scale=ch['wide_pose_scale'],
                    anchor_previously_accepted=ch['beats_reference'],anchor_actual_scopes=ch['scope'],
                    previous_calls=a['calls'],previous_exclusive_ns=a['exclusive_ns'])


def value(z,track):
    s=z['summary'];eta=s['eta'];curv=max(0.,s['k_tau']-1.)
    balls=max(0.,-s['squared_ball_margin'])/(.1*s['D'])**2
    motion=max(0.,1.-s['registered_lower_over_D']/.3)
    if track=='measured 61':
        return 2.6*eta+1.25*curv+1.15*balls+1.6*motion
    return 1.6*eta+2.2*curv+1.0*balls+2.1*motion


def run(c,files,out):
    out.mkdir(parents=True,exist_ok=True);book=PublicRun(c['seconds'],c['cache_mb']);F=Material(book,c['panels'])
    base,high,meta=book.unit('restore the selected normal-phase state and its measured large-motion alternative',
             [c['current_normal_parent'],c['new_measured_parent']],lambda:recover_current(F,c,files))
    state=dict(material=F.tag(),parent=c['current_normal_parent'],scenes=meta,tracks={},
               continuous_qualification=False,all_accepted_counts_are_separate=True)
    def save():
        state.update(calls=dict(book.calls),exclusive_ns=dict(book.work));put(out/'summary.json',state)
    gs=[grid(F,z,'normal phase and Cartesian primitives '+str(i)) for i,z in enumerate(c['axis_grids'])]
    hg=grid(F,c['axis_hold'],'independent closed shell after the two tangent phase equations')
    ph=np.pi*np.asarray(c['axis_phases']);hp=np.pi*np.asarray(c['axis_hold_phases'])
    def read(S,g,p,grad=False,hold=False):
        return book.unit('true full shell on both independent cap axes with material and ordered-sphere checks',
              [S.tag(),g.id,list(p),grad,hold,c['registered_motion']],lambda:observe(S,g,p,c['registered_motion'],grad,hold))
    def independent(S,rec):
        tag=sha(raw(S.tag()))
        if rec['independent'] and rec['independent'][-1]['scene']==tag:return
        v=read(S,hg,hp,False,True)[0];beta=float(v['peak']['material_motion'][1]['beta'])
        C=true_mesh(S,hg,0.);T=true_mesh(S,hg,beta)
        cert=book.unit('two dyadic quaternion pencils and outward finite-diameter box tree',
                [S.tag(),hg.id,beta,c['exact_boxes'],c['exact_bits']],
                lambda:exact_finite_certificate(C.Y[:,0],T.Y[:,0],v['material_supports'],c['exact_boxes'],c['exact_bits']))
        rec['independent'].append(dict(scene=tag,whole=v,dyadic_finite_material=cert));save()
        print('TWO_RIGID_COMPONENTS_INDEPENDENT',rec['origin'],len(rec['accepted']),v['summary'],
              cert['reaches_three_tenths_on_finite_positions'],flush=True)
    def segment(track,initial):
        S=initial;rec=dict(origin=track,initial_scene=sha(raw(S.tag())),accepted=[],trials=[],models=[],independent=[])
        state['tracks'][track]=rec
        try:
            for it in range(c['iterations_per_track']):
                center=S;records=[read(S,g,ph,True) for g in gs]
                base_cost=[value(v[0],track) for v in records];D=max(v[0]['summary']['D'] for v in records)
                anchor=high if track=='large-motion numerical seed' or it%2==0 else center
                active=[v[1] for v in records]
                dq,detail=book.unit('finite Cartesian step with two weighted quaternion pencils and old tangent-plane curvature cuts',
                          [S.tag(),anchor.tag(),[g.id for g in gs],list(ph),c['finite_davenport'],c['finite_curvature'],D],
                          lambda:fit(S,gs,ph,active,c,D,anchor))
                rec['models'].append(dict(scene=sha(raw(S.tag())),report=detail));save()
                if dq is None or np.max(abs(dq))<1e-9:break
                changed=False
                for t in c['displacement_scales']:
                    trial=S.trial(t*dq)
                    try:rows=[read(trial,g,ph)[0] for g in gs]
                    except FAIL as err:
                        rec['trials'].append(dict(scale=t,accepted=False,error=repr(err)));save();continue
                    ss=[v['summary'] for v in rows];vs=[value(v,track) for v in rows]
                    good=all(x<y-1e-8 for x,y in zip(vs,base_cost))
                    for z,old in zip(ss,records):
                        initial=old[0]['summary'];floor=min(.295,initial['registered_lower_over_D'])
                        good=good and z['duplicates']==0 and z['seam']<1e-7 and z['registered_lower_over_D']>=floor-.004
                        good=good and z['k_tau']<=1.015*max(1.001,initial['k_tau'])
                    rec['trials'].append(dict(iteration=it,scale=t,accepted=bool(good),scores=vs,
                           previous_scores=base_cost,scope=ss,trial_controls=trial.q.tolist()))
                    if good:
                        S=trial;changed=True;rec['accepted'].append(dict(index=len(rec['trials'])-1,scene=sha(raw(S.tag())),q=S.q.tolist()))
                    save();print('TWO_RIGID_COMPONENTS_TRIAL',track,it,t,bool(good),
                       [[z[k] for k in ('eta','k_tau','squared_ball_margin','registered_lower_over_D','D')] for z in ss],flush=True)
                    if changed:break
                if not changed:break
        except Budget:rec['finite_search_status']='allocated branch search budget'
        book.limit=min(deadline,book.limit+c['branch_reserve'])
        rec['current']=S.q.tolist();rec['final_scene']=sha(raw(S.tag()));rec['wide_pose_scale']=S.parent.scale
        independent(S,rec)
        def snap(W,y,p,b,n):
            C=Mesh(W,hg,b);return dict(complete_six=C.Y,triangles=C.faces)
        folder=out/('low-strain' if track=='measured 61' else 'large-material');folder.mkdir(exist_ok=True)
        rec['meshes']=book.unit('write complete surfaces of this separate material-discrepancy branch',
                        [S.tag(),hg.id],lambda:write_meshes(S,hg,[0.,np.pi/2,np.pi],folder,snap))
        save()
    deadline=book.limit
    try:
        for track,S in [('measured 61',base),('large-motion numerical seed',high)]:
            book.limit=(deadline*.47 if track=='measured 61' else deadline)-c['branch_reserve']
            try:segment(track,S)
            except (Budget,*FAIL) as err:state.setdefault('branch_errors',{})[track]=repr(err);save()
    except Budget:state['status']='scientific time limit'
    finally:
        save();print('TWO_RIGID_COMPONENTS_CARTESIAN_FINAL',
                 [(k,len(v['accepted']),len(v['trials'])) for k,v in state['tracks'].items()],
                 sum(book.calls.values()),sum(book.work.values()),state.get('branch_errors',{}),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--config',type=Path,required=True)
    p.add_argument('--inputs',nargs='+',type=Path,required=True);p.add_argument('--output',type=Path,required=True)
    a=p.parse_args();run(json.loads(a.config.read_bytes()),a.inputs,a.output)
