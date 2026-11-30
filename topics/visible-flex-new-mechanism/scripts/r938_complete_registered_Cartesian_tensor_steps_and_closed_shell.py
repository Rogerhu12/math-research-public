"""Take real Cartesian spectral steps after registration and test the retained complete four-chart shell."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile
import numpy as np
from r851_native_paid_book import aid,ClockStop
from r938_take_whole_shell_steps_in_both_registered_cartesian_angle_fields import (
    ROOT,setup,read,selected,prepare,actual_material,operator,save_json,ID,full_ring_operators,
    identical_stationary_blocks,same_input_observers,signed_contacts,stable_segments,driver,make_models,good,summary)
from r938_constant_positive_phase_witness_rows_and_complete_retests import renew,ConstantCandidate
from r938_signed_radial_terms_at_attained_registered_bridge_labels import breakdown
from r938_actual_four_grid_curvatures_and_ordered_ball_pairs_at_retained_marks import collect as real_geometry
from r938_whole_shell_steps_on_two_hard_end_Cartesian_fields import receive as earlier_controls,observe_full
from r938_postregistered_cartesian_fields_on_both_complete_bridges import Candidate,M,SIZE,WORLD
from r938_actual_registered_convex_upper_and_polar_lower_tensor_cuts import dataset,changed,primal_measure,convex_direction
from r938_ordered_real_shell_support_variations_after_material_registration import operands


def receive(path,cfg):
    spec=cfg['parent'];archive=path.read_bytes()
    if len(archive)!=spec['bytes'] or sha256(archive).hexdigest()!=spec['sha256']:raise ValueError('different spatial parent')
    with ZipFile(BytesIO(archive)) as f:
        def obj(name):
            paths=[s for s in f.namelist() if s.rsplit('/',1)[-1]==name]
            if len(paths)!=1:raise ValueError('missing single physical parent operand '+name)
            return f.read(paths[0])
        state=json.loads(obj('hard-end-single-clock.json'))
        from r938_hard_end_cartesian_fields_with_one_positive_clock import VERSION
        if state['input_world']!=VERSION or state['material']!=ID:raise ValueError('different reference field or metric')
        if 'retained_raw_q' not in state or 'final_orbit' not in state:raise ValueError('no fully measured retained orbit pair')
        z=np.asarray(state['retained_raw_q'],float);grids=[]
        for i in (0,1):
            with np.load(BytesIO(obj('hard-end-whole-orbit-'+str(i)+'.npz')),allow_pickle=False) as d:
                report=state['final_orbit'][i]
                if (not np.array_equal(d['q'],z) or aid(d['t'])!=report['true_radial_labels']
                    or aid(d['phi'])!=report['angular_labels']):raise ValueError('inconsistent retained orbit')
                grids.append(dict(vertices=d['vertices'],faces=d['faces'],piece=d['labels'],t=d['t'],phi=d['phi'],stats=report))
        if aid(z)['sha256']!=cfg['parent_q_sha256']:raise ValueError('unexpected last measured spatial vector')
        return z,grids,state['new_trial_whole'],dict(prior_world=VERSION,whole_accepted=state.get('whole_accepted'),
                           stored_worst={key:state.get(key) for key in ('new_base_worst','new_trial_worst')},
                           initial_q=state['initial_q'],new_base_whole=state['new_base_whole'],
                           cone_finite_deviation=state['finite_cone_vs_developed_source'],
                           operation='continue the physically identical retained baseline before new spatial corrections',parent_q=aid(z))


def compact_previous(report):
    if not report:return None
    old=dict(geometry=np.asarray(report['gates'],float),eta=np.asarray(report['eta'],float),rms=np.asarray(report['rms'],float))
    if old['eta'].shape!=(4,) or old['rms'].shape!=(4,) or not all(np.isfinite(v).all() for v in old.values()):
        raise ValueError('incomplete original four-grid result')
    return old


def solve(parent,old90,req,cfg,job,out):
    z,grids,report,prior=receive(parent,job)
    req['scope']['active_spatial_input']=WORLD;req['scope']['active_metric_variant']=ID
    opening={};res=dict(world=WORLD,fixed_material=ID,previous=prior,base_q=aid(z),base_coefficients=z.tolist(),
                         rounds=[],whole_accepted=[],continuous_qualification=False,correction=np.zeros(SIZE).tolist())
    def save(stage):
        res['stage']=stage
        if 'fresh' in opening:res.update(new_units=opening['fresh'].new,new_exclusive_seconds=opening['fresh'].cost)
        save_json(out/'registered-correction-state.json',res)
    try:
        host=setup(req,cfg,ROOT,opening);physical=prepare(host)
        method,sign=cfg['shoulder_constructions'][0];width,offset=cfg['transition_widths_and_six_start_offsets'][0]
        port=Candidate(host,physical,method,sign,cfg['cone_radial_cells'],cfg['angular_control_nodes'],
                        cfg['positive_length_nodes'],width,cfg['radius'],offset)
        co=np.zeros(SIZE);port.set_correction(co)
        zold,_,_=earlier_controls(old90)
        oldport=ConstantCandidate(host,physical,method,sign,cfg['cone_radial_cells'],cfg['angular_control_nodes'],cfg['positive_length_nodes'],width,cfg['radius'],offset)
        level=cfg['levels'][0];models=make_models(host,cfg,level)
        _,base_geom=host.book.unit('R938_original_curvature_and_normal_ball_witnesses_at_actual_initial_single_field',
            [WORLD,port.port_id,aid(prior['initial_q']),job['parent']['sha256']],lambda:real_geometry(port,np.asarray(prior['initial_q']),models,cfg,prior['new_base_whole'],'base'))
        res['initial_single_geometry_replay']=base_geom
        save(['parent geometry marks read',aid(z)])
        save(['build original registered physical tensor operands',aid(co)])
        base_data=[]
        for j in (0,1):
            for arm in (0,1):
                key=[WORLD,port.uncorrected_port_id,aid(z),j,arm]
                base_data.append(host.book.unit('R938_registered_Cartesian_base_two_column_fields_and_real_trial_basis',
                                                key,lambda j=j,arm=arm:dataset(port,z,j,arm)))
        def measured(co):
            return [primal_measure(g,changed(g,co)) for g in base_data]
        res['initial_measured']=measured(co)
        def split(co):
            obs=host.book.unit('R938_signed_radial_components_at_old_and_new_attained_material_labels',
                 [WORLD,port.port_id,aid(z),aid(zold)],lambda:breakdown(port,z,oldport,zold,measured(co),prior['stored_worst']))
            print('R938_RADIAL_COMPONENTS',json.dumps([{'s':a['arclength'],'material_phi':a['material_phi'],'vectors':a['terms'],'signed_Gram':a['normalized_Gram'],'verified':a['confirmed_for_physical_world']} for a in obs['same_registered_labels_in_current_surface']]),flush=True)
            return obs
        res['initial_radial_comparison']=split(co);save(['identify true contact and orbital directions'])
        def whole(when):
            dest=out/when;dest.mkdir(exist_ok=True)
            level=cfg['levels'][0];settings=[level[m] for m in ('work','independent')]
            models=make_models(host,cfg,level)
            result,marks=observe_full(dest,host,models,settings,port,z,cfg,save)
            save_json(dest/'complete-observations.json',dict(summary=summary(result),worst_marks=marks))
            return result
        original=compact_previous(report)
        if original is not None:res['previous_whole']=report
        for it in range(job['spatial_rounds']):
            port.set_correction(co);base=[dict(g,A=changed(g,co)) for g in base_data]
            prev=measured(co)
            guards=[];phys=[];row=dict(round=it,source=aid(co),previous_local=prev,trials=[]);res['rounds'].append(row)
            for j,gr in enumerate(grids):
                extra,obs=operands(port,z,gr,job['sampled_yaw_for_local_contact_rows'],cfg['radius'],job['contact_rows_per_group'])
                guards.extend(extra);phys.append(obs)
            row['physical_supports']=phys
            current=report if it==0 else res['whole_accepted'][-1]['whole']
            more,contact=host.book.unit('R938_generalized_normal_curvature_and_both_contact_rows_at_the_actual_whole_grid',
                [WORLD,port.port_id,aid(z),job['parent']['sha256']],lambda:real_geometry(port,z,models,cfg,current,'trial'))
            guards.extend(more);row['actual_full_grid_geometry_marks']=contact
            peak=max((y['curvatures'][0] for y in contact),key=lambda y:y['tau_abs_k'])
            print('R938_ACTUAL_CURVATURE_MARK',json.dumps(peak),flush=True)
            save(['polar spectral cuts',it,aid(co)])
            def build():
                p,details=convex_direction(base,co,guards,job['trust'],job)
                return dict(step=p,details=details)
            proposal=host.book.unit('R938_joint_registered_Cartesian_full_basis_convex_support_step',
                            [WORLD,port.port_id,aid(z),it,job['trust'],job['cut_rounds'],job['cuts_per_group']],build)
            d=proposal['step'];row['proposal']=proposal['details']
            np.savez_compressed(out/('registered-direction-'+str(it)+'.npz'),base_q=z,current=co,proposal=d)
            if np.max(abs(d))<1.e-11:row['reason']='no measured improvement in this trust box';break
            accepted=False
            for back in range(cfg['backtracks']):
                h=2.**-back;y=co+h*d;meter=measured(y)
                oldpeak=max(v['peak'] for v in prev);newpeak=max(v['peak'] for v in meter)
                strict_strain=newpeak<oldpeak-1.e-10
                requested_floor=row['proposal']['orientation_reference_floors']
                floor_ok=all(v['min_singular']>=f-1.e-10 for v,f in zip(meter,requested_floor,strict=True))
                score_ok=(floor_ok and newpeak<=1.002*oldpeak and all(v['rms']<=p['rms']*1.002+1.e-10 for v,p in zip(meter,prev,strict=True)))
                rec=dict(back=back,coordinates=aid(y),raw_checks=bool(score_ok),measured=meter);row['trials'].append(rec)
                if not score_ok and back>0:continue
                port.set_correction(y)
                try:
                    fresh=[host.book.unit('R938_complete_true_marked_orbit_after_postregistration',
                           [port.port_id,aid(z),j,aid(g['t']),aid(g['phi'])],lambda g=g:renew(port,z,g))
                           for j,g in enumerate(grids)]
                except (ArithmeticError,ValueError,FloatingPointError) as e:
                    rec['geometry_error']=repr(e);continue
                ratios=[Q(g['stats']['PL_ratio_lower']) for g in fresh]
                rec['two_true_orbit_ratio_lower']=[str(x) for x in ratios]
                orbit_ok=all(x>=min(Q(3,10),Q(old['stats']['PL_ratio_lower'])) for x,old in zip(ratios,grids,strict=True))
                rec['two_orbit_guards']=bool(orbit_ok)
                if not orbit_ok and back>0:continue
                # Compare actual tensor evaluation with the additive predictor on all selected nodes,
                # including independent material angles not used by the original raw inverse.
                err=[]
                for g in base_data:
                    actual=dataset(port,z,g['grid'],g['arm'])['A'];pred=changed(g,y)
                    err.append(float(np.max(abs(actual-pred))))
                rec['complete_registered_tensor_agreement']=err
                if not np.isfinite(err).all() or max(err)>2.e-7:raise ArithmeticError('affine tensor and actual corrected geometry disagree')
                if original is None:
                    port.set_correction(co);original=whole('new-baseline');res['previous_whole']=summary(original)
                    port.set_correction(y)
                save(['entire closed physical trial',it,back,aid(y)])
                trial=whole('whole-'+str(it)+'-'+str(back));rec['whole']=summary(trial)
                rec['all_original_gates']=bool(good(trial,original,cfg))
                geometry_gain=float(max(trial['geometry']))<float(max(original['geometry']))-1.e-8
                rec['strict_sampled_metric_gain']=bool(strict_strain);rec['strict_worst_physical_gain']=bool(geometry_gain)
                if not (score_ok and orbit_ok and rec['all_original_gates'] and (strict_strain or geometry_gain)):continue
                co=y.copy();grids=fresh;original=trial;accepted=True;res['correction']=co.tolist()
                res['whole_accepted'].append(dict(round=it,base_q=aid(z),correction=aid(co),whole=summary(trial)))
                break
            print('R938_POSTREGISTERED_STEP',it,'accepted',accepted,'trials',len(row['trials']),flush=True)
            save(['after full-shell check',it,aid(co)])
            if not accepted:break
        port.set_correction(co)
        if res['whole_accepted']:res['final_radial_comparison']=split(co)
        res['final_measured']=measured(co);res['current_corrected_mesh_reports']=[g['stats'] for g in grids]
        for j,g in enumerate(grids):
            np.savez_compressed(out/('postregistered-orbit-'+str(j)+'.npz'),base_q=z,correction=co,
                               vertices=g['vertices'],faces=g['faces'],labels=g['piece'],t=g['t'],phi=g['phi'])
        res['complete']=True;save(None)
    except ClockStop:
        res['clock_limit']=True;save(opening['fresh'].next)
    except Exception as e:
        res['error']=repr(e);save(res.get('stage'));raise
    finally:
        print('R938_POSTREGISTERED_COMPLETE',json.dumps({k:res.get(k) for k in
            ('complete','clock_limit','new_units','new_exclusive_seconds','whole_accepted','error')}),flush=True)


def main():
    p=argparse.ArgumentParser()
    for k in ('parent','old90','config','request','schedule'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();job=read(a.schedule)
    for k,v in job['source_sha256'].items():
        if sha256(Path(k).read_bytes()).hexdigest()!=v:raise ValueError('different source '+k)
    if job['fixed_material']!=ID or job['world']!=WORLD:raise ValueError('wrong material or physical basis')
    out=Path('r938-postregistered-cartesian-shell');out.mkdir(exist_ok=True);save_json(Path('selected-actual-ray.json'),selected())
    with actual_material(out),operator(out),full_ring_operators(),identical_stationary_blocks(),same_input_observers([]),signed_contacts([]),stable_segments([]),driver.checkpoints():
        solve(a.parent,a.old90,read(a.request),read(a.config),job,out)


if __name__=='__main__':main()
