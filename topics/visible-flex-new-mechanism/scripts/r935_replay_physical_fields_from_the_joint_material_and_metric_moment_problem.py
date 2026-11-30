"""Reconstruct both H30 terminals and test three-dimensional members of a common moment relaxation."""
import argparse
import json
from pathlib import Path
import numpy as np
from r885_complete_named_scientific_operands import raw,sha,put
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import Material
from r935_free_translated_caps_and_cartesian_fields_over_a_measured_shell import Body,Mesh
from r935_solve_the_cross_shoulder_splines_and_opposite_image import grid
from r935_displacement_for_two_cartesian_endpoint_arrays_and_the_davenport_pencils import exact_finite_certificate
from r935_finite_rigid_displacement_curvature_and_complete_cartesian_model import true_mesh
from r935_solve_the_measured_gauss_map_tangent_phase_and_entire_closed_shell import observe,FAIL


from hashlib import sha256
from zipfile import ZipFile
from r935_repair_both_measured_normal_fields_with_a_finite_material_displacement_bound import recover_current as normal_parent
from r935_select_real_three_dimensional_members_of_the_joint_material_moment_problem import fit as moment_fit


def recover_joint(F,c,files):
    measured,high,source=normal_parent(F,c,files[:-1]);f=files[-1];card=c['two_branch_material_parent']
    if f.stat().st_size!=card['size'] or sha256(f.read_bytes()).hexdigest()!=card['sha256']:
        raise ValueError('wrong finite material-moment parent archive')
    with ZipFile(f) as z:
        keys=[n for n in z.namelist() if n.split('/')[-1]=='summary.json']
        if len(keys)!=1:raise ValueError('one coupled-parent summary required')
        a=json.loads(z.read(keys[0]))
    if a['material']!=F.tag() or a['scenes']['selected']!=source['selected'] or (
        [sum(a['calls'].values()),sum(a['exclusive_ns'].values())]!=card['paid']):
        raise ValueError('wrong coupled-parent metric or ledger')
    ends={};warm={};high_witness=None;best_fraction=-np.inf
    for name,start in [('measured 61',measured),('large-motion numerical seed',high)]:
        tr=a['tracks'][name]
        if tr['initial_scene']!=sha(raw(start.tag())):raise ValueError('different branch start')
        if [len(tr['accepted']),len(tr['trials'])]!=card['counts'][name]:raise ValueError('wrong finite branch history')
        S=Body(start.parent,start.basis,tr['current'])
        if sha(raw(S.tag()))!=tr['final_scene']:raise ValueError('wrong selected branch shape')
        ends[name]=S;warm[name]=[]
        if name=='large-motion numerical seed':
            for accepted in tr['accepted']:
                trial=tr['trials'][accepted['index']]
                fraction=min(row['registered_lower_over_D'] for row in trial['scope'])
                if fraction>best_fraction:
                    W=Body(start.parent,start.basis,accepted['q'])
                    if sha(raw(W.tag()))!=accepted['scene']:raise ValueError('different accepted material support')
                    high_witness=W;best_fraction=fraction
        if tr['accepted']:
            last=np.asarray(tr['accepted'][-1]['q'])
            prior=np.asarray(tr['accepted'][-2]['q']) if len(tr['accepted'])>=2 else start.q
            warm[name].append(last-prior)
    if high_witness is None:high_witness=ends['large-motion numerical seed']
    return ends,warm,high_witness,dict(previous_best_training_estimate=best_fraction,parent=card,scenes=source,current_shapes={n:sha(raw(S.tag())) for n,S in ends.items()})


def value(z,track):
    s=z['summary'];eta=s['eta'];curv=max(0.,s['k_tau']-1.)
    balls=max(0.,-s['squared_ball_margin'])/(.1*s['D'])**2
    motion=max(0.,1.-s['registered_lower_over_D']/.3)
    if track=='measured 61':
        return 2.6*eta+1.25*curv+1.15*balls+1.6*motion
    return 1.6*eta+2.2*curv+1.0*balls+2.1*motion


