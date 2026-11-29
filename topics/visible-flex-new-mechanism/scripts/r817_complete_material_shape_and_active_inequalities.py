"""R817 two true closed shells, inherited zero slice, and ordered geometry correction rows."""
from copy import deepcopy

import numpy as np
from scipy.spatial import cKDTree

import r732_disk_qualification as physics
import r775_complete_position_qualification as shell_tools
import r775_same_position_primitive as gram
import r775_true_annulus_data as native
import r796_complete_sparse_position_operator as tree
import r802_actual_curvature_and_signed_ball_rows as repair
import r802_whole_material_qualification as shells
import r805_complete_angular_position as pos
import r811_whole_material_curvature_and_both_ball_signs as prior_world
import r817_all_screw_and_underlying_material_columns as operator
import r817_world_screw_and_all_position_jets as move


def current_hulls(job,ref):
    return [job.p.get(item['kind'],item['key']+[ref],None) for item in job.s['hulls']]


def diameter(job,key,ref,hull,source_hull):
    others=current_hulls(job,ref)
    return job.p.get('r817_one_D_for_the_actual_source_and_all_retained_poses',
            key+[ref,job.s['hulls']],lambda:float(physics.diameter(np.vstack([hull,source_hull,*others]))))


def assess(job,phase,d,q):
    key=[phase,d,job.level,job.array_id(q)];name='r817_all_current_finite_physical_measurements'
    final=key+[job.s['hulls']]
    if job.p.filename(name,final).is_file():return job.p.get(name,final,None)
    reports=[];prior=None;diff=None
    mat=job.material;host=mat.host;p,x,marked=mat.parts(d,q)
    if not np.any(x):
        underlying=p if marked else np.r_[p,0.]
        original_key=[phase,d,job.level,job.array_id(underlying)]
        source=None
        records=job.original_marked.state['records'] if job.original_marked is not None else ()
        for rec in records:
            if (rec['phase']==phase and rec['degree']==d and rec['q']==job.array_id(underlying)
                    and rec.get('actual_qualification') is not None):
                source=rec['actual_qualification'];break
        if source is None:source=prior_world.assess(host,phase,d,underlying)
        for ref,rec in enumerate(source['two_real_full_physical_shells'],1):
            sh=prior_world.get_geometry(host,phase,d,underlying,ref,rec)[0]
            old=deepcopy(rec)
            h=job.p.get('r817_physical_hull_each_phase',key+[ref],lambda:sh['hull'])
            D=diameter(job,key,ref,h,sh['source_hull'])
            if 'inherited_exact_R796' in old:
                traces=np.r_[old['all_six_hard'],old['all_six_forced'],old['all_six_halfturn']]
                bad=old['violating_pairs']
            else:
                traces=np.r_[np.ravel(old['hard']),np.ravel(old['forced']),old['first_weld'],old['second_weld']]
                bad=old['bad_pairs']
            support=old['lower_full_support']
            old.update(diameter=D,finite_sample_gates=bool(old['metric']<=1.e-6 and old['curvature']<=10.4
                       and bad==0 and np.max(traces)<=1.e-6 and old['lower_held']>=.2*D
                       and old['tested_radius']>=.03*D and (support is None or support>=.3*D)),
                       identical_R811_physical=original_key,original_qualification=rec)
            reports.append(old)
        diff=source['same_material_refinement_differences']
    else:
        for ref in (1,2):
            spec,sample,extra=job.raw.field(phase,d,'qualification',ref);g=sample['source'];sk=key+[ref]
            def six():
                e,ss=g['ell'],g['sigma'];o=mat.origin(phase)
                src=mat.source(phase,d,'qualification',ref,p,np.arange(len(e)),np.arange(len(ss)),True)
                matrices=mat.matrices(e,x);unchanged=(e<=move.LEFT)|(e>=move.RIGHT)
                sides=[]
                for h,side in enumerate((1,-1)):
                    w=move.world(src[h],o[1:],side)
                    moved=move.world(move.real_position(w,o,matrices),o[1:],side)
                    moved[:,unchanged]=src[h][:,unchanged]
                    sides.append(moved)
                held=(g['ell']<=native.HC)|(g['ell']>=native.FREE);forced=gram.forced_mask(sample)
                def gap(j,b):return np.linalg.norm((j-g['ref'])[:,b],axis=-1).reshape(6,-1).max(axis=1,initial=0.)
                return dict(plus=sides[0],minus=sides[1],hard=[gap(j,held) for j in sides],
                            forced=[gap(j,forced) for j in sides],
                            energy=[pos.old.energy_and_tilt(job.build,sample,z) for z in sides])
            vs=job.p.get('r817_actual_both_halves_all_native_five_derivatives',sk,six)
            sh=job.p.get('r817_actual_two_annuli_rigid_cores_and_original_cylinder',sk,
                   lambda:shells.entire(job.build,phase,vs['plus'],vs['minus'],g['source'],g['sigma']))
            if prior is not None:
                if prior.shape!=sh['full_six'].shape:raise ValueError('Different material qualification points.')
                diff=np.linalg.norm(prior-sh['full_six'],axis=-1).max(axis=(1,2)).tolist()
            prior=sh['full_six'];P=sh['P'];T=cKDTree(P);parts=[]
            for lo in range(0,len(P),256):
                hi=min(lo+256,len(P))
                parts.append(job.p.get('r817_all_ordered_physical_points_both_normal_sides',sk+[lo,hi],
                           lambda:shell_tools.chords_chunk(T,P,sh['N'],1./10.4,lo,hi)))
            hull=job.p.get('r817_physical_hull_each_phase',sk,lambda:sh['hull'])
            D=diameter(job,key,ref,hull,sh['source_hull'])
            traces=np.r_[np.ravel(vs['hard']),np.ravel(vs['forced']),sh['first_weld'],sh['second_weld']]
            bad=sum(z['bad'] for z in parts)
            support=sh['far']-.251 if phase==1. else None
            passed=(sh['max_metric']<=1.e-6 and sh['max_curvature']<=10.4 and bad==0 and
                    np.max(traces)<=1.e-6 and .67>=.2*D and 1./10.4>=.03*D and (support is None or support>=.3*D))
            reports.append(dict(refinement=ref,finite_sample_gates=bool(passed),metric=sh['max_metric'],
                       curvature=sh['max_curvature'],diameter=D,lower_held=.67,tested_radius=1./10.4,
                       lower_full_support=support,bad_pairs=bad,checked_pairs=sum(z['pairs'] for z in parts),
                       worst_pair=max(parts,key=lambda z:z['worst']),first_weld=sh['first_weld'].tolist(),
                       second_weld=sh['second_weld'].tolist(),hard=np.asarray(vs['hard']).tolist(),
                       forced=np.asarray(vs['forced']).tolist(),
                       measured_full_S_energy=sum(z['half_integral'] for z in vs['energy']),
                       each_U_measured_slope=[z['U_maximum_observed_slope'] for z in vs['energy']]))
    return job.p.get(name,final,lambda:dict(two_real_full_physical_shells=reports,
                        same_material_refinement_differences=diff,continuous_space_and_time=False))


