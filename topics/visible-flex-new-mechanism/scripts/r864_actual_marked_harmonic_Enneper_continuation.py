"""R864 physical Hodge coordinates on the completed fixed-metric Enneper shell."""
import argparse
from pathlib import Path
import json
import time
from types import SimpleNamespace
import numpy as np
from r851_native_paid_book import aid,plain,ClockStop,save_json
from r858_book_and_completed_donor import Paid,original,adopt_compact,digest_file
from r858_frozen_metric_and_all_material_jets import freeze_coefficients
from r859_completed_r858_scientific_operands import Source
from r859_actual_frozen_Enneper_material_clock_continuation import small_svd,qualifications
from r859_canonical_numerical_Enneper_world import FastCollar,CanonicalWorld,floating_shared
from r859_exact_completed_valley_on_both_real_bottom_planes import Footprint
from r864_fixed_conformal_clock_and_radius import material
from r861_read_completed_normal_geodesic_parent import Inherited,Overlay
from r864_complete_physical_harmonic_shell_rows import Model,choose_chart,snapshots,cross_grid_material


def sources(opt,scope):
    d=Path(opt['completed_source_directory']);provider=adopt_compact(d,opt['parent'],scope['completed_r851_provider'])
    net,q0,ancestor=original(d,provider)
    r858=Source(opt['completed_r858_directory'],scope['completed_r858_artifact'],ancestor,net,q0)
    old=Inherited(opt['completed_r859_directory'],scope['completed_r859_artifact'],q0,
                  scope['R859_original_scientific_bindings'],ancestor)
    return net,q0,ancestor,r858,old