def run(c,files,out):
    out.mkdir(parents=True,exist_ok=True);book=PublicRun(c['seconds'],c['cache_mb']);F=Material(book,c['panels'])
    ends,warm,high_witness,meta=book.unit('restore both actual finite cumulative shape histories and their terminal physical controls',
             [c['two_branch_material_parent'],c['current_normal_parent']],lambda:recover_joint(F,c,files))
    state=dict(material=F.tag(),parent=c['two_branch_material_parent'],scenes=meta,tracks={},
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
        def certificate():
            C=true_mesh(S,hg,0.);T=true_mesh(S,hg,beta)
            return exact_finite_certificate(C.Y[:,0],T.Y[:,0],v['material_supports'],c['exact_boxes'],c['exact_bits'])
        cert=book.unit('two dyadic quaternion pencils and outward finite-diameter box tree',
                [S.tag(),hg.id,beta,c['exact_boxes'],c['exact_bits']],
                certificate)
        rec['independent'].append(dict(scene=tag,whole=v,dyadic_finite_material=cert));save()
        print('JOINT_MOMENT_PHYSICAL_MEMBER_INDEPENDENT',rec['origin'],len(rec['accepted']),v['summary'],
              cert['reaches_three_tenths_on_finite_positions'],v.get('material_sweep'),flush=True)
    def segment(track,initial):
        S=initial;rec=dict(origin=track,initial_scene=sha(raw(S.tag())),accepted=[],trials=[],models=[],independent=[])
        state['tracks'][track]=rec
        try:
            for it in range(c['iterations_per_track']):
                center=S;records=[read(S,g,ph,True) for g in gs]
                base_cost=[value(v[0],track) for v in records]
                anchor=high_witness if it%2==0 else center
                active=[v[1] for v in records]
                options,detail=book.unit('one common coefficient moment for all actual tangents, both parity covariances and true initial diameter',
                          [S.tag(),anchor.tag(),[g.id for g in gs],list(ph),c['joint_moments'],it,[sha(raw(np.asarray(w).tolist())) for w in warm[track]]],
                          lambda:moment_fit(S,gs,ph,active,c,anchor,warm[track],it))
                rec['models'].append(dict(scene=sha(raw(S.tag())),report=detail));save()
                if not options:break
                changed=False
                for member,dq in options:
                    trial=S.trial(dq)
                    try:rows=[read(trial,g,ph)[0] for g in gs]
                    except FAIL as err:
                        rec['trials'].append(dict(member=member,accepted=False,error=repr(err)));save();continue
                    ss=[v['summary'] for v in rows];vs=[value(v,track) for v in rows]
                    good=all(x<y-1e-8 for x,y in zip(vs,base_cost))
                    for z,old in zip(ss,records):
                        initial=old[0]['summary'];floor=min(.295,initial['registered_lower_over_D'])
                        good=good and z['duplicates']==0 and z['seam']<1e-7 and z['registered_lower_over_D']>=floor-.004
                        good=good and z['k_tau']<=1.015*max(1.001,initial['k_tau'])
                    rec['trials'].append(dict(iteration=it,member=member,accepted=bool(good),scores=vs,
                           previous_scores=base_cost,scope=ss,trial_controls=trial.q.tolist()))
                    if good:
                        S=trial;changed=True;warm[track]=[dq];rec['accepted'].append(dict(index=len(rec['trials'])-1,scene=sha(raw(S.tag())),q=S.q.tolist()))
                    save();print('JOINT_MOMENT_PHYSICAL_MEMBER_TRIAL',track,it,member['member'],member['scale'],bool(good),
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
        for track,S in ends.items():
            book.limit=(deadline*.47 if track=='measured 61' else deadline)-c['branch_reserve']
            try:segment(track,S)
            except (Budget,*FAIL) as err:state.setdefault('branch_errors',{})[track]=repr(err);save()
    except Budget:state['status']='scientific time limit'
    finally:
        save();print('JOINT_MOMENT_PHYSICAL_MEMBER_CARTESIAN_FINAL',
                 [(k,len(v['accepted']),len(v['trials'])) for k,v in state['tracks'].items()],
                 sum(book.calls.values()),sum(book.work.values()),state.get('branch_errors',{}),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--config',type=Path,required=True)
    p.add_argument('--inputs',nargs='+',type=Path,required=True);p.add_argument('--output',type=Path,required=True)
    a=p.parse_args();run(json.loads(a.config.read_bytes()),a.inputs,a.output)
