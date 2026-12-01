"""Continue one returned H89 Cartesian family with full-time rotation axes and actual integrable positions."""
import argparse
import json
from fractions import Fraction
from pathlib import Path
from time import perf_counter_ns
from unittest.mock import patch
import numpy as np
import r935_both_real_legs_and_directed_endpoints_of_a_new_sextic_material as native_chart
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_restore_one_frozen_projective_material_and_its_actual_cartesian_polynomials import ProjectiveWorld
from r935_ambient_projective_polar_jets_and_whole_endpoint_supports import charts
from r935_a_bounded_circular_residue_seed_on_the_projective_material import extend
from r935_positive_material_time_denominator_and_true_projective_spatial_jets import power_six,FullChart
from r935_directed_endpoints_of_both_full_material_time_numerators import FullEndpoint
from r940b_high_order_material_rotation_words_for_one_measured_spatial_germ import fit_word
from r940b_complete_positions_from_the_high_order_rotation_words_of_a_projective_sphere import ProjectedWord
from r940b_project_the_full_rotation_word_and_change_the_actual_material_axes import ClosedFit
from r940b_directed_image_moment_and_true_ends_of_a_free_rotation_word_projection import (
    free_endpoint,free_speed,image_moment,ParentSpeed)
from r940b_all_time_polynomial_estimates_on_the_selected_rotation_word_extrema import complete_time
from r940b_fit_the_actual_material_exterior_derivative_of_the_entire_rotation_word import (
    material_derivatives,curl_loss,proposals)
from r940b_sign_independent_relative_quaternion_fit_of_the_true_closed_sphere_polar_frames import solve as rational_fit
from r940b_true_spatial_and_material_updates_of_both_projected_word_legs import (
    full_rows,score,actual_steps,final_ends)


RULES=((17,37,.341),(22,49,.617),(39,81,.217))
OPT=dict(active=10,peak_weight=1.,curvature_weight=4.,ball_weight=6.,knee=.93,ball_margin=.0001,
         goal_fraction=.3,macro_margin=.008,amplitude_weight=3.,rounds=12,diameter_cells=(16,21))


def selected_branch(doc, index):
    if not 0 <= index < len(doc['branches']):
        raise ValueError('the requested spatial family is absent from the official archive')
    record=doc['branches'][index]
    if record.get('status')!='returned':
        raise ValueError('the saved spatial branch did not return')
    return index,record


def inherited_labels(record):
    turn=np.array([-1.,-1.,1.]);tags={};phases={0.,float(np.pi)}
    def keep(label,side):
        a=np.asarray(label,float)*(turn if side else 1.)
        tags[tuple(a)]=a
    for side,rows in enumerate(record['true_radius_finite_reads']):
        for row in rows:
            keep(row['curvature_label'],side)
            for x in row['ball_pair'][1:]:keep(x,side)
            for g in row.get('worst_grams',[]):keep(g['label'],side)
    for row in record['held']['phases']:
        side=row['physical_leg'];t=row['meridian_load'];phases.add(float(np.pi*t))
        keep(row['curvature_label'],side)
        for x in row['ball_pair'][1:]:keep(x,side)
        for g in row.get('worst_grams',[]):keep(g['label'],side)
    for x in record['held']['anchor']['diameter_material']:keep(x,0)
    for x in record['held']['anchor']['explicit_pair']['material_labels']:keep(x,0)
    return np.stack(list(tags.values())),np.array(sorted(phases))


def augmented_chart(world,points):
    weights=np.full(len(points),4*np.pi/len(points))
    with patch.object(native_chart,'labels',lambda *unused:(points,weights)):
        return charts(world.model,world.axis,world.modes,world.fields,(1,1,0.))


class Parent:
    def __init__(self,ch,p,a,b):
        self.chart=ch;self.p=p;self.a=a;self.b=b
    def six(self,theta):
        return FullChart(self.chart,self.p,self.a,self.b,float(theta/np.pi)).X


