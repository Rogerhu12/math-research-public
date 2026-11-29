"""Solve the actual new fixed material on the two retained worlds and all 336 spatial directions."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
import time
from types import SimpleNamespace
import numpy as np
from r851_native_paid_book import aid,plain,ClockStop,save_json
from r858_book_and_completed_donor import Paid,digest_file
from r858_frozen_metric_and_all_material_jets import freeze_coefficients,one_metric
from r859_actual_frozen_Enneper_material_clock_continuation import small_svd,qualifications as original_guards
from r859_canonical_numerical_Enneper_world import FastCollar,CanonicalWorld,floating_shared
from r859_exact_completed_valley_on_both_real_bottom_planes import Footprint
from r861_complete_normal_geodesic_shell_rows import Model as RawGeometry
from r864_actual_marked_harmonic_Enneper_continuation import sources
from r864_complete_physical_harmonic_shell_rows import snapshots,cross_grid_material,choose_chart
from r871_enneper_interval_equations import union
from r879_registered_full_arclength_material import Material
from r879_true_conformal_material_reference import reference
from r879_two_completed_physical_geometry_ledgers import Original,GeometryBook
from r879_true_material_rows_and_complete_opposite_image import Model


def qualifications(rep):
    full=rep['complete_opposite_PL_witness']['lower'];D=rep['diameter_at_sampled_material_all_phases']
    return np.r_[original_guards(rep),.3*D/max(full,1.e-14)]


def choose(work,ind,q):
    k,scale,attempt=choose_chart(work,ind,q)
    if k is not None:return k,scale,attempt
    # The clamped baseline is globally increasing even if every proposed nonzero
    # harmonic correction folds. Keep its material and physical defects visible.
    k=0;s=0.
    a=work.guard(q,k,s);b=ind.guard(q,k,s)
    attempt.append(dict(winding=k,scale=s,work=a,independent=b))
    return (k,s,attempt) if a['full_numerical_degree_guard'] and b['full_numerical_degree_guard'] else (None,None,attempt)


def inspect_seed(work,ind,q):
    reports=[]
    try:
        g=work.geometry(q);reports.append(g['report'])
        f=ind.geometry(q);reports.append(f['report'])
        k,scale,attempt=choose(work,ind,q)
        if k is None:raise ValueError('full material determinant unresolved')
        a,_,first=work.evaluate(q,[],k,scale,g,g['tags'])
        b,_,last=ind.evaluate(q,[],k,scale,f,f['tags'])
        same=cross_grid_material(work,ind,q,k,scale)
        h=np.maximum(qualifications(g['report']),qualifications(f['report']))
        eta=max(first['material']['worst_eta'],last['material']['worst_eta'],same['same_work_map_independent_eta'])
        return dict(available=True,q=aid(q),winding=k,scale=scale,attempts=attempt,
                    work=first,independent=last,same_work_chart=same,physical=[g['report'],f['report']],
                    rank=[int(np.count_nonzero(h>1)),float(np.max(h)),float(eta),float(np.linalg.norm(a)+np.linalg.norm(b))])
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
        return dict(available=False,q=aid(q),reason=repr(exc),physical=reports)


def run(req,opt,root):
    t=time.monotonic();scope=req['scope']
    net,q0,ancestor,source,old=sources(opt,scope)
    donors=[Original(Path('r879-completed-r'+s),s) for s in ('861','864')]
    primary=donors[1];material_root=Path('r879-completed-r877')
    input_record=json.loads((material_root/'complete-transfer.json').read_bytes())
    p=json.loads((material_root/'selected-original-material-primitives.json').read_bytes())
    identity=dict(primary_material=input_record['native'],parent_inputs=[d.identity for d in donors],
       start_fields=[aid(d.q) for d in donors],R859=old.id,R858=source.fp,R851=ancestor['fingerprint'],
       spatial_source_frozen=ancestor['frozen_g'],new_metric=p['design']['new_material'],bindings=scope['scientific_bindings'])
    fresh=Paid(root,identity,opt['science_seconds']);book=GeometryBook(fresh,donors,old)
    path=root/'checkpoint.json'
    state=json.loads(path.read_bytes()) if path.exists() else dict(identity=fresh.id,seeds=[],q=None,q_identity=None,
           level=0,iteration=0,mode=None,scale=None,trust=opt['trust'],accepted=[],backtracks=[],completed_levels=[],
           snapshots=[],next=['measure both retained actual shapes on the new material'],pending_pose=False)
    if state['identity']!=fresh.id or any(not np.array_equal(d.q[-10:],q0[-10:]) for d in donors):
        raise ValueError('different original spatial sources')
    report=dict(identity=fresh.id,donor_851=ancestor,donor_858=source.account,donor_859=old.account,donor_857=scope['completed_R857'],
       complete_parent_861=donors[0].provider,complete_parent_864=primary.provider,
       complete_R877=input_record,continuous_whole_shell_proved=False)
    def save():
        save_json(path,state);save_json(root/'partial-readout.json',dict(report,current=state))
    save()
    try:
        modes=source.all_modes(book)
        knots,c,charge=book.unit('R859_numerical_image_of_all_exact_shared_source_jets',source.fp,lambda:floating_shared(net,modes))
        coef=source.get('R858_missing_structural_constants_of_original_frozen_g',source.fp)
        if coef is None:coef=book.unit('R859_missing_structural_target_constants',source.fp,
              lambda:freeze_coefficients(SimpleNamespace(tail=SimpleNamespace(kind='R851'))))
        tail=FastCollar(book,old.id,opt['slope_order'],opt['slope_depth'],source)
        book.unit('R859_shared_exact_axial_parent_and_terminal_rounding',[old.id,opt['slope_depth']],tail.seam_debits)
        world=CanonicalWorld(knots,c,tail,opt['degree'],opt['design_degree']);world.initial_q=q0
        valley=Path(opt['completed_r857_valley'])
        if digest_file(valley)!=req['source_sha256'][str(valley)]:raise ValueError('different original valley')
        world.footprint=Footprint(world,json.loads(valley.read_bytes()),source)
        world.footprint.tighten_bottom(book,opt['stationary_mass_quadrature'])
        w=SimpleNamespace(q=q0,design_degree=4,tail=SimpleNamespace(kind='R851'))
        def original_outer(a,b):
            kind='R861_fixed_material_point_speed_and_radius' if a==b else 'R861_positive_true_arc_increment_and_radius_range'
            key=[aid(q0[-10:]),float(a)] if a==b else [aid(q0[-10:]),float(a),float(b)]
            for donor in reversed(donors):
                if Q.from_float(float(a))==a and Q.from_float(float(b))==b:
                    val=donor.fetch(kind,key)
                    if val is not None:return [union(Q.from_float(float(x)),Q.from_float(float(y))) for x,y in val]
            m,D=one_metric(w,coef,a,b,'binary_source_lift')
            return [union(Q(np.asarray(v.lo).item()),Q(np.asarray(v.hi).item())) for v in (m,D)]
        law=Material(p['design'],[(Q(a),Q(b),z) for a,b,z in p['first']],p['right'],original_outer)
        ref=reference(book,law,np.r_[world.knots,world.cut,.63,.74,.78,opt['original_peak_radii']],opt['reference_cells'])
        report.update(true_modulus=ref['true_B'],new_central_length=p['design']['new_central_length'],
             target_area=ref['area_over_2pi_bounds'],material_relative_ranges=ref['true_material_relative_length_factors_by_span'])
        if state['q'] is None:
            lev=opt['levels'][0]
            work,ind=[Model(book,world,coef,q0,opt,lev[k],ref,law,primary) for k in ('work','independent')]
            for m in (work,ind):RawGeometry.geometry(m,q0)
            for d in donors[len(state['seeds']):]:
                read=inspect_seed(work,ind,d.q)
                read=book.unit('R879_complete_both_grid_new_material_and_closed_body_warm_field',[d.identity,aid(d.q)],
                               lambda:read)
                state['seeds'].append(read);save()
            choices=[i for i,v in enumerate(state['seeds']) if v['available']]
            if not choices:
                state['next']=None;report['completed_warm_domain_diagnosis']=True;save();return report
            index=min(choices,key=lambda i:state['seeds'][i]['rank'])
            seed=donors[index];row=state['seeds'][index]
            state.update(q=seed.q.tolist(),q_identity=aid(seed.q),mode=row['winding'],scale=row['scale'],seed_case=seed.case)
            save()
        for lev in range(state['level'],len(opt['levels'])):
            settings=opt['levels'][lev]
            work,ind=[Model(book,world,coef,q0,opt,settings[k],ref,law,primary) for k in ('work','independent')]
            # A candidate never donates the geometry of the original stationary/rigid pieces.
            for m in (work,ind):RawGeometry.geometry(m,q0)
            for it in range(state['iteration'],settings['iterations']):
                q=np.asarray(state['q'],dtype=float);n=len(q)-10
                if aid(q)!=state['q_identity']:raise ValueError('modified original spatial state')
                geom,ival=work.geometry(q),ind.geometry(q)
                state.update(physical=geom['report'],independent_physical=ival['report'])
                if state['mode'] is None:
                    mode,scale,attempt=choose(work,ind,q)
                    state.update(mode=mode,scale=scale,raw_chart_attempts=attempt)
                    if mode is None:
                        state['next']=['entire finite degree-one determinant unresolved on both physical grids',lev,it];save();return report
                mode,scale=state['mode'],state['scale'];wtag,itag=geom['tags'],ival['tags']
                R,_,a=work.evaluate(q,[],mode,scale,geom,wtag)
                V,_,b=ind.evaluate(q,[],mode,scale,ival,itag)
                c=cross_grid_material(work,ind,q,mode,scale)
                state.update(work=a,validation=b,same_actual_map_independent=c,next=['all spatial directions',lev,it])
                if state['pending_pose'] or not state['snapshots']:
                    state['snapshots']={tag:snapshots(model,q,mode,scale,opt['phases'],opt['snapshot_angles']) for tag,model in (('work',work),('independent',ind))}
                    state['pending_pose']=False
                save();mat=[]
                for k in range(0,n,opt['column_block']):
                    fields=list(range(k,min(n,k+opt['column_block'])))
                    _,C,_=work.evaluate(q,fields,mode,scale,geom,wtag)
                    mat.append(C)
                key=[lev,it,aid(q),mode,scale,wtag]
                J=book.unit('R879_all_original_spatial_columns_and_every_actual_equation',key,lambda:np.column_stack(mat))
                factor=book.unit('R879_all_rows_householder_and_full_spectrum',key,lambda:small_svd(J,R))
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
                    val=book.unit('R879_independent_full_spatial_direction',key+[seed,opt['check_step']],check)
                    checks.append(val['error'])
                state['operator']['full_direction_errors']=checks
                if max(checks)>opt['operator_tolerance']:
                    state['next']=['diagnose retained full operator',lev,it];save();return report
                def step():
                    s=factor['s'];d=-(factor['Vh'].T@((s/(s*s+opt['damping']**2))*factor['rhs']))
                    return d*min(1.,state['trust']/max(1e-300,np.linalg.norm(d)))
                dx=book.unit('R879_damped_all_column_direction',key+[state['trust'],opt['damping']],step)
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
                        state['snapshots']={tag:snapshots(model,z,mode,scale,opt['phases'],opt['snapshot_angles']) for tag,model in (('work',work),('independent',ind))}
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
                      original_physical_names_read={d.case:len(d.used) for d in donors},old_complete_counts=[d.provider['native_units'] for d in donors],
                      elapsed_outside_original_cache_IO_and_new_exclusive_units=time.monotonic()-t-fresh.cost-fresh.io)
        save()
    return report


def main():
    cli=argparse.ArgumentParser();cli.add_argument('--request-path',required=True,type=Path)
    cli.add_argument('--config',required=True,type=Path);args=cli.parse_args()
    req=json.loads(args.request_path.read_bytes())
    if digest_file(args.config)!=req['source_sha256'][req['common_parameters']['config']]:raise ValueError('different R879 configuration')
    opt=json.loads(args.config.read_bytes());out=Path('r879-paid-state');out.mkdir(exist_ok=True)
    result=run(req,opt,out);state=json.loads((out/'checkpoint.json').read_bytes())
    save_json(out/'final.json',dict(result,current=state))
    print('R879_FINAL '+plain(dict(identity=result['identity'],current_q=state['q_identity'],accepted=len(state['accepted']),
        current_stage=state['level'],completed=result.get('completed_schedule',False),next=state['next'],
        first_unstarted=result.get('next_unstarted_unit'),error=result.get('domain_or_operator_error'),
        work=state.get('work'),validation=state.get('validation'),physical=state.get('physical'),
        independent_physical=state.get('independent_physical'),new_units=result['new_scientific_units'],
        new_exclusive_seconds=result['new_scientific_seconds'],parents=result['old_complete_counts'],
        warm_candidates=[dict(q=z['q'],available=z['available'],rank=z.get('rank')) for z in state['seeds']],
        continuous_whole_shell_proved=False)),flush=True)

if __name__=='__main__':main()
