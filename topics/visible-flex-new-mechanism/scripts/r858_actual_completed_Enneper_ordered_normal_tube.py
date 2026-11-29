"""First operational R858 comparison on a naturally paid Enneper closed-shell field.

The request supplies the verified compact transport produced from an official
completed parent. There are no calls to original geometry solvers.
"""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
import time
import numpy as np

from r851_native_paid_book import ClockStop,aid,plain,save_json
from r857_complete_finite_shoulder_position_bounds import R,rng,root,square
from r858_book_and_completed_donor import Paid,original,digest_file,adopt_compact
from r858_paid_material_jet_changes import source_tables,delta_row,angular_operand,shell_peak_source,all_real_target_rows
from r858_shared_paid_Fourier_meridian_jets import change_budget,pair
from r858_outer_positive_material_graph import TrueTail,T0
from r858_full_depth_trial_jets import lit
from r858_actual_canonical_world_jet_boxes import World
from r858_full_closed_pair_atlas import Atlas
from r858_continuous_ordered_normal_ball_blocks import bounds,columns,cross,dot,norm2
from r858_frozen_metric_and_all_material_jets import freeze_coefficients,metric_range,gram_circle


def physical_probe(atlas,material,t,axis,raw_interval=None):
    # The real reflection anchor s=0 always has beta_t=0, for the entire
    # successor surface even if the binary donor had small symmetry defects.
    l,r=raw_interval if raw_interval is not None else (Q(axis),Q(axis))
    f=atlas.box(t,t,l,r)
    p,j,k,h,l,m=columns(f)
    c=cross(j,k);area=root(norm2(c))
    if area.lo<=0:return dict(status='unresolved immersion',area=bounds(area))
    G=(norm2(j),dot(j,k),norm2(k))
    n=tuple(x/area for x in c)
    bd=[]
    for sign in (-1,1):
        a,b,z=(v-sign*atlas.tau*dot(n,w) for v,w in zip(G,(h,l,m),strict=True))
        det=a*z-square(b)
        bd.append(dict(diagonal=[bounds(a),bounds(z)],determinant=bounds(det),
                       excluded=bool(a.hi<0 or z.hi<0 or det.hi<0)))
    data=dict(t=pair(t),raw_axis_quarter=axis,point=[bounds(x) for x in p],
              signed_shape_matrices=bd,strict_curvature_failure=any(x['excluded'] for x in bd))
    if axis==0 and t<1:
        ref,_=metric_range(atlas.w,material,t,t)
        if ref.lo>0:
            defect=G[0]/square(ref)-1
            data['anchored_marked_radial_Gram_defect']=bounds(defect)
            data['strict_frozen_metric_failure']=bool(defect.lo>0 or defect.hi<0)
        data['true_angular_anchor']='beta(t,0)=0 exactly'
    if axis==1 and min(abs(float(p[1].lo)),abs(float(p[1].hi)))>.25 and p[1].lo>0:
        r=root(norm2(p[:2]));gap=p[2]-atlas.s.bottom
        data['true_unmarked_bottom_vertical_gap']=bounds(gap)
        data['strict_inward_ball_failure']=bool(r.hi<atlas.s.R.lo and gap.lo>0 and gap.hi<2*atlas.tau.lo)
    return data


