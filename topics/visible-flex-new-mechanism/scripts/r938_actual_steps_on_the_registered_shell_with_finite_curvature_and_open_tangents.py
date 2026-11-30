"""Resume the registered closed shell with finite-curvature cones and original labeled-geometry retests."""
import argparse
import json
from fractions import Fraction as Q
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
import numpy as np
from r851_native_paid_book import aid,ClockStop
from r938_take_whole_shell_steps_in_both_registered_cartesian_angle_fields import (
    ROOT,setup,read,selected,prepare,actual_material,operator,save_json,ID,full_ring_operators,
    identical_stationary_blocks,same_input_observers,signed_contacts,stable_segments,driver,make_models,good,summary)
from r938_whole_shell_steps_on_two_hard_end_Cartesian_fields import observe_full
from r938_constant_positive_phase_witness_rows_and_complete_retests import renew
from r938_postregistered_cartesian_fields_on_both_complete_bridges import WORLD,SIZE
from r938_compact_registered_tangent_and_normal_two_jet_repairs import Candidate
from r938_material_rectangle_rank_and_transition_checks_for_actual_repairs import select as select_repairs
from r938_actual_registered_convex_upper_and_polar_lower_tensor_cuts import dataset
from r938_complete_registered_Cartesian_tensor_steps_and_closed_shell import receive as single,compact_previous
from r938_actual_four_grid_curvatures_and_ordered_ball_pairs_at_retained_marks import collect,six_columns
from r938_ordered_real_shell_support_variations_after_material_registration import operands
from r938_registered_spatial_step_under_finite_principal_curvature_cones import physical_frames,cuts,evaluate
from r938_finite_curvature_and_ordered_ball_polynomials_for_registered_Cartesian_steps import (curvature_line,ball_line,sign_table,affine,minus,times,dot,factor,rat)


def read_parent(single_path,previous_path,job):
    z,base,previous,prior=single(single_path,job['single_request'])
    data=previous_path.read_bytes();spec=job['parent']
    if len(data)!=spec['bytes'] or sha256(data).hexdigest()!=spec['sha256']:raise ValueError('different registered 432 parent')
    with ZipFile(BytesIO(data)) as arc:
        def member(name):
            found=[path for path in arc.namelist() if path.rsplit('/',1)[-1]==name]
            if len(found)!=1:raise ValueError('missing unique original '+name)
            return arc.read(found[0])
        stored=json.loads(member('registered-correction-state.json'))
        if stored['base_q']!=aid(z) or stored['world']!=WORLD or stored['fixed_material']!=ID:
            raise ValueError('different represented shape or target tensor')
        vec=np.array(stored['correction'],float).reshape(SIZE)
        whole=stored['whole_accepted'][-1]['whole'] if stored['whole_accepted'] else previous
        grids=base;recover_mesh=True
        if stored.get('complete'):
            grids=[]
            for j in (0,1):
                with np.load(BytesIO(member('postregistered-orbit-'+str(j)+'.npz')),allow_pickle=False) as g:
                    if not np.array_equal(z,g['base_q']) or not np.array_equal(vec,g['correction']):raise ValueError('different spatial vector')
                    st=stored['current_corrected_mesh_reports'][j]
                    if aid(g['t'])!=st['true_radial_labels'] or aid(g['phi'])!=st['angular_labels']:raise ValueError('different fixed labels')
                    grids.append(dict(vertices=g['vertices'],faces=g['faces'],piece=g['labels'],t=g['t'],phi=g['phi'],stats=st))
            recover_mesh=False
        saved=None;marks=None
        for row in reversed(stored['rounds']):
            if row['source']==aid(vec) and 'actual_full_grid_geometry_marks' in row:
                saved=row['actual_full_grid_geometry_marks'];break
        return z,vec,grids,whole,saved,recover_mesh,dict(complete=stored.get('complete'),error=stored.get('error'),
              previous_new_units=stored.get('new_units'),previous_new_seconds=stored.get('new_exclusive_seconds'),
              previous_whole_accepted=stored.get('whole_accepted'),received_archived_geometry_marks=saved is not None)