def get_geometry(job,ph,d,q,ref,obs):
    if 'identical_R811_physical' in obs:
        p,x,marked=job.material.parts(d,q);base=p if marked else np.r_[p,0.]
        return prior_world.get_geometry(job.material.host,ph,d,base,ref,obs['original_qualification'])
    key=[ph,d,job.level,job.array_id(q),ref]
    sh=job.p.get('r817_actual_two_annuli_rigid_cores_and_original_cylinder',key,None)
    spec,sample,ext=job.raw.field(ph,d,'qualification',ref)
    return sh,sh['full_six'],sh['curvatures'],sh['core_six'],spec,sample,ext


def active_rows(job,ph,d,q,report,ref):
    sh,jets,k,core,spec,smp,ext=get_geometry(job,ph,d,q,ref,report)
    key=[ph,d,job.level,job.array_id(q),ref];p=job.p
    active=p.get('r817_current_signed_curvature_and_directed_ball_labels',key,
                 lambda:repair.select(jets,k,report,core,sh))
    base=repair.base_data(active)
    if not active['curvature'] and not active['normal_balls']:return None
    val=p.get('r817_all_active_signed_margins',key,lambda:repair.quantities(active,base)[0])
    sources={}
    for pt in active['points']:
        if pt['free']:
            i,j=pt['r'],pt['s']
            sources[pt['pid']]=pos.cut(smp,np.array([i]),np.array([j])),ext[:,i:i+1,j:j+1]
    def varied(a,b):
        cols={}
        for pt in active['points']:
            pid=pt['pid']
            if pt['free']:
                sub,addon=sources[pid];side=pt['angular_side']
                dj=job.material.direction_set(ph,d,ref,q,sub,spec,addon,side,a,b,True)[:,0,0]
                if side==-1:dj*=pos.old.AXES[None,:,None]
                if pt['left']:dj*=repair.FLIP[None,:,None]
                dn=repair.normal_derivative(*base[pid],dj)
            else:
                dj=np.zeros((6,3,b-a));dn=np.zeros((3,b-a))
            cols[pid]=(dj,dn)
        return repair.quantities(active,base,cols)[1]
    allcols=[]
    for a in range(0,len(q),16):
        b=min(a+16,len(q))
        allcols.append(p.get('r817_physical_inequality_columns_from_the_literal_six_jets',key+[a,b],
                       lambda:varied(a,b)))
    J=np.hstack(allcols)
    def real(x):
        pts={}
        for pt in active['points']:
            i=pt['pid']
            if not pt['free']:pts[i]=base[i];continue
            sub,addon=sources[i];g=sub['source'];side=pt['angular_side']
            z=job.material.on_true_point_set(ph,d,ref,x,sub,spec,addon,side,True)[:,0,0]
            if side==-1:z*=pos.old.AXES;z[0,1:]+=2.*job.build.target(ph).origin
            if pt['left']:z*=repair.FLIP
            normal=np.cross(z[1],z[2]);mag=np.linalg.norm(normal)
            if mag<=1.e-14:raise ArithmeticError('Singular actual active material immersion.')
            pts[i]=z,(pt['relative_orientation']/mag)*normal
        return repair.quantities(active,pts)[0]
    original=p.get('r817_actual_signed_witness_base',key,lambda:real(q))
    if np.max(abs(val-original))>1.e-8*max(1.,np.max(abs(val))):
        raise ArithmeticError('Selected witness differs from the actual registered position.')
    v=np.cos(.617*np.arange(1,len(q)+1))+.005;v/=np.linalg.norm(v);pred=J@v
    for eps in (1.e-5,5.e-6):
        sides=[p.get('r817_actual_signed_physical_direction_on_witnesses',key+[eps,sg],
              lambda sg=sg:real(q+sg*eps*v)) for sg in (-1.,1.)]
        fd=(sides[1]-sides[0])/(2.*eps);err=float(np.max(abs(fd-pred))/max(1.,np.max(abs(pred))))
        p.get('r817_two_sided_all_geometry_direction_check',key+[eps],
              lambda:dict(normalized_direction=v,actual=fd,predicted=pred,relative=err))
        if err>5.e-5:return dict(available=False,failure='physical_direction_comparison',relative=err)
    return dict(available=True,margins=val,rows=J,positive=val>0.)