def run(opt,req,root):
    start=time.monotonic()
    donor_path=Path(opt['completed_source_directory'])
    if not req['scope']['scientific_bindings']:raise ValueError('empty scientific source identity')
    par=adopt_compact(donor_path,opt['parent'],req['scope']['completed_r851_provider'])
    net,q,parent=original(donor_path,par)
    io=time.monotonic()-start
    ident=dict(source=req['scope']['scientific_bindings'],config_sha=req['source_sha256'][req['common_parameters']['config']],
               donor=parent['fingerprint'],frozen=parent['frozen_g'],q=aid(q),full_material=opt['degree'])
    book=Paid(root,ident,opt['science_seconds'])
    tail=TrueTail(opt['parent']['kind'],book,book.id,opt['material_depth'],opt['material_subdivisions'])
    world=World(net,opt['degree'],opt['design_degree'],q,tail,book,book.id)
    atlas=Atlas(world,book,opt)
    results=dict(parent=parent,successor=book.id,source_input_io_seconds=io,
                 all_underlying_ancestral_parameters_frozen=True,
                 original_J_ODE_rays_replayed=0,canonical_net_updates='exact shared rational endpoint jets')
    def save():save_json(root/'partial-readout.json',results)
    try:
        coeff=book.unit('R858_missing_structural_constants_of_original_frozen_g',book.id,lambda:freeze_coefficients(world))
        # All parameters and all original modes are genuine and the incidence
        # certification below is independent of which optional global gates pass.
        modes=[world.row(k,c,i) for k in range(world.n) for c in (0,1) for i in (False,True)]
        mod=book.unit('R858_every_original_knot_and_full_spatial_change_budget',book.id,
                      lambda:change_budget(net,modes))
        results['mode_count']=len(modes);results['original_net_already_shared']=mod['original_residual_net_C2_and_flat_at_both_seams']
        results['all_central_original_cylindrical_change_columns']=mod['orders']
        save()
        atlas.maxwork=0
        results['normal_atlas']=atlas.run(root/'original-pair-frontier.json')
        spans=opt['gram_radial_subdivisions']
        knots=sorted(set([0,T0,1,*[Q(i,spans) for i in range(spans+1)],*world.knots]))
        bins=[(a,b) for a,b in zip(knots,knots[1:])]
        marked_frontier=root/'marked-gram-frontier.json'
        def pending_grams(i):
            save_json(marked_frontier,dict(identity=book.id,angular=opt['gram_angular_subdivisions'],
                      remaining=[[str(a),str(b)] for a,b in bins[i:]]))
        pending_grams(0)
        results['probes']=[]
        results['original_peak_probes']=[]
        results['real_material_target_comparisons']=[]
        for name,policy,native in source_tables(donor_path,par,q,book):
            changes=book.unit('R858_exact_primary_target_minus_all_retained_actual_source_metric_rows',
                    [book.id,name],lambda:all_real_target_rows(world,coeff,native))
            deltas=[v for line in changes for v in line['explicit_targets']['binary_source_lift']['minus_original_native']]
            results['real_material_target_comparisons'].append(dict(member=name,policy=policy,radii=len(changes),
                    primary_max_absolute_enclosure=max(max(abs(a),abs(b)) for a,b in deltas)))
            t,phi,sigma=map(float,native['witness'])
            if phi==0 and sigma==0:
                key=[book.id,str(lit(t)),0]
                probe=book.unit('R858_selected_original_material_point_and_new_curvature',key,
                                lambda t=t:physical_probe(atlas,coeff,lit(t),0))
                def native_axis_change():
                    idx=np.flatnonzero(np.asarray(native['target_tables']['t'])==t)
                    if len(idx)!=1:raise ValueError('material witness has no unique native radius')
                    i=int(idx[0]);old=np.asarray(native['six'])[:,i,0,:]
                    f=atlas.box(lit(t),lit(t),Q(0),Q(0))
                    return {'F_Ft_Ftt':[[bounds(line[k]-rng(float(old[k,j]))) for j,line in enumerate(f)]
                                        for k in (0,1,3)],'same_material_angle':0}
                diff=book.unit('R858_anchored_old_and_new_two_radial_jets',[book.id,name,t],native_axis_change)
                probe=dict(probe,original_material_jet_changes=diff)
            else:
                key=[book.id,name,t,phi,opt['comparison_angular_subdivisions']]
                def check_actual_mark():
                    mark=gram_circle(atlas,coeff,lit(t),lit(t),opt['comparison_angular_subdivisions'])
                    if not mark['complete']:return dict(status='incomplete true angular mark')
                    rows=[v for v,w in zip(mark['angular_rows'],mark['angular_mark_six'],strict=True)
                          if w[0][0]<=phi<=w[0][1]]
                    if not rows:raise ArithmeticError('material mark enclosure omits original peak angle')
                    gram=[[min(row[k][0] for row in rows),max(row[k][1] for row in rows)] for k in range(3)]
                    return dict(marked_Gram_components=gram,strict_frozen_metric_failure=any(
                                l>0 or h<0 for l,h in gram))
                probe=book.unit('R858_true_Gram_at_the_original_nonaxis_peak',key,check_actual_mark)
            results['original_peak_probes'].append(dict(member=name,policy=policy,original_peak=native['peak'],
                                      original_material_witness=[t,phi,sigma],new_probe=probe))
            save()
        if sorted(p['policy'] for p in results['original_peak_probes'])!=['independent','work']:
            raise ValueError('wrong original work or independent marked table')
        source=shell_peak_source(donor_path,par,q,book)
        if source['region']==1:
            t=lit(source['t']);az=angular_operand(source['sigma'])
            result=book.unit('R858_true_curvature_on_original_shell_peak',
                    [book.id,source['member'],source['original_vertex']],
                    lambda:physical_probe(atlas,coeff,t,None,az))
        else:
            result=dict(status='terminal maximum outside the active shoulder',original_region=source['region'])
        results['original_peak_probes'].append(dict(policy='shell',original_shell=source,new_probe=result))
        save()
        for datum in opt['probes']:
            t=lit(datum[0]);axis=int(datum[1]);key=[book.id,str(t),axis]
            results['probes'].append(book.unit('R858_selected_original_material_point_and_new_curvature',
                                               key,lambda t=t,axis=axis:physical_probe(atlas,coeff,t,axis)))
            save()
        scanned=results['probes']+[x['new_probe'] for x in results['original_peak_probes']]
        def disproved(row):
            return any(row.get(flag,False) for flag in ('strict_frozen_metric_failure',
                        'strict_curvature_failure','strict_inward_ball_failure'))
        if any(disproved(row) for row in scanned):
            results['status']='ruled out by a certified point on this canonical realized field'
            results['first_strict_exclusion']=next(row for row in scanned if disproved(row))
            results['remaining_global_tests']='unspent entire saved normal-pair and marked radial frontier'
            return results
        pilot=opt['pilot_pair_transactions'];atlas.maxwork=pilot
        results['normal_atlas']=atlas.run(root/'original-pair-frontier.json')
        atlas.maxwork=opt['pair_transactions']
        save()
        if results['normal_atlas']['status']=='violated':
            results['status']='ruled out by a certified ordered pair on this canonical realized field'
            return results
        results['native_one_sided_changes']=[]
        for name,policy,native in source_tables(donor_path,par,q,book):
            def locate():
                if par['kind']=='R851':
                    a=np.asarray(native['residual']).reshape(len(native['sigma']),-1)
                    return int(np.argmax(np.max(abs(a),axis=1)))
                return int(np.argmax(abs(native['six'][1]).sum(axis=(1,2))))
            i=book.unit('R858_actual_parent_peak_radial_row',[book.id,name],locate)
            # Use the original maximum row. No old six-jet, J or ray is recomputed.
            row=book.unit('R858_native_and_successor_six_jet_perturbation',[book.id,name,i,opt['comparison_angular_subdivisions']],
                          lambda:delta_row(atlas,coeff,native,i,opt['comparison_angular_subdivisions']))
            results['native_one_sided_changes'].append(dict(member=name,policy=policy,radial_row=i,
                     marked_complete=row['marked_enclosure_complete'],old_angles=row['original_material_angles']))
            save()
        if not results['native_one_sided_changes']:raise ValueError('missing original terminal marked tables')
        results['true_material_spatial_rows']=[]
        for i,(a,b) in enumerate(bins):
            key=[book.id,str(a),str(b),opt['gram_angular_subdivisions']]
            v=book.unit('R858_three_Gram_and_six_material_jets',key,
                        lambda a=a,b=b:gram_circle(atlas,coeff,a,b,opt['gram_angular_subdivisions']))
            results['true_material_spatial_rows'].append([str(a),str(b),v['complete'],v.get('worst_upper')])
            pending_grams(i+1)
            save()
            if v['complete']:
                witness=next(((j,k,row[k]) for j,row in enumerate(v['angular_rows']) for k in range(3)
                              if row[k][0]>0 or row[k][1]<0),None)
                if witness is not None:
                    results['status']='ruled out by a certified frozen-metric component on a full parameter box'
                    results['frozen_Gram_box_witness']=[str(a),str(b),*witness]
                    return results
        results['full_marked_Gram_bound_complete']=all(x[2] for x in results['true_material_spatial_rows'])
        results['normal_atlas']=atlas.run(root/'original-pair-frontier.json')
    except ClockStop:
        results['time_limited']=True
    finally:
        results.update(new_units=book.new,reused_successor_units=book.used,new_exclusive_scientific_seconds=book.cost,
                      archive_io_seconds=book.io,wall_seconds=time.monotonic()-start,next_unstarted_unit=book.next)
        save()
    return results