def finite_lines(port,frames,rows,d,h,tau,curvature_ratio,out):
    tube=[];chords=[]
    for f in sorted(frames,key=lambda f:-f['source']['tau_abs_k'])[:4]:
        m=f['source'];Y=np.array(m['raw_six']);delta=f['coefficients']@d
        cap=curvature_ratio*f['scale']/tau
        poly=curvature_line(Y,delta,cap)
        tube.append(dict(label=[m['material_time'],m['material_phi']],threshold=float(cap),
                         point=sign_table(poly,h,h,0),interval=sign_table(poly,0.,h,2)))
    for row in rows:
        phase=row['phase'];R=np.array([[np.cos(phase),-np.sin(phase),0.],[np.sin(phase),np.cos(phase),0.],[0.,0.,1.]])
        for rec in row['ordered_balls']:
            i,j=rec['source'],rec['target']
            dy=(R@(six_columns(port,j['material_time'],j['material_phi'])[0]@d)) if j['piece']==1 else np.zeros(3)
            ch=np.array(j['xyz'])-np.array(i['xyz']);sq=ch@ch
            if sq==0:
                chords.append(dict(source=i['native_address'],target=j['native_address'],coincident=True));continue
            old=abs(2*tau*(np.array(i['normal'])@ch)/sq);cap=max(1.,float(old)*1.00001)
            if i['piece']==1:
                X=np.asarray(i['raw_six'])@R.T;X[0]=i['xyz']
                Dx=(six_columns(port,i['material_time'],i['material_phi'])@d)@R.T
                poly=ball_line(X,Dx,j['xyz'],dy,tau,cap)
            else:
                A=affine(i['xyz'],np.zeros(3));B=affine(j['xyz'],dy)
                dx=[minus(b,a) for a,b in zip(A,B,strict=True)]
                distance=dot(dx,dx);projection=dot([[rat(n)] for n in i['normal']],dx)
                poly=dict(chord_squared=distance,both_signed_ball_tests=minus(
                    factor(rat(cap)**2,times(distance,distance)),factor(4*rat(tau)**2,times(projection,projection))))
            chords.append(dict(source=i['native_address'],target=j['native_address'],threshold=cap,
                               point=sign_table(poly,h,h,0),interval=sign_table(poly,0.,h,1)))
    save_json(out,dict(finite_coordinates=True,curvature=tube,balls=chords,required_for_whole_trial=False))


