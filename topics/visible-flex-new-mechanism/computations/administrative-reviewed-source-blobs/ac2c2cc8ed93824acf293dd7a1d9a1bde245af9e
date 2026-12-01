"""Lift the actual cubic helical path into a positive-weight rational family with movable endpoints."""
import argparse
import hashlib
import zipfile
from fractions import Fraction
import json
import os
from pathlib import Path
import time
import numpy as np
from r938_fit_the_77_change_helical_return_on_its_original_metric_at_multiple_real_times import receive,digest,marks
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import CartesianPath,REFERENCE_TIMES
from r938_independent_local_cartesian_jets_on_the_actual_helical_contact_disks import install
from r938_joint_terminal_cartesian_tangents_curvature_and_ordered_contacts_of_the_nonlinear_helical_motion import frames
from r938_outward_endpoint_images_and_moving_material_chords_of_the_complete_helical_time_field import EndValues
from r938_real_cubic_helical_position_corrections_on_the_material_and_on_short_integral_paths import (
    Physical,choose,observation_times,signed_chords,summary)
from r938_complete_endpoint_matrix_differentials_for_the_cubic_helical_coordinate_fields import AffineControls,MovingEnds,append_pair_rows


from r938_positive_rational_time_controls_and_fourteen_degree_relative_grams_of_the_full_helical_sphere import (
    RationalShell,RationalGram,gradient_step)
from r938_homogeneous_marked_sphere_and_principal_curvature_cells_on_the_double_time_pole import marks as rational_marks

def receive_state(path,pin):
    if path.stat().st_size!=pin['bytes']:raise ValueError('incorrect official archive size')
    with path.open('rb') as f:
        if hashlib.file_digest(f,'sha256').hexdigest()!=pin['sha256']:raise ValueError('wrong received official digest')
    with zipfile.ZipFile(path) as archive:
        entries=[p for p in archive.namelist() if Path(p).name=='state.json']
        if len(entries)!=1:raise ValueError('a single full state is required')
        r=json.loads(archive.read(entries[0]))
    q=np.asarray(r['new_controls'])
    if (r['identity']!=pin['identity'] or r['new_sha256']!=pin['q'] or digest(q)!=pin['q']
        or r['working_retained']!=pin['accepted'] or r['cursor']!=pin['cursor']
        or r['trials']!=pin['trials'] or len(r['history'])!=r['cursor']
        or r['total_exclusive_ns']!=pin['exclusive_ns'] or sum(r['cost_ns'].values())!=pin['exclusive_ns']):
        raise ValueError('different physical coefficients or actual scientific cost')
    return r,q


from r938_outward_endpoint_images_and_moving_material_chords_of_the_complete_helical_time_field import dot,cartesian

class ReceivedValues:
    def __init__(self,parent):
        self.parent=parent

    def positions(self,material,coefficients):
        f,g,b=self.parent.values(material)
        return f,[x+dot(b,coefficients[:,j]) for j,x in enumerate(g)]


class ValueLayer:
    def __init__(self,parent,old,sites,radius):
        self.parent=parent;self.old=old;self.sites=frames(sites);self.radius=radius

    def positions(self,M,addition):
        f,g=self.parent.positions(M,self.old)
        b=f+[y-x for x,y in zip(f,g,strict=True)]+cartesian(M,self.sites,self.radius)
        return f,[x+dot(b,addition[:,j]) for j,x in enumerate(g)]