def measured_score(rows,ratio):
    return (max(r['eta'] for r in rows)+1.2*max(0.,max(r['curvature'] for r in rows)-1.)+
        2.*np.sqrt(max(0.,-min(r['ball_gap'] for r in rows)))+2.7*max(0.,.31-ratio))


def run(original_file,source_file,output,cfg):
    started=perf_counter_ns();io_ns=0;cost={};state={'status':'opening','cases':[],'qualification':False};saved={}
    def io(fn):
        nonlocal io_ns
        begin=perf_counter_ns()
        try:return fn()
        finally:io_ns+=perf_counter_ns()-begin
    def charge(name,fn):
        start=perf_counter_ns()
        try:return fn()
        finally:
            a=cost.setdefault(name,[0,0]);a[0]+=1;a[1]+=perf_counter_ns()-start
    def save():
        duration=perf_counter_ns()-started-io_ns
        state.update(new_exclusive_ns=duration,cost={**cost,'all other mathematical work':[1,duration-sum(v[1] for v in cost.values())]})
        def write():
            output.mkdir(parents=True,exist_ok=True)
            if saved:
                tmp=output/'candidate.tmp.npz';np.savez_compressed(tmp,**saved);tmp.replace(output/'candidate.npz')
            tmp=output/'summary.tmp';tmp.write_text(json.dumps(state,default=native,allow_nan=False,separators=(',',':'))+'\n')
            tmp.replace(output/'summary.json')
        io(write)
    try:
        original,source=io(lambda:(json.loads(original_file.read_text()),json.loads(source_file.read_text())))
        w=charge('actual underlying fixed tensor and archived Cartesian basis',lambda:ProjectiveWorld(original))
        if source['fixed_metric_sha256']!=w.digest or source['exclusive_science_ns']!=cfg['source_cost_ns']:
            raise ValueError('different physical parent or scientific receipt')
        index,old=selected_branch(source,cfg['source_selected_record'])
        if old['class_name']!=cfg['source_selected_class'] or old['accepted']!=cfg['source_selected_updates']:
            raise ValueError('the archive contains a different physical branch')
        tags,old_times=inherited_labels(old)
        grids=charge('new rules and retained physical extrema, source partners and initial diameter labels',
            lambda:[w.chart(r) for r in RULES]+[augmented_chart(w,tags)])
        world,grids=charge('all actual global scalar and tilted projective-coordinate columns',lambda:extend(w,grids))
        if list(map(tuple,source['mode_labels']))!=world.modes:
            raise ValueError('retained projective material dictionary differs')
        p=world.powers(old['parent_index'])*old['parent_polynomial_multiplier']
        a=np.asarray(old['A'],float);b=np.asarray(old['B'],float)
        body=FullEndpoint(world,list(p)+list(a),b)
        archive_exact=Fraction(old['endpoint']['lower_ratio']);archive_ratio=float(archive_exact);archive_D=old['endpoint']['diameter_upper']
        ids=np.array([i for i,(j,k,t) in enumerate(world.modes) if j<=4 and k<=5],int)
        if not len(ids):raise ValueError('no global material scalar modes')
        tids=np.arange(6)
        phases=np.unique(np.r_[old_times,np.pi*np.array([.061,.192,.406,.577,.746,.906])])
        train=np.pi*np.array([0.,.08,.27,.49,.69,.88,1.])
        def read(g,paths,tt,D):
            return full_rows(paths,g[2],tt,ids,tids,OPT,upper_D=D)
        old_paths=lambda g:[Parent(ch,p,a,b) for ch in g[:2]]
        # The two new rules, one new held rule and retained labels are read for
        # the actual new comparison. No prior parent grid is replayed.
        baseline=charge('actual parent on new physical rules and retained labeled extrema',
            lambda:[read(g,old_paths(g),phases,archive_D) for g in grids])
        oldloss=measured_score(baseline,archive_ratio)
        state.update(status='running',true_parent_run=cfg['source_run'],true_parent_sha256=cfg['source_sha256'],
            frozen_metric=w.digest,source_selected_record=index,parent_class=old['class_name'],
            source_cost_ns=cfg['source_cost_ns'],new_rules=RULES,inherited_extremal_labels=tags,
            old_radius_upper_D=archive_D,parent_metric_and_geometry_new_rules=baseline,
            old_directed_material_ratio=archive_ratio,baseline_loss=oldloss,
            actual_time_law='two conjugate physical legs, each angle pi*S5(abs(2*time-1)), identical middle two time derivatives')
        save();best=oldloss
        for case in cfg['cases']:
            order=int(case['word_order']);retain=int(case['retained_order']);lock=bool(case['fixed_outer_endpoint'])
            if not (1<=order<=6 and 0<=retain<=order):raise ValueError('inconsistent physical and rotation orders')
            scale=float(case['half_angle_clock_scale'])
            rec=dict(config=case,stage='forming position',candidate_selected=False)
            state['cases'].append(rec);save()
            try:
                sequences={};ends={};words=[]
                for g in grids:
                    for ch in g[:2]:
                        _,_,seq,_=charge('actual polar and native Taylor gradients of this physical predecessor',
                            lambda ch=ch:power_six(ch,p,a,b,order))
                        sequences[id(ch)]=seq
                        ends[id(ch)]=FullChart(ch,p,a,b,1.).X if lock else None
                sources=[(ch,sequences[id(ch)][:retain+1],ends[id(ch)]) for g in grids[:2] for ch in g[:2]]
                diagnostics=[]
                for ch,_,_ in sources:
                    axes,row=charge('fixed global rotation-word iterates from actual Taylor tangents',
                        lambda ch=ch:fit_word([y[:,1:3] for y in sequences[id(ch)]],scale,rounds=6))
                    words.append(axes);diagnostics.append(row)
                solver=charge('constrained all-time integrable position design in both moving material legs',
                    lambda:ClosedFit(sources,scale,4*order,ids))
                (loss,words,co,astep),axis_report=charge('full-axis derivative of the truly projected position residual and finite refits',
                    lambda:solver.trials(words,[.04,.16,.5,1.]))
                key='case'+str(len(state['cases'])-1)
                axis_direction=axis_report.pop('proposed_or_chosen_direction')
                saved[key+'_axis_direction']=axis_direction
                rec.update(axis_fits=diagnostics,coframe_fit=axis_report,axis_step=astep,coframe_loss=loss,stage='physical')
                if case.get('fit_positive_rational_polar',False):
                    current=[ch for ch,_,_ in sources]
                    ds=charge('native spatial derivatives of both true physical tangent frames before the positive quaternion correction',
                        lambda:[material_derivatives(ch,sequences[id(ch)],scale,ids,axis_direction,astep) for ch in current])
                    phase_ids=np.unique(np.r_[ids[:8],ids[np.linspace(0,len(ids)-1,min(10,len(ids)),dtype=int)]])
                    co,relative,qreport=charge('sign-independent relative polar rays, actual rational curl and jointly integrable full-time position fitting',
                        lambda:rational_fit(solver,[Parent(ch,p,a,b) for ch in current],words,ds,phase_ids))
                    saved[key+'_relative_quaternion_material_coefficients']=relative
                    rec['positive_rational_rotation']=qreport
                elif case.get('fit_actual_curl',False):
                    current=[ch for ch,_,_ in sources]
                    ds=charge('actual material derivatives of every global spin after the preceding spatial axis change',
                        lambda:[material_derivatives(ch,sequences[id(ch)],scale,ids,axis_direction,astep) for ch in current])
                    candidate,curl_report=charge('two full material curl rows and finite globally unit rotation banks on the same spatial fields',
                        lambda:proposals(current,words,ds,ids,[.12,.45,1.]))
                    saved[key+'_curl_generator']=curl_report.pop('coefficient_direction')
                    rec['exterior_derivative']=curl_report
                    if candidate is not None:
                        residual,new_words,rate=candidate
                        larger=charge('integrable position with the additional finite-degree material rotation bank',
                            lambda:ClosedFit(sources,scale,new_words[0].shape[1],ids))
                        v,new_loss=charge('true complete-time constrained Cartesian projection after a finite curl update',
                            lambda:larger.solve(new_words))
                        if new_loss+.15*residual<loss+.15*curl_report['old_average']:
                            words,co,loss=new_words,v,new_loss
                            rec['accepted_curl_proposal']=dict(rate=rate,projected_loss=new_loss,
                                all_time_integrated_curl_squared=residual,new_degree=words[0].shape[1])
                def build(ch,coeff):
                    return ProjectedWord(ch,sequences[id(ch)][:retain+1],scale,coeff,ends[id(ch)])
                co,history=charge('joint true full-time position increments for both material endpoints, Gram, curvature and ordered balls',
                    lambda:actual_steps(build,co,grids[:2],ids,tids,train,OPT,rounds=case.get('physical_steps',2)))
                saved[key+'_coefficients']=co;rec['physics_steps']=history;save()
                h=grids[2];paths=[build(ch,co) for ch in h[:2]]
                real_body=body if lock else free_endpoint(world,co)
                cert=charge('whole moving initial diameter and both directed material alignment components',
                     lambda:final_ends(world,h,real_body,paths,OPT))
                measured=charge('actual positions on new, independent and inherited physical sets with the true diameter upper',
                    lambda:[read(g,[build(ch,co) for ch in g[:2]],phases,cert['diameter_upper']) for g in grids])
                speed=free_speed(world,co) if not retain else ParentSpeed(world,p,a,b,scale)
                moment=charge('all azimuths of the actual changed first spatial velocity and the centered volume moment',
                            lambda:image_moment(world,speed,40))
                ratio=float(Fraction(cert['lower_ratio']));obj=measured_score(measured,ratio)
                positive=moment['positive_image_discrepancy_from_true_middle'] or bool(retain and old['inherited_initial_speed_image_witness'])
                flags=dict(retains_source_curvature= max(v['curvature'] for v in baseline)>1. or max(v['curvature'] for v in measured)<=1.,
                    retains_source_ball=min(v['ball_gap'] for v in baseline)<0. or min(v['ball_gap'] for v in measured)>=0.,
                    retains_source_certified_amplitude=archive_exact<Fraction(3,10) or Fraction(cert['lower_ratio'])>=Fraction(3,10),
                    retains_source_image_witness=not old['inherited_initial_speed_image_witness'] or positive,
                    all_examined_samples_distinct=min(v['distinct'] for v in measured)>0.)
                rec.update(stage='returned',all_diameter_and_material_checks=cert,new_physics=measured,
                    physical_moment=moment,actual_positive_image_witness=positive,previously_achieved=flags,score=obj)
                if obj<best and all(flags.values()):
                    best=obj
                    for r in state['cases']:r['candidate_selected']=False
                    rec['candidate_selected']=True;state['selected_case']=len(state['cases'])-1
                    save()
                    radius=float(np.nextafter(float(Fraction(cert['diameter_upper'])/10),np.inf))
                    try:
                        rec['complete_time_at_held_extrema']=charge('between-node polynomial bounds on actual selected held material and partners',
                            lambda:[complete_time(paths[side],[v for v in measured[2]['phase_details'] if v['leg']==side],radius)
                                    for side in (0,1)])
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                        rec['complete_time_unresolved']=repr(exc)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                rec.update(stage='unresolved',error=repr(exc))
            save()
        state.update(status='completed',new_physical_selections=int('selected_case' in state),
                     final_loss=best,whole_metric_proved=False,whole_reach_proved=False)
        save();print('ACTUAL_ROTATION_WORD_POSITIONS',state['new_physical_selections'],oldloss,best,state['new_exclusive_ns'],flush=True)
    except Exception as exc:
        state.update(status='interrupted',error=repr(exc));save();raise


if __name__=='__main__':
    q=argparse.ArgumentParser()
    for name in ('original','source','output','config'):q.add_argument('--'+name,required=True,type=Path)
    v=q.parse_args();run(v.original,v.source,v.output,json.loads(v.config.read_text()))
