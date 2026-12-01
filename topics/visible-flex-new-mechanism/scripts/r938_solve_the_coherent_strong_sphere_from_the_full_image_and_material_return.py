"""Continue a true strong-sphere state with whole-image and registered-material rows inside a common physical step."""
import argparse
import hashlib
import json
import os
import time
import zipfile
from fractions import Fraction
from pathlib import Path
import numpy as np
from r938_actual_closed_material_loops_of_the_gauss_map_on_the_registered_strong_sphere import chart
from r938_all_material_charts_and_cap_frames_of_the_coherent_reversed_strong_sphere import CoherentLoops
from r938_mobile_material_supports_and_rotation_cell_directions_on_the_complete_strong_sphere import install,step as rotation_step
from r938_material_disk_curvature_transport_and_full_registered_spatial_corrections import step
from r938_a_warm_cartesian_turned_back_sphere_with_resolved_ramp_and_two_quarter_constraints import blend
from r938_a_common_convex_step_preserving_whole_image_and_material_supports import prior_cover
from r938_local_spatial_jets_and_their_complete_position_on_the_strong_sphere import install_jets,local_direction
from r938_actual_compact_initial_positions_and_whole_quadratic_material_modes import add_physical_modes,CompactInitial
from r938_compact_initial_tangent_soc_and_polar_metric_directions import projected_step
from r938_true_two_jet_transfer_at_the_inherited_compact_and_wide_endpoints import transferred_world

def digest(q):return hashlib.sha256(np.ascontiguousarray(q,dtype='<f8').tobytes()).hexdigest()

def active_times(donor,nodes):
    rows=[r for r in donor['selected']+donor['independent'] if r['time']>0.]
    out=[]
    for getter in (lambda r:r['curvature'][0],lambda r:r['balls'][0],lambda r:r['operator']):
        t=float(max(rows,key=getter)['time'])
        i=np.searchsorted(nodes,t,side='left');left=float(nodes[max(0,i-1)])
        right=float(nodes[min(len(nodes)-1,i if nodes[i]>t else i+1)])
        c=t if left<t<right else (left+t)/2
        h=min(c-left,right-c)
        if h>1.e-6 and not any(abs(c-a)<1.e-9 for a,b in out):out.append((c,h))
    return out

def temporal_weights(ts,windows,t):
    w=blend(ts,np.eye(len(ts)),t)
    extra=[]
    for c,h in windows:
        x=(t-c)/h;v=max(0.,1-x*x)**3
        extra.extend((v,x*v))
    return np.r_[w,extra]