def main():
    p=argparse.ArgumentParser()
    for x in ('request','parent','endpoint','out'):p.add_argument(x,type=Path)
    a=p.parse_args();c=json.loads(a.request.read_bytes());a.out.mkdir(parents=True,exist_ok=True)
    donor,last=receive_state(a.parent,c['parent']);affine=np.asarray(donor['received_affine'])
    old=np.asarray(donor['original_controls']);retained=np.asarray(donor['received_changes'])
    bounds=donor['material_endpoint_comparisons'][-1]['bounds']
    tau=c['radius']
    if (donor['radius']!=tau or donor['parent']!=c['prior_19'] or digest(affine)!=c['prior_19']['q'] or digest(affine)!=donor['received_affine_sha256'] or
        donor['initial_field'] is None or digest(retained)!=donor['received_change_sha256']
        or digest(retained)!=c['prior_24']['q'] or digest(old)!=donor['original_sha256']
        or digest(old)!=c['prior_six']['q'] or any(np.any(x[0]) for x in (old,retained,affine,last))
        or donor['nonlinear_endpoint_parent']!=c['nonlinear_endpoint_parent']
        or not bounds['material_proved'] or not bounds['radius_097_suffices']
        or Fraction(str(tau))<Fraction(bounds['initial_diameter_upper'])/10):
        raise ValueError('different material, radius, endpoint receipt or unfinished cover')
    previous=donor['current_observations'];half=len(previous)//2
    seed=dict(measured=[previous[:half],previous[half:]])
    anchor,endpoints=receive(a.endpoint,c['nonlinear_endpoint_parent'],'node_coefficients')
    nodes=np.asarray(donor['nodes']);pose=donor['registered_pose']
    if list(nodes)!=donor['physical_clock']['physical_knots'] or tuple(anchor['time_nodes'])!=REFERENCE_TIMES:
        raise ValueError('different physical clock')
    numerical=time.perf_counter_ns();admin=0;fees={};stack=[];history=[];reports=[];ends=[];exact=[];rows=[];hulls=[]
    q=None;centers=[];trials=accepted=0;unpaired=Fraction(0);best_space=None
    def io(fn):
        nonlocal admin
        t=time.perf_counter_ns()
        try:return fn()
        finally:
            dt=time.perf_counter_ns()-t;admin+=dt
            if stack:stack[-1]+=dt
    def pay(k,fn):
        t=time.perf_counter_ns();stack.append(0)
        try:return fn()
        finally:
            dt=time.perf_counter_ns()-t;fees[k]=fees.get(k,0)+dt-stack.pop()
            if stack:stack[-1]+=dt
    def save(status):
        fee=dict(fees);fee['remaining_numerical_control']=max(0,time.perf_counter_ns()-numerical-admin-sum(fee.values()))
        def write():
            state=dict(identity=c['identity'],status=status,parent=c['parent'],nonlinear_endpoint_parent=c['nonlinear_endpoint_parent'],
                initial_field=donor['initial_field'],registered_pose=pose,phase_seed=donor['phase_seed'],
                angle_phases=donor['angle_phases'],original_centers=donor['original_centers'],original_radius=donor['original_radius'],
                received_adjacent_centers=donor['received_adjacent_centers'],received_adjacent_radius=donor['received_adjacent_radius'],
                received_changes=retained.tolist(),received_change_sha256=digest(retained),
                received_affine=affine.tolist(),received_affine_sha256=digest(affine),
                received_affine_centers=donor['received_affine_centers'],received_affine_radius=donor['received_affine_radius'],
                received_final_layer=last.tolist(),received_final_sha256=digest(last),received_final_centers=donor['new_centers'],
                received_final_radius=donor['new_radius'],received_bounds=bounds,rational_control_stride=7,
                denominator='(1+s^2)^2',best_physical_report=best_space,
                nodes=nodes.tolist(),physical_clock=donor['physical_clock'],original_controls=old.tolist(),original_sha256=digest(old),
                new_centers=centers,new_radius=c['new_radius'],new_controls=None if q is None else q.tolist(),
                new_sha256=None if q is None else digest(q),current_observations=rows,whole_time_gram=hulls,
                reports=reports,history=history,material_endpoint_comparisons=ends,
                exact_binary_marked_curvature_and_spheres=exact,radius=tau,working_retained=accepted,trials=trials,cursor=len(history),
                total_exclusive_ns=sum(fee.values()),cost_ns=fee,continuous_solution=False)
            f=a.out/'state.tmp';f.write_text(json.dumps(state,allow_nan=False)+'\n');os.replace(f,a.out/'state.json')
            return state
        return io(write)
    try:
        centers=pay('choose_current_tangent_and_contact_labels_from_both_true_nets',lambda:choose(seed,c['fresh_centers']))
        old_centers=donor['original_centers'];end=endpoints[len(REFERENCE_TIMES)-1]
        hot=set(map(tuple,old_centers))|set(centers)|set(map(tuple,bounds['material_pair']))|set(map(tuple,donor['new_centers']))|set(map(tuple,donor['received_adjacent_centers']))|set(map(tuple,donor['received_affine_centers']))
        for row in previous:
            hot.update(tuple(v) for v in (row['gram_peak'][0],row['minimum'][0],row['component'][0],row['curvature'][1],*row['balls'][1:3]))
        def setup():
            shells=[]
            for i,n in enumerate(c['grids']):
                m=CartesianPath(n,'helix',hot,independent=bool(i))
                m.receive_endpoint(end,tuple(donor['phase_seed']),tuple(donor['angle_phases']),tau)
                m.set_path(end,np.asarray(pose['rotation']),np.asarray(pose['translation']),nodes)
                install(m,old_centers,donor['original_radius'])
                layer0=Physical(m,nodes,old,donor['received_adjacent_centers'],donor['received_adjacent_radius'],tau)
                layer24=AffineControls(layer0,retained,donor['received_affine_centers'],donor['received_affine_radius'],tau)
                layer19=AffineControls(layer24,affine,donor['new_centers'],donor['new_radius'],tau)
                newest=RationalShell(layer19,last,centers,c['new_radius'],tau)
                shells.append(newest)
            return shells
        shells=pay('restore_the_attained_fourteen_complete_shell_and_add_positive_rational_time_controls',setup)
        nc=shells[0].B.shape[2];q=np.zeros((7*(len(nodes)-1)+1,nc,3))
        gram=pay('lift_all_frozen_cubic_tangents_and_add_the_eight_true_rational_controls',
            lambda:[RationalGram(s.mesh,nodes,s.original,s.B,c['depth']) for s in shells])
        times=sorted(set(observation_times(nodes,seed))|set(c['additional_geometric_times']))
        def observed(x,at,diff=False):
            values=[];grad=[]
            for s in shells:
                for t in at:
                    r,g=s.observe(t,x,diff);values.append(r);grad.extend(g)
            return values,grad
        def record(tag):
            reports.append(dict(stage=tag,working_retained=accepted,sampled=summary(rows),
                whole_box=[{k:v for k,v in z.items()} for z in hulls],upper_time_error=max(z['error'] for z in hulls)))
            io(lambda:print('R938_DOUBLE_POLE_CHECK',json.dumps(reports[-1]),flush=True))
            save(tag)
        rows,_=pay('two_complete_grids_at_all_received_and_new_times',lambda:observed(q,times))
        hulls=pay('true_bernstein_bounds_on_the_expanded_material_grid',
                 lambda:[ar.read(q,np.zeros_like(q),False)[0] for ar in gram])
        terminal=np.concatenate((old[-1,:-6],np.zeros((7,3)),old[-1,-6:]))
        def make_model():
            params=dict(donor,jet_support_radius=donor['original_radius'])
            base=EndValues(shells[0].mesh,params,end,terminal,frames(old_centers),frames(donor['received_adjacent_centers']),donor['received_adjacent_radius'])
            layer24=ValueLayer(base,retained[-1],donor['received_affine_centers'],donor['received_affine_radius'])
            prior=ValueLayer(layer24,affine[-1],donor['new_centers'],donor['new_radius'])
            current=MovingEnds(prior,last[-1],frames(centers),c['new_radius'],bounds)
            return prior,current
        prior_model,proof=pay('one_exact_endpoint_function_for_all_received_and_new_cartesian_layers',make_model)
        unpaired=Fraction(bounds['image_lower'])
        def pairlist(rr):
            labels={tuple(map(tuple,bounds['material_pair']))}
            if ends:labels.add(tuple(map(tuple,ends[-1]['bounds']['material_pair'])))
            for row in rr:
                if row['geometric_time']==1.:
                    for prop in ('chord_record','shortening_record'):labels.add(tuple(map(tuple,row[prop]['labels'])))
            return sorted(labels)
        def certified(x,rs):
            def calculate():
                z=proof.certificate(x[-1],pairlist(rs))
                # Subtract the displacement of one common reference point first.
                # The remaining uniform displacement is bounded by the diameter
                # of the added field, the same term used in the full diameter transfer.
                movement=Fraction(z['terminal_diameter_upper'])-proof.d1
                best=max(Fraction(z['image_lower']),unpaired-movement)
                z.update(translation_free_motion_upper=str(movement),image_lower=str(best),image_proved=best>0)
                return z
            return pay('outward_material_chord_and_unpaired_image_transfer_for_the_actual_changed_endpoint',calculate)
        initial=certified(q,rows)
        if not initial['material_proved'] or not initial['radius_097_suffices']:
            raise ValueError('the retained physical fourteen no longer passes its original material and diameter inequalities')
        ends.append(dict(tag='restored',bounds=initial))
        record('actual cubic restored pointwise and degrees fourteen/seven initialized')
        starting=summary(rows)['values']
        def relative_max(values):
            # The stored fourth observable is minus the least Gram eigenvalue.
            if values[3]>=0:return float('inf')
            return max(float(np.max(np.array(values[:3])/np.array(starting[:3]))),starting[3]/values[3])
        best_space=dict(tag='starting',values=starting,coefficient_sha256=digest(q))
        clock=time.monotonic()
        for visit in range(c['visits']):
            if time.monotonic()-clock>c['search_seconds']:break
            b0=summary(rows);z=np.zeros_like(q)
            base_score=max(v['error'] for v in hulls)
            base_upper=max(v['actual_upper'] for v in hulls)-1.
            base_lower=min(v['actual_lower'] for v in hulls)
            peaks=np.maximum(1.e-6,[base_upper,b0['values'][1],b0['values'][2],1.-base_lower])
            active={0.,1.,*b0['geometric_times']}
            for key in (lambda r:r['curvature'][0],lambda r:r['balls'][0]):
                active.update(r['geometric_time'] for r in sorted(rows,key=key,reverse=True)[:6])
            _,physical=pay('differentiate_both_signed_curvatures_and_integrated_or_direct_ordered_contacts',
                           lambda:observed(q,sorted(active),True))
            chosen=[ends[-1]['bounds']['material_pair']]
            for sh in shells:append_pair_rows(physical,sh,q[-1],chosen,float(3*proof.d0/10),peaks[2])
            record0=dict(visit=visit,geometric_times=sorted(active),cuts=[],trials=[]);history.append(record0)
            def separate(d):
                bounds=[];planes=[]
                for ar in gram:
                    checks,all_rows=ar.read(q,d,True);bounds.append(checks)
                    # Take the largest coefficient violations on each edge, and also the global maximum.
                    groups={}
                    for value,e,sign,J in all_rows:
                        bucket=groups.setdefault((e,sign),[])
                        if len(bucket)<c['per_edge']:bucket.append((value,e,sign,J,d[7*e:7*e+8].copy()))
                    for group in groups.values():planes.extend(group)
                return bounds,planes
            b,planes=pay('both_curved_quadratic_supports_on_every_material_and_entire_time_cell',lambda:separate(z))
            d=z.copy()
            for inner in range(c['separations']):
                value,meta=pay('solve_endpoint_and_all_six_independent_interior_rational_controls_in_both_true_material_frames',
                    lambda:gradient_step(q,planes,physical,peaks,d,c['trust'][visit%len(c['trust'])],1.06))
                record0['cuts'].append(meta)
                if value is None:break
                d=value
                b,added=pay('separate_the_actual_fourteen_degree_rational_gram_and_its_finite_step_supports',lambda:separate(d))
                meta['full_curve_majorant']=[v['error'] for v in b]
                planes.extend(added)
                if max(x['error'] for x in b)<=base_score+1.e-7:break
            if not np.any(d):
                save('no nonzero direction');continue
            for f in c['fractions']:
                change=f*d;trial=q+change;trials+=1
                if np.any(trial[0]):raise ArithmeticError('the initial metric moved')
                limits=pay('compare_actual_quadratic_gram_bounds_on_both_complete_finite_grids_for_this_finite_step',
                           lambda:[ar.read(q,change,False)[0] for ar in gram])
                actual=max(max(v['actual_upper']-1.,1.-v['actual_lower']) for v in limits)
                cone=max(v['error'] for v in limits)
                line=dict(fraction=f,predicted_enclosure_error=cone,measured_bernstein_error=actual)
                record0['trials'].append(line)
                guard=2.e-6
                lower_guard=1.e-4
                if cone>base_score+guard or min(v['lower'] for v in limits)<base_lower-lower_guard:
                    line['reason']='whole time quadratic support';continue
                trialrows,_=pay('complete_trial_positions_both_spectra_two_signed_curvatures_and_all_ordered_balls',
                                lambda:observed(trial,times))
                obs=summary(trialrows);line['peaks']=obs
                new=np.array([max(v['actual_upper'] for v in limits)-1.,obs['values'][1],obs['values'][2],1.-min(v['actual_lower'] for v in limits)])
                objective=np.array([1.,.42,.52,.38]);present=sum(objective*new/peaks)
                reference=sum(objective*np.array([base_upper,b0['values'][1],b0['values'][2],1.-base_lower])/peaks)
                if (obs['coincidences'] or np.any(np.asarray(obs['values'][:3])>1.012*np.asarray(starting[:3]))
                    or obs['values'][3]>.988*starting[3]):
                    line['reason']='initial full physical envelope';continue
                improved=present<reference-1.e-6 and obs['values'][0]<=b0['values'][0]+2.e-6 and np.all(new[1:3]<=peaks[1:3]+2.e-6)
                if not improved:
                    line['reason']='actual space-time extrema';continue
                result=certified(trial,trialrows);oldproof=ends[-1]['bounds']
                line['endpoints']=result
                if not (result['radius_097_suffices'] and result['material_proved']):
                    line['reason']='diameter or labelled amplitude';continue
                if (not oldproof['material_proved'] and
                    Fraction(result['registered_material_lower'])<Fraction(oldproof['registered_material_lower'])):
                    line['reason']='weaker measured endpoint chord before the target';continue
                if min(r['registered_trial_lower_millionths'] for r in trialrows if r['geometric_time']==1.)<c['minimum_binary_material']:
                    line['reason']='terminal finite material trial';continue
                q=trial;rows=trialrows;accepted+=1
                if relative_max(obs['values'])<relative_max(best_space['values']):
                    best_space=dict(tag=str(accepted),values=obs['values'],coefficient_sha256=digest(q),controls=q.tolist())
                hulls=[dict(v,finite_step_inner_lower=v['lower'],finite_step_inner_upper=v['upper'],
                    lower=v['actual_lower'],upper=v['actual_upper'],error=max(v['actual_upper']-1.,1.-v['actual_lower'])) for v in limits]
                ends.append(dict(tag='update '+str(accepted),bounds=result));line['kept']=True;record('retained');break
            save('visit complete')
        # rows already contains the complete two distinct material nets for this very q.
        for index,sh in enumerate(shells):
            rr=rows[index*len(times):(index+1)*len(times)]
            if len(rr)!=len(times):raise ArithmeticError('incomplete physical rows in final rational markers')
            val=pay('exact_time_and_all_direction_polynomials_of_degree_up_to_fifty_six_on_real_marked_pairs',
                lambda:rational_marks(sh,q,rr,Fraction(str(tau)),c['signed_depth']))
            exact.append(val);save('exact marked rational-time cells')
        io(lambda:print('R938_DOUBLE_POLE_ENDPOINT',json.dumps(ends[-1]),flush=True))
        final=save('finished')
        io(lambda:print('R938_DOUBLE_POLE_FINAL',json.dumps({k:final[k] for k in ('identity','new_sha256','cursor','trials',
            'working_retained','total_exclusive_ns','continuous_solution')}),flush=True))
    except BaseException as exc:
        save('error with original inputs and every retained shape: '+repr(exc));raise

if __name__=='__main__':main()