def main():
    p=argparse.ArgumentParser();p.add_argument('--config',required=True);p.add_argument('--request-path',required=True)
    arg=p.parse_args();opt=json.loads(Path(arg.config).read_bytes());req=json.loads(Path(arg.request_path).read_bytes())
    if digest_file(Path(arg.config))!=req['source_sha256'][req['common_parameters']['config']]:
        raise ValueError('changed R858 configuration')
    root=Path('r858-paid-state');root.mkdir(exist_ok=True)
    report=run(opt,req,root);save_json(root/'final.json',report)
    compact={k:v for k,v in report.items() if k not in ('parent','probes','true_material_spatial_rows')}
    if 'normal_atlas' in compact:
        atlas=compact['normal_atlas']
        compact['normal_atlas']={k:v for k,v in atlas.items() if k!='negative'}
        negatives=atlas.get('negative',[])
        compact['normal_atlas'].update(negative_count=len(negatives),first_negative=negatives[:1])
    compact['parent_completed_archive']=report['parent']['parent']
    compact['parent_costs']=report['parent']['original_seconds']
    compact['number_of_true_probes']=len(report.get('probes',[]))
    compact['strict_probe_radius_failures']=sum(x.get('strict_curvature_failure',False) or
                    x.get('strict_inward_ball_failure',False) for x in report.get('probes',[]))
    print('R858_FINAL '+plain(compact),flush=True)
if __name__=='__main__':main()