def joint(job,ph,d,q,rows,report):
    key=[ph,d,job.level,job.array_id(q)]
    name='r817_complete_Gram_plus_signed_physical_operator'
    if job.p.filename(name,key).is_file():return job.p.get(name,key,None)
    allactive=[];hs=[];gs=[]
    for ref,rec in enumerate(report['two_real_full_physical_shells'],1):
        active=active_rows(job,ph,d,q,rec,ref)
        if active is None:continue
        if not active['available']:return active
        allactive.append(active);live=active['positive']
        if np.any(live):
            hs.append(active['rows'][live]);gs.append(active['margins'][live])
    if not hs:return dict(available=False,failure='no_movable_geometry_witness')
    purpose,ref,base=job.operator_grid(rows)
    gramfac=operator.factor(job,ph,d,purpose,ref,q,base)
    if not gramfac['available']:return gramfac
    def finish():
        H=np.vstack(hs);g=np.concatenate(gs);s=np.sqrt(gramfac['rows']/len(g))
        R=tree.triangular(np.vstack((gramfac['augmented_R'],s*np.column_stack((H,g)))))
        return dict(available=True,all_signed_physical=allactive,complete_gram_rows=gramfac['rows'],
                    physical_row_weight=s,**tree.finalize(dict(R=R,columns=np.arange(len(q)),
                    nrows=gramfac['rows']+len(g)),len(q)))
    return job.p.get(name,key,finish)