def main():
    p=argparse.ArgumentParser()
    for name in ('request','parent','cover','transfer','out'):p.add_argument(name,type=Path)
    a=p.parse_args();cfg=json.loads(a.request.read_bytes());cp=cfg['parent'];a.out.mkdir(exist_ok=True,parents=True)
    raw=a.parent.read_bytes()
    if len(raw)!=cp['bytes'] or hashlib.sha256(raw).hexdigest()!=cp['sha256']:raise ValueError('wrong continuation archive')
    with zipfile.ZipFile(a.parent) as z:
        names=[k for k in z.namelist() if Path(k).name=='state.json']
        if len(names)!=1:raise ValueError('expected one parent state')
        donor=json.loads(z.read(names[0]))
    old=np.concatenate((np.asarray(donor['node_coefficients'],dtype='<f8'),np.asarray(donor['temporal_bubble_coefficients'],dtype='<f8')),axis=0)
    inherited_windows=[tuple(w) for w in donor['time_bubbles']]
    if (donor['identity']!=cp['identity'] or digest(old)!=cp['coefficient_sha256'] or
            digest(old)!=donor['coefficient_sha256'] or donor['working_retained']!=cp['working_retained'] or
            donor['total_exclusive_ns']!=cp['exclusive_ns'] or np.any(old[0,:-3]) or
            not np.array_equal(old[0,-3:],np.array(cfg['wide_initial_generator'])) or donor['time_nodes']!=cfg['times']):
        raise ValueError('incorrect prior physical field or account')
    reverse=cfg['orientation']=='compact-initial'
    if cfg['orientation'] not in ('compact-initial','wide-initial'):raise ValueError('unrecognized physical parameter')
    physical=lambda t:1.-t if reverse else t
    proof=next(row for row in reversed(donor['whole_endpoint_checks']) if row['stage'].startswith('final'))
    frozen=old[len(cfg['times'])-1].copy()
    if (proof['endpoint_sha256']!=digest(frozen) or (reverse and (Fraction(proof['terminal_diameter_upper'])>Fraction(41,50)
        or Fraction(proof['material_lower'])<Fraction(123,500) or Fraction(proof['image_lower'])<=0))):
        raise ValueError('actual parent does not provide this compact initial diameter and the two endpoint comparisons')
    domain=prior_cover(a.cover,cfg['material_cover'])
    tp=cfg['spine_transfer'];tdata=a.transfer.read_bytes()
    if len(tdata)!=tp['bytes'] or hashlib.sha256(tdata).hexdigest()!=tp['sha256']:
        raise ValueError('incorrect earlier uniform spine-transfer archive')
    import io as buffer
    with zipfile.ZipFile(buffer.BytesIO(tdata)) as z:
        names=[n for n in z.namelist() if Path(n).name=='summary.json']
        moments=[n for n in z.namelist() if Path(n).name=='all-246-signed-exact-Bernstein-moments.json']
        if len(names)!=1 or len(moments)!=1:raise ValueError('transfer summary or original moment table is missing')
        receipt=json.loads(z.read(names[0]));moment=z.read(moments[0]);table=json.loads(moment)
    if (receipt['identity']!=tp['identity'] or receipt['status']!='completed all two-chirality tests'
        or receipt['error'] is not None or sum(receipt['fees'].values())!=receipt['total_exclusive_ns']
        or receipt['parent']['coefficient_sha256']!=tp['original_q_sha256'] or len(table['signed_numerators_hex'])!=246
        or table['degree']!=245 or table['total_absolute_upper']!=receipt['transfers']['beta_total_upper']):
        raise ValueError('original source transfer and complete 246-term table differ')
    ef={k:{n:Fraction(v) for n,v in ed.items()} for k,ed in receipt['transfers']['spines'].items()}
    wide_diameter_bound=Fraction(receipt['transfers']['initial_D']['polynomial_integral']);wideD=float(wide_diameter_bound)
    if Fraction(wideD)<wide_diameter_bound:wideD=float(np.nextafter(wideD,np.inf))
    if ((reverse and cfg['radius']!=.082) or (not reverse and Fraction(10)*Fraction(cfg['radius'])<Fraction(wideD))):
        raise ValueError('physical design radius and the actually selected initial diameter bound are inconsistent')
    stamp=time.perf_counter_ns();admin=0;fees={};history=[];visits=trials=accepted=0
    q=None;states=[];reports=[];chosen=[];held=[];jet_labels=[];windows=[];grids=[];transfer_fields={}
    ts=np.array(cfg['times']);tau=cfg['radius'];terminal=len(ts)-1
    labels=[tuple(p) for p in donor['registration_basis_labels']]
    loops=[tuple(p) for p in donor['normal_disk_centers']]
    mobile=[tuple(p) for p in donor['mobile_support_labels']]
    def pay(tag,func):
        start=time.perf_counter_ns()
        try:return func()
        finally:fees[tag]=fees.get(tag,0)+time.perf_counter_ns()-start
    def io(func):
        nonlocal admin
        start=time.perf_counter_ns()
        try:return func()
        finally:admin+=time.perf_counter_ns()-start
    def save(status):
        elapsed=time.perf_counter_ns()-stamp-admin
        cost={**fees,'remaining_numerical_selection_and_control':max(0,elapsed-sum(fees.values()))}
        data=dict(identity=cfg['identity'],parent=cp,old_scientific_fees_ns=donor['cost_ns'],material_cover=cfg['material_cover'],source_time_convention=('physical t = 1 - solver geometric parameter' if reverse else 'physical and solver parameters agree'),
            actual_fixed_metric='first form of the coherent wide integral at physical t='+str(physical(0.)),parent_native_diameter_proof=proof,
            measured_reference_model='C2 polynomial-integral position with smoothly time-dependent P40 coefficients',
            inherited_six_trace_enclosures=transfer_fields,previous_spine_transfer=tp,previous_transfer_exclusive_ns=receipt['total_exclusive_ns'],
            original_246_moment_table_sha256=hashlib.sha256(moment).hexdigest(),wide_reference_whole_diameter_bound=wideD,
            physical_initial_whole_D_cap='41/50' if reverse else str(wideD),physical_normal_radius=cfg['radius'],material_limit='123/500' if reverse else str(3*Fraction(wideD)/10),frozen_compact_modes_from=digest(frozen),
            status=status,history=history,summaries=reports,selected=chosen,independent=held,whole_endpoint_checks=states,
            time_nodes=ts.tolist(),time_bubbles=windows,registration_basis_labels=labels,normal_disk_centers=loops,
            mobile_support_labels=mobile,localized_cartesian_jet_centers=jet_labels,jet_radius=cfg['jet_radius'],
            reference_grids=grids,node_coefficients=None if q is None else q[:len(ts)].tolist(),
            temporal_bubble_coefficients=None if q is None else q[len(ts):].tolist(),
            coefficient_sha256=None if q is None else digest(q),cost_ns=cost,total_exclusive_ns=sum(cost.values()),
            cursor=visits,working_retained=accepted,trials=trials,continuous_solution=False)
        def write():
            path=a.out/'state.tmp';path.write_text(json.dumps(data,allow_nan=False)+'\n');os.replace(path,a.out/'state.json')
        io(write)
        return data
    try:
        def setup():
            hot=set(labels+loops+mobile)
            for r in donor['selected']+donor['independent']:
                for v in (r['minimum'][0],r['gram_peak'][0],r['curvature'][1],r['component'][0],r['peak_gaussian_density_difference'][1],*r['balls'][1:3],*r['diameter']):
                    k=tuple(v);hot.add(k)
                    for dx,dy in ((.011,0.),(-.011,0.),(0.,.011),(0.,-.011)):
                        if max(abs(k[2]+dx),abs(k[3]+dy))<1.:hot.add((k[0],k[1],k[2]+dx,k[3]+dy))
            new=[tuple(z) for z in donor['localized_cartesian_jet_centers']];hot.update(new)
            centers=chart(labels)[:,0]
            meshes=[CoherentLoops(n,hot,centers,loops,independent=i==2) for i,n in enumerate(cfg['grids'])]
            for x in meshes:
                install(x,mobile)
                install_jets(x,new,donor['jet_radius'])
                if x.nvar!=old.shape[1]:raise ValueError('parent spatial width after the original jet transfer differs')
                x.rebuild(donor)
                x.compact_assembly=add_physical_modes(x,donor,frozen,domain[2])
            return new,meshes
        jet_labels,meshes=pay('rebuild_all_physical_centers_add_both_derivatives_of_actual_contact_neighborhoods',setup)
        fresh=pay('locate_the_returned_interior_critical_times',lambda:active_times(donor,ts))
        windows=[*inherited_windows,*[box for box in fresh if all(abs(box[0]-c)>1.e-8 for c,h in inherited_windows)]]
        q=np.zeros((len(ts)+2*len(windows),meshes[0].nvar,3))
        if len(old)!=len(ts)+2*len(inherited_windows):raise ValueError('original time coefficient dimensions changed')
        q[:len(old),:old.shape[1]-3]=old[:,:-3];q[:len(old),-3:]=old[:,-3:]
        for m in meshes:grids.append(dict(points=len(m.s),columns=m.nvar*3,wide_terminal_sampled_D=m.D0,coherent_initial_comparison=m.coherent_reference,compact_polynomial_traces=m.compact_assembly))
        cert=pay('recover_true_supports_and_the_material_partition',lambda:CompactInitial(domain,donor,frozen,domain[2],ef,wideD,reverse))
        transfer_fields=pay('uniform_value_and_actual_first_two_differentials_on_both_transferred_endpoints',
            lambda:transferred_world(cert.parent_model,ef))
        def weights(t):return temporal_weights(ts,windows,float(t))
        def value(c,t):return np.einsum('i,ijk->jk',weights(t),c,optimize=True)
        def observe(m,t,coef,parity=False):
            t=float(t)
            def measurement():
                m.select(t);row,packet=m.sample(np.stack((coef,np.zeros_like(coef))),1.,tau)
                new=dict(row,wide_sampled_reference_diameter=row['D0'],solver_geometric_time=t,time=physical(t),physical_time=physical(t),forward_parent_merit=row['merit'])
                if reverse:
                    new.pop('D0',None)
                    new['required_whole_compact_D_cap']=.82
                low=max(1.e-14,row['minimum'][1])
                new['merit']=(1.25*np.log1p(row['operator'])+np.log1p(row['curvature'][0])+
                    1.25*np.log1p(row['balls'][0])+.40*max(0.,-np.log(low))+
                    .15*sum(min(2.,abs(v['signed_difference'])) for v in row['labelled_gauss_polygons'] if 'signed_difference' in v))
                if t==1.:new['merit']+=12.*max(0.,cfg['terminal_registered_lower']-row['finite_material_lower_all_witnesses'])
                if parity:new['both_parities']=m.parity(packet)
                return new
            return pay('actual_six_traces_three_grams_both_balls_whole_mesh_and_two_parities',measurement)
        def ordered(v):return sorted(set(float(x) for x in v))
        wc=ordered([*ts,*[t for c,h in windows for t in (c-h*.43,c,c+h*.43)]])
        hc=ordered([*cfg['independent_times'],*[t for c,h in windows for t in (c-h*.62,c+h*.62)]])
        def report(tag):
            nonlocal chosen,held
            chosen=[observe(meshes[1],t,value(q,t),t==1.) for t in (reversed(wc) if reverse else wc)]
            held=[observe(meshes[2],t,value(q,t),t==1.) for t in (reversed(hc) if reverse else hc)]
            def peak(key):return max(([float(key(r)),r['time']] for r in chosen+held),key=lambda r:r[0])
            small=lambda r:{k:v for k,v in r.items() if k!='both_parities'}
            row=dict(tag=tag,accepted=accepted,cursor=visits,working=small(chosen[-1]),independent=small(held[-1]),working_physical_initial=small(chosen[0]),independent_physical_initial=small(held[0]),
                peak_metric=peak(lambda r:r['operator']),peak_curvature=peak(lambda r:r['curvature'][0]),peak_ball=peak(lambda r:r['balls'][0]))
            reports.append(row);io(lambda:print('R938_COMPACT_INITIAL_STRONG_CHECK',json.dumps(row),flush=True));save(tag)
        def center(coef):
            m=meshes[1];m.select(1.);_,packet=m.sample(np.stack((coef,np.zeros_like(coef))),1.,tau)
            y=packet[0][:,0];offset=np.mean(y-center_baseline,axis=0)
            return domain[2]+offset
        def start_cloud():
            m=meshes[1];m.select(1.);_,pkt=m.sample(np.stack((q[terminal],np.zeros_like(q[terminal]))),1.,tau)
            return pkt[0][:,0].copy()
        center_baseline=pay('current_complete_terminal_centers_for_each_physical_proposal',start_cloud)
        def rigorous(coef,c,sharpen=False):
            return pay('true_new_sphere_boxes_and_both_registration_components_on_rounded_coefficients',
                lambda:cert.strict(coef,c,cfg['reversal_children'] if sharpen else cfg['final_children'],
                                   cfg['reverse_terminal_diameter_goal'] if sharpen else None))
        def record_endpoint(stage,coef,c):
            result=rigorous(coef,c,stage.startswith('final') or stage=='restored');result.update(stage=stage,endpoint_sha256=digest(coef));states.append(result)
            io(lambda:print('R938_TRUE_ENDPOINT',json.dumps(result),flush=True));return result
        best_end=record_endpoint('restored',q[terminal],domain[2])
        report('actual parent coefficients evaluated on the coherent field with the declared orientation')
        if reverse and not best_end['both_orientation_specific_endpoint_tests']:
            save('transferred input needs endpoint repair; the physical initial shape remains free')
        controls=list(range(1,len(ts)))+list(range(len(ts),len(q)))
        order=[terminal]+[i for i in controls if i>=len(ts)]+[i for i in controls if i<terminal]
        start=time.monotonic()
        for sweep in range(cfg['sweeps']):
            for i in order:
                if time.monotonic()-start>cfg['wall_seconds']:break
                if i<len(ts):focus=float(ts[i]);probes=[focus,(focus+ts[i-1])/2,(focus+ts[min(i+1,terminal)])/2]
                else:
                    c,h=windows[(i-len(ts))//2]
                    focus=c if (i-len(ts))%2==0 else c+(-1 if sweep%2 else 1)*h*.42
                    probes=[focus,c-h*.53,c,c+h*.53]
                probes=ordered(probes);gain=weights(focus)[i]
                if abs(gain)<.01:raise ArithmeticError('selected temporal direction vanishes')
                x=value(q,focus);wk=np.stack((x,np.zeros_like(x)))
                for m in meshes[:2]:m.select(focus)
                trust=cfg['trust'][sweep%len(cfg['trust'])];reg=cfg['regularization'][sweep%len(cfg['regularization'])]
                def read(rows):return [observe(m,t,value(rows,t)) for m in meshes[:2] for t in probes]
                before=read(q);old_merit=np.array([r['merit'] for r in before])
                entry=dict(sweep=sweep,index=i,time=physical(focus),solver_geometric_time=focus,observed_physical_times=[physical(v) for v in probes],attempts=[]);history.append(entry)
                for m in meshes[:2]:m.select(focus)
                dz,meta=pay('whole_space_metric_spectrum_curvature_Gauss_loops_and_signed_pairs',
                    lambda:step(meshes[:2],wk,[1.],tau,reg,trust,cfg['hot']))
                dj,mj=pay('joint_true_local_first_second_derivative_projection_and_active_full_shape_ball',
                    lambda:local_direction(meshes[:2],x,focus,tau,trust,reg,sweep))
                ds,ms=pay('full_quadratic_physical_columns_tangent_sphere_cones_and_metric_frames',
                    lambda:projected_step(meshes[:2],x,focus,tau,trust,sweep))
                dirs=[('tangent-sphere and full strain cones',ds/gain),('whole XYZ',dz[0]/gain),('localized Gauss projection',dj/gain)]
                entry['finite_cone_observations']=ms
                entry['principal_targets']=mj;entry['physical_rows']=meta
                if i==terminal:
                    dr,detail=pay('mobile_witnesses_and_physical_terminal_gradient',lambda:rotation_step(meshes[1],x,tau,dz[0],trust,cfg['terminal_registered_lower']))
                    if dr is not None:dirs.append(('mobile rigid witnesses',dr/gain))
                    cand=[q[i].copy()]+[q[i]+.4*d for _,d in dirs]
                    centers=np.asarray([pay('centers_of_every_complete_proposal',lambda c=c:center(c)) for c in cand])
                    merits=[float(old_merit.mean())]
                    for c in cand[1:]:
                        trial=q.copy();trial[i]=c;merits.append(np.mean([r['merit'] for r in read(trial)]).item())
                    mix,diag,arrays=pay('whole_candidate_leaf_table_genuine_support_variances_and_convex_direction',
                        lambda:cert.mix(cand,centers,merits,cfg['proposal_children']))
                    io(lambda:np.savez_compressed(a.out/('endpoint-proposals-%04d.npz'%visits),**arrays,
                                               coefficients=np.asarray(cand),merits=np.asarray(merits)))
                    entry['whole_proposal_rows']=diag
                    if mix is not None:
                        denom=mix.sum()
                        if not np.isfinite(denom) or denom<=0:raise ArithmeticError('nonfinite mixture')
                        mix=np.maximum(mix,0.);mix/=mix.sum()
                        delta=np.einsum('i,ijk->jk',mix,np.asarray(cand))-q[i]
                        if np.any(delta):dirs.insert(0,('common whole convex mixture',delta))
                        entry['float_mixture_then_revalued']=mix.tolist()
                changed=False
                for name,direction in dirs:
                    for f in cfg['fractions']:
                        trial=q.copy();trial[i]+=f*direction
                        n=np.linalg.norm(trial[i],axis=1);lim=np.full_like(n,cfg['absolute_control_norm']);lim[-3:]=cfg['full_turn_matrix_bound']
                        trial[i]/=np.maximum(1.,n/np.maximum(lim,np.linalg.norm(q[i],axis=1)))[:,None]
                        trials+=1
                        try:
                            after=read(trial);scores=np.asarray([r['merit'] for r in after])
                            keep=(scores.mean()<old_merit.mean()-1.e-8 and scores.max()<=1.008*old_merit.max()+1.e-9
                                  and not any(r['coincidences'] for r in after)
                                  and all(r['unresolved_normal_polygons']<=base['unresolved_normal_polygons'] for r,base in zip(after,before,strict=True)))
                            row=dict(name=name,f=f,mean=scores.mean().item(),peak=scores.max().item(),physical_improvement=bool(keep))
                            if keep and i==terminal:
                                cc=pay('chosen_complete_new_center',lambda:center(trial[i]));strict=rigorous(trial[i],cc)
                                row['actual_endpoint_bounds']=strict
                                keep=strict['both_orientation_specific_endpoint_tests']
                                if keep:best_end=strict
                            row['retained']=bool(keep);entry['attempts'].append(row)
                            if keep:q=trial;accepted+=1;changed=True;break
                        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
                            entry['attempts'].append(dict(name=name,f=f,error=repr(err)))
                    if changed:break
                visits+=1
                if visits%3==0:save('physical update and monitored endpoints')
            if sweep%3==2:report('sweep '+str(sweep+1))
            if time.monotonic()-start>cfg['wall_seconds']:break
        record_endpoint('final revalued rounded field',q[terminal],pay('final chosen center',lambda:center(q[terminal])))
        report('final')
        out=save('finished');io(lambda:print('R938_COMPACT_INITIAL_STRONG_FINAL',json.dumps({k:out[k] for k in ('identity','coefficient_sha256','cursor','working_retained','trials','total_exclusive_ns','continuous_solution')}),flush=True))
    except BaseException as exc:
        save('failed with retained scientific state: '+repr(exc));raise

if __name__=='__main__':main()