def run(req,opt,root):
    t=time.monotonic();scope=req['scope']
    net,q0,ancestor,source,old=sources(opt,scope)
    identity=dict(R859=old.id,R858=source.fp,R851=ancestor['fingerprint'],start_q=aid(old.q),
       frozen=ancestor['frozen_g'],bindings=scope['scientific_bindings'],metric_identity=scope['full_real_metric_target'])
    fresh=Paid(root,identity,opt['science_seconds']);book=Overlay(fresh,old);path=root/'checkpoint.json'
    if path.exists():
        state=json.loads(path.read_bytes())
        if state['identity']!=fresh.id:raise ValueError('incompatible R864 checkpoint')
    else:
        state=dict(identity=fresh.id,q=old.q.tolist(),q_identity=aid(old.q),level=0,iteration=0,mode=None,
                   scale=None,trust=opt['trust'],accepted=[],backtracks=[],completed_levels=[],snapshots=[],
                   next=['common positive physical elliptic form and three marked hard-ended potentials'],pending_pose=False)
    if not np.array_equal(np.asarray(state['q'])[-10:],q0[-10:]):raise ValueError('changed frozen ten coefficients')
    report=dict(identity=fresh.id,donor_851=ancestor,donor_858=source.account,donor_859=old.account,
                donor_857=scope['completed_R857'],science_operator='physical harmonic potential / original eikonal / complete coframe and twist / hard material Gram and shell',
                original_paid_J_ODE_trial_replays=0,original_native_q=aid(q0),initial_realized_q=aid(old.q))
    def save():
        save_json(path,state);save_json(root/'partial-readout.json',dict(report,current=state))
    save()
    try:
        modes=source.all_modes(book)
        knots,c,charge=book.unit('R859_numerical_image_of_all_exact_shared_source_jets',source.fp,
                                  lambda:floating_shared(net,modes))
        coef=source.get('R858_missing_structural_constants_of_original_frozen_g',source.fp)
        if coef is None:
            ni=SimpleNamespace(tail=SimpleNamespace(kind='R851'))
            coef=book.unit('R859_missing_structural_target_constants',source.fp,lambda:freeze_coefficients(ni))
        # The mathematical source and the full finite world are the same as the R859 parent's.
        # Its original identity belongs in these inherited operand keys.
        tail=FastCollar(book,old.id,opt['slope_order'],opt['slope_depth'],source)
        report['axial_source']=book.unit('R859_shared_exact_axial_parent_and_terminal_rounding',
                                         [old.id,opt['slope_depth']],tail.seam_debits)
        world=CanonicalWorld(knots,c,tail,opt['degree'],opt['design_degree']);world.initial_q=q0
        recfile=Path(opt['completed_r857_valley'])
        if digest_file(recfile)!=req['source_sha256'][str(recfile)]:raise ValueError('changed R857 outcome')
        world.footprint=Footprint(world,json.loads(recfile.read_bytes()),source)
        world.footprint.tighten_bottom(book,opt['stationary_mass_quadrature'])
        oconfig=Path(opt['completed_r859_original_configuration'])
        if digest_file(oconfig)!=req['source_sha256'][str(oconfig)]:raise ValueError('unbound original grid formula')
        report['number_of_adopted_pointwise_material_rows']=book.adopt_metric_points(
                        source,world,json.loads(oconfig.read_bytes()),q0)
        report['world_target_identity']=dict(working_frozen=aid(q0[-10:]),same_spatial_source_859=True,
            new_phase_chart_on_this_surface=True,parent_coefficient_enclosure=np.asarray(charge).tolist())
        fixed=SimpleNamespace(q=q0,design_degree=opt['design_degree'],tail=SimpleNamespace(kind='R851'))
        reference=material(book,fixed,coef,np.r_[world.knots,world.cut,.63,.74,.78,opt['original_peak_radii']],
                           opt['reference_cells'])
        report.update(true_conformal_modulus=reference['true_B'],finite_conformal_modulus=reference['B'],
                 target_area_over_2pi_enclosure=reference['area_over_2pi_bounds'],
                 true_coordinate_error=reference['max_clock_value_error'],uniform_radius_proxy_error=reference['uniform_radius_proxy_error'],
                 relative_target_length_factor_extremes=[min(a for a,b in reference['true_material_relative_length_factors_by_span']),
                                         max(b for a,b in reference['true_material_relative_length_factors_by_span'])])
        save()
        for lev in range(state['level'],len(opt['levels'])):
            settings=opt['levels'][lev]
            work,ind=[Model(book,world,coef,q0,opt,settings[k],reference) for k in ('work','independent')]
            # A candidate never donates the geometry of the original stationary/rigid pieces.
            for m in (work,ind):m.geometry(q0)
            for it in range(state['iteration'],settings['iterations']):
                q=np.asarray(state['q'],dtype=float);n=len(q)-10
                if aid(q)!=state['q_identity']:raise ValueError('modified original spatial state')
                geom,ival=work.geometry(q),ind.geometry(q)
                state.update(physical=geom['report'],independent_physical=ival['report'])
                if state['mode'] is None:
                    mode,scale,attempt=choose_chart(work,ind,q)
                    state.update(mode=mode,scale=scale,raw_chart_attempts=attempt)
                    if mode is None:
                        state['next']=['entire finite degree-one determinant unresolved on both physical grids',lev,it];save();return report
                mode,scale=state['mode'],state['scale'];wtag,itag=geom['tags'],ival['tags']
                R,_,a=work.evaluate(q,[],mode,scale,geom,wtag)
                V,_,b=ind.evaluate(q,[],mode,scale,ival,itag)
                c=cross_grid_material(work,ind,q,mode,scale)
                state.update(work=a,validation=b,same_actual_map_independent=c,next=['all spatial directions',lev,it])
                if state['pending_pose'] or not state['snapshots']:
                    state['snapshots']=snapshots(work,q,mode,scale,opt['phases'],opt['snapshot_angles'])
                    state['pending_pose']=False
                save();mat=[]
                for k in range(0,n,opt['column_block']):
                    fields=list(range(k,min(n,k+opt['column_block'])))
                    _,C,_=work.evaluate(q,fields,mode,scale,geom,wtag)
                    mat.append(C)
                key=[lev,it,aid(q),mode,scale,wtag]
                J=book.unit('R864_all_original_spatial_columns_and_every_actual_equation',key,lambda:np.column_stack(mat))
                factor=book.unit('R864_all_rows_householder_and_full_spectrum',key,lambda:small_svd(J,R))
                state['operator']=dict(J=aid(J),singular_values=factor['s'].tolist(),columns=n,rows=len(R))
                save();checks=[]
                for seed in opt['check_seeds']:
                    def check():
                        rng=np.random.default_rng(seed);dx=rng.normal(size=n);dx/=np.linalg.norm(dx)
                        data=[];h=opt['check_step']
                        for sign in (-1,1):
                            trial=q.copy();trial[:n]+=sign*h*dx;cur=work.geometry(trial)
                            row,_,_=work.evaluate(trial,[],mode,scale,cur,wtag);data.append(row)
                        fd=(data[1]-data[0])/(2*h);Jd=J@dx
                        err=float(np.linalg.norm(fd-Jd)/max(1.,np.linalg.norm(fd),np.linalg.norm(Jd)))
                        return dict(direction=dx,finite_direction=fd,all_J_direction=Jd,error=err)
                    val=book.unit('R864_independent_full_spatial_direction',key+[seed,opt['check_step']],check)
                    checks.append(val['error'])
                state['operator']['full_direction_errors']=checks
                if max(checks)>opt['operator_tolerance']:
                    state['next']=['diagnose retained full operator',lev,it];save();return report
                def step():
                    s=factor['s'];d=-(factor['Vh'].T@((s/(s*s+opt['damping']**2))*factor['rhs']))
                    return d*min(1.,state['trust']/max(1e-300,np.linalg.norm(d)))
                dx=book.unit('R864_damped_all_column_direction',key+[state['trust'],opt['damping']],step)
                accepted=False;gates=[qualifications(v['report']) for v in (geom,ival)]
                tests=list(range(opt['backtracks']))
                cand=world.footprint.candidate(book,q,state['trust'],opt['valley_lift_margin'])
                if cand.get('available') and cand['within_trust']:tests=[-1]+tests
                for bt in tests:
                    token=[lev,it,aid(q),bt]
                    if any(v['key']==token and not v['accepted'] for v in state['backtracks']):continue
                    z=q.copy()
                    if bt<0:z=np.asarray(cand['q'])
                    else:z[:n]+=dx*2.**(-bt)
                    state['next']=['full trial, independent mark, and all closed-body gates',token,aid(z)];save()
                    try:
                        g2,i2=work.geometry(z),ind.geometry(z)
                        r2,_,a2=work.evaluate(z,[],mode,scale,g2,wtag);v2,_,b2=ind.evaluate(z,[],mode,scale,i2,itag)
                        c2=cross_grid_material(work,ind,z,mode,scale)
                        newg=[qualifications(v['report']) for v in (g2,i2)]
                        guard=all(np.all(g<=np.where(o<=1.,1.,o*(1+opt['geometry_relative_slack']))+1e-12)
                                  for g,o in zip(newg,gates,strict=True))
                        footprint=g2['valley'];oldfoot=geom['valley']
                        if oldfoot['strict_ideal_inward_ball_violation'] and footprint['rho_on_unmarked_disk']:
                            guard=guard and footprint['conservative_ratio']<=oldfoot['conservative_ratio']+1e-12
                        accepted=bool(guard and np.linalg.norm(r2)<np.linalg.norm(R) and
                             np.linalg.norm(v2)<=np.linalg.norm(V)*(1+opt['independent_slack']) and c2['finite_work_chart_positive']
                             and c2['same_work_map_independent_eta']<=c['same_work_map_independent_eta']*(1+opt['peak_slack'])
                             and c2['same_work_map_independent_rms']<=c['same_work_map_independent_rms']*(1+opt['independent_slack'])
                             and b2['material']['worst_eta']<=b['material']['worst_eta']*(1+opt['peak_slack']))
                        line=dict(key=token,q=aid(z),accepted=accepted,work=a2,independent=b2,
                                  extrinsic_ratios=[g.tolist() for g in newg],both_extrinsic_guards=bool(guard),same_actual_map_independent=c2)
                    except (ArithmeticError,ValueError,FloatingPointError) as e:
                        accepted=False;line=dict(key=token,q=aid(z),accepted=False,reason=repr(e))
                    state['backtracks'].append(line)
                    if accepted:
                        state.update(q=z.tolist(),q_identity=aid(z),work=a2,validation=b2,physical=g2['report'],
                                     independent_physical=i2['report'],same_actual_map_independent=c2,iteration=it+1,snapshots=[],pending_pose=True,next=None)
                        state['accepted'].append(line);save()
                        state['snapshots']=snapshots(work,z,mode,scale,opt['phases'],opt['snapshot_angles'])
                        state['pending_pose']=False;save();break
                    save()
                if not accepted:break
            state['completed_levels'].append(lev);state.update(level=lev+1,iteration=0,mode=None,scale=None)
            save()
        state['next']=None;report['completed_schedule']=True
    except ClockStop:report['elapsed_budget']=True
    except (ValueError,FloatingPointError,ArithmeticError) as e:report['domain_or_operator_error']=repr(e)
    finally:
        report.update(new_scientific_units=fresh.new,new_scientific_seconds=fresh.cost,wall=time.monotonic()-t,
                      successor_archive_seconds=fresh.io,original_R859_members_adopted=len(old.used),
                      R858_adopted_operands=source.used,next_unstarted_unit=fresh.next,
                      elapsed_outside_original_cache_IO_and_new_exclusive_units=time.monotonic()-t-fresh.cost-fresh.io)
        save()
    return report