def solve(single_parent,previous,req,cfg,job,out):
    z,c,grids,prior,saved,reopen,receipt=read_parent(single_parent,previous,job)
    req['scope']['active_spatial_input']=WORLD;req['scope']['active_metric_variant']=ID
    book={};result=dict(world=WORLD,fixed_material=ID,previous=receipt,base_q=aid(z),correction=c.tolist(),
                        initial_geometry=prior,rounds=[],whole_accepted=[],continuous_qualification=False)
    def save(stage):
        result['stage']=stage
        if 'fresh' in book:result.update(new_units=book['fresh'].new,new_exclusive_seconds=book['fresh'].cost)
        save_json(out/'finite-curvature-shell-state.json',result)
    try:
        host=setup(req,cfg,ROOT,book);domain=prepare(host)
        method,sign=cfg['shoulder_constructions'][0];width,offset=cfg['transition_widths_and_six_start_offsets'][0]
        port=Candidate(host,domain,method,sign,cfg['cone_radial_cells'],cfg['angular_control_nodes'],cfg['positive_length_nodes'],width,cfg['radius'],offset)
        tau=cfg['radius'];port.set_correction(c)
        if reopen:grids=[renew(port,z,g) for g in grids]
        level=cfg['levels'][0];settings=[level[k] for k in ('work','independent')];models=make_models(host,cfg,level)
        original=compact_previous(prior);parent_archived=saved
        # The non-polar candidate may turn its target normal out of the old tangent plane.
        # Preserve the actual registered corrections and measure the whole transition neighborhoods.
        if parent_archived is None:
            _,parent_archived=collect(port,z,models,cfg,prior,'base')
        save(['original full geometry, independent transition grids and tangent rank',aid(c)])
        repairs,screen=select_repairs(port,z,parent_archived,models,cfg,job)
        save_json(out/'all-transition-rank-and-curvature-comparisons.json',screen)
        result['repair_comparisons']=[];result['retained_patches']=[]
        for pick in repairs:
            row=screen[pick['index']]
            print('R938_MATERIAL_RANK_AND_CONDITION',json.dumps(dict(labels=row['center_labels'],support=row['support'],
                  tilt=row['tilt'],fraction=row['alpha'],baseline=[v for v in row['baseline'] if v.get('loop')],
                  proposed=[v for v in row['trial'] if v.get('loop')])),flush=True)
        for rno,rec in enumerate(repairs):
            port.set_patches(rec['patches']);local=screen[rec['index']]
            res=dict(index=rec['index'],score=rec['score'],patches=rec['patches'],
                     support=local['support'],tilt=local['tilt'],alpha=local['alpha'],
                     original_curvature_ratio=local['original_curvature_ratio'],
                     transition_curvature_ratio=local['support_curvature_ratio'],
                     sampled_rank_index=local['well_sampled_nonzero_degree_hint'])
            result['repair_comparisons'].append(res)
            save(['complete compact two-jet repair',rno,rec['index']])
            try:
                trial_mesh=[renew(port,z,g) for g in grids]
                dest=out/('whole-compact-'+str(rno));dest.mkdir(exist_ok=True)
                observed,marks=observe_full(dest,host,models,settings,port,z,cfg,save)
            except (ArithmeticError,ValueError,FloatingPointError) as err:
                res['domain_error']=repr(err);continue
            ratios=[Q(g['stats']['PL_ratio_lower']) for g in trial_mesh]
            res['two_orbit_lower']=[str(x) for x in ratios];res['whole']=summary(observed)
            ok=all(v>=min(Q(3,10),Q(old['stats']['PL_ratio_lower'])) for v,old in zip(ratios,grids,strict=True))
            res['original_four_chart_comparison']=bool(good(observed,original,cfg))
            # The discrete boundary degree is advisory. The interior/transition measurement
            # and original geometry gates control retention of the complete physical surface.
            local_gain=local['support_curvature_ratio']<=1.00001 and local['original_curvature_ratio']<1.
            if (ok and local_gain and res['original_four_chart_comparison'] and
                     float(max(observed['geometry']))<float(max(original['geometry']))-1.e-8):
                result['retained_patches']=rec['patches'];prior=res['whole'];original=observed;grids=trial_mesh
                result['whole_accepted'].append(dict(kind='compact corrected two-jet field',candidate=rno,whole=prior))
                parent_archived=None;break
        port.set_patches(result['retained_patches'])
        print('R938_REGISTERED_SUPPORT_TRIALS',json.dumps([{'score':x['score'],'actual_whole':x.get('whole',{}).get('rank'),'error':x.get('domain_error')} for x in result['repair_comparisons']]),flush=True)
        save(['finite curvature and metric step',aid(c)])
        for n in range(job['spatial_rounds']):
            port.set_correction(c)
            data=[dataset(port,z,j,k) for j in (0,1) for k in (0,1)]
            guards=[];phase_data=[]
            # Geometry is recomputed here only for new vector rows. Saved marks are consumed
            # directly when present and used as the actual finite cone and ray inputs.
            more,actual=collect(port,z,models,cfg,prior,'trial')
            guards.extend(more);phase_data=actual if parent_archived is None else parent_archived
            duplicate_labels_match=None
            if parent_archived is not None:
                duplicate_labels_match=all(np.array_equal(a['curvatures'][0]['raw_six'],b['curvatures'][0]['raw_six'])
                    for a,b in zip(parent_archived,actual,strict=True) if a['curvatures'][0]['piece']==1 and b['curvatures'][0]['piece']==1)
                if not duplicate_labels_match:phase_data=actual
            parent_archived=None
            for g in grids:
                more,_=operands(port,z,g,job['sampled_yaw_for_local_contact_rows'],tau,job['contact_rows_per_group'])
                guards.extend(more)
            frames=physical_frames(port,phase_data,tau)
            row=dict(index=n,source=aid(c),frozen_marks=[f['source'] for f in frames],directions=[],trials=[],
                     stored_current_geometry_matched=duplicate_labels_match)
            result['rounds'].append(row);save(['finite curvature direction',n])
            if not frames:
                row['reason']='no attained curvature mark lies in the free registered basis';break
            choices=[]
            for rho in job['fixed_relative_tangent_floors']:
                step=host.book.unit('R938_finite_curvature_SOCs_on_original_measured_registered_marks',
                     [port.port_id,aid(z),rho,job['solver_identity']],lambda rho=rho:cuts(data,frames,guards,c,job,tau,rho))
                d=np.asarray(step['direction']);row['directions'].append({k:v for k,v in step.items() if k!='direction'})
                if np.any(d):choices.append((step['actual_at_selected']['max_ratio'],step['actual_at_selected']['max_strain'],rho,d))
            accepted=False
            for idx,(_,_,rho,d) in enumerate(sorted(choices,key=lambda t:t[:3])):
                np.savez_compressed(out/('finite-direction-'+str(n)+'-'+str(idx)+'.npz'),base_q=z,current=c,direction=d)
                for back in range(cfg['backtracks']):
                    h=2.**(-back);v=c+h*d;measured=evaluate(data,frames,h*d,tau)
                    sr=dict(relative_floor=rho,h=h,controls=aid(v),measured=measured);row['trials'].append(sr)
                    if not measured['regular']:continue
                    if measured['max_ratio']>=1.+1.e-6 and back>0:continue
                    port.set_correction(v)
                    try:trial_mesh=[renew(port,z,g) for g in grids]
                    except (ValueError,FloatingPointError,ArithmeticError) as e:sr['domain_failure']=repr(e);continue
                    ratios=[Q(g['stats']['PL_ratio_lower']) for g in trial_mesh]
                    sr['measured_orbits']=[str(x) for x in ratios]
                    orbital=all(new>=min(Q(3,10),Q(old['stats']['PL_ratio_lower'])) for new,old in zip(ratios,grids,strict=True))
                    if not orbital and back>0:continue
                    if back==0 and idx==0:
                        finite_lines(port,frames,phase_data,d,h,tau,max(1.,measured['max_ratio'])*1.00001,
                                     out/('original-polynomial-tests-'+str(n)+'.json'))
                    dest=out/('whole-'+str(n)+'-'+str(idx)+'-'+str(back));dest.mkdir(exist_ok=True)
                    full,marks=observe_full(dest,host,models,settings,port,z,cfg,save);sr['whole']=summary(full)
                    sr['satisfies_previous_whole_gates']=bool(good(full,original,cfg))
                    if not (orbital and sr['satisfies_previous_whole_gates'] and float(max(full['geometry']))<float(max(original['geometry']))-1.e-8):
                        save(['finite backtrack',n,idx,back]);continue
                    c=v;grids=trial_mesh;prior=sr['whole'];original=full;accepted=True
                    result['correction']=c.tolist();result['whole_accepted'].append(dict(round=n,coordinates=aid(c),whole=prior))
                    break
                if accepted:break
            print('R938_FINITE_CURVATURE_STEP',n,'accepted',accepted,'candidates',len(choices),'full_trials',sum('whole' in a for a in row['trials']),flush=True)
            save(['after finite correction trial',n,accepted])
            if not accepted:break
        result['complete']=True;result['retained_whole']=prior
        result['retained_orbit']=[g['stats'] for g in grids]
        for j,g in enumerate(grids):
            np.savez_compressed(out/('finite-curvature-orbit-'+str(j)+'.npz'),base_q=z,correction=c,vertices=g['vertices'],faces=g['faces'],labels=g['piece'],t=g['t'],phi=g['phi'])
        save(None)
    except ClockStop:result['clock_limit']=True;save(book['fresh'].next)
    except Exception as e:result['error']=repr(e);save(result.get('stage','initialization'));raise
    finally:
        print('R938_FINITE_CURVATURE_FINAL',json.dumps({k:result.get(k) for k in ('complete','clock_limit','new_units','new_exclusive_seconds','whole_accepted','error')}),flush=True)


def main():
    p=argparse.ArgumentParser()
    for n in ('single','previous','request','config','schedule'):p.add_argument('--'+n,type=Path,required=True)
    a=p.parse_args();job=read(a.schedule)
    for path,expected in job['source_sha256'].items():
        if sha256(Path(path).read_bytes()).hexdigest()!=expected:raise ValueError('different physical source '+path)
    out=Path('r938-finite-curvature-shell');out.mkdir(exist_ok=True);save_json(Path('selected-actual-ray.json'),selected())
    with actual_material(out),operator(out),full_ring_operators(),identical_stationary_blocks(),same_input_observers([]),signed_contacts([]),stable_segments([]),driver.checkpoints():
        solve(a.single,a.previous,read(a.request),read(a.config),job,out)


if __name__=='__main__':main()