def main():
    cli=argparse.ArgumentParser();cli.add_argument('--request-path',required=True,type=Path)
    cli.add_argument('--config',required=True,type=Path);args=cli.parse_args()
    req=json.loads(args.request_path.read_bytes())
    if digest_file(args.config)!=req['source_sha256'][req['common_parameters']['config']]:raise ValueError('different R864 configuration')
    opt=json.loads(args.config.read_bytes());out=Path('r864-paid-state');out.mkdir(exist_ok=True)
    result=run(req,opt,out);state=json.loads((out/'checkpoint.json').read_bytes())
    save_json(out/'final.json',dict(result,current=state))
    print('R864_FINAL '+plain(dict(identity=result['identity'],current_q=state['q_identity'],accepted=len(state['accepted']),
        completed=result.get('completed_schedule',False),mode=state['mode'],work=state.get('work'),
        validation=state.get('validation'),same_actual_map_independent=state.get('same_actual_map_independent'),physical=state.get('physical'),next=state['next'],
        unstarted=result.get('next_unstarted_unit'),new_units=result['new_scientific_units'],
        seconds=result['new_scientific_seconds'],wall=result['wall'],error=result.get('domain_or_operator_error'),
        true_conformal_modulus=result.get('true_conformal_modulus'),true_target_area_over_2pi=result.get('target_area_over_2pi_enclosure'),true_material_interpolation=result.get('uniform_radius_proxy_error'),
        original_R859=result['donor_859'],original_R858=result['donor_858'],
        original_R851_units=result['donor_851']['original_final_units'],original_R857=result['donor_857'])),flush=True)


if __name__=='__main__':main()
