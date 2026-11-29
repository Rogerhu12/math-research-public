"""The complete closed shell and physical curvature/normal-ball corrections for both independent positions."""
import numpy as np
from scipy.spatial import cKDTree

import r775_complete_position_qualification as source_geometry
import r775_same_position_primitive as gram
import r775_true_annulus_data as native
import r732_disk_qualification as physics
import r796_complete_sparse_position_operator as tree
import r802_actual_curvature_and_signed_ball_rows as repair
import r802_whole_material_qualification as geometry
import r805_complete_angular_position as position
import r805_whole_paired_gram_derivative as op


def qualify(job,phase,degree,q,key):
    b,a,c=position.split(q,degree,job.build.ring.length/2.)
    if not np.any(a) and not np.any(c):
        return geometry.qualify(job,phase,degree,b,key)
    paid=job.p;reports=[];last=None;refdiff=None
    for ref in (1,2):
        spec,sample,extra=job.field(phase,degree,'qualification',ref)
        g=sample['source'];e=g['ell'];ss=g['sigma'];sub=key+[ref]
        def actual():
            sides=[position.evaluate(sample,spec,degree,q,extra,t,True) for t in (1,-1)]
            held=(e<=native.HC)|(e>=native.FREE);forced=gram.forced_mask(sample)
            def errors(j,mask):
                return np.linalg.norm((j-g['ref'])[:,mask],axis=-1).reshape(6,-1).max(axis=1,initial=0.)
            return dict(plus=sides[0],minus=sides[1],
                        hard=[errors(j,held) for j in sides],forced=[errors(j,forced) for j in sides],
                        energy=[position.old.energy_and_tilt(job.build,sample,j) for j in sides])
        v=paid.get('r802_both_actual_halves_and_six_physical_boundary_jets',sub,actual)
        shell=paid.get('r802_two_angular_halves_two_caps_all_original_pieces',sub,
                       lambda:geometry.entire(job.build,phase,v['plus'],v['minus'],g['source'],ss))
        if last is not None:
            if last.shape!=shell['full_six'].shape:
                raise ValueError('R802 refinements must use identical physical test material')
            refdiff=np.linalg.norm(last-shell['full_six'],axis=-1).max(axis=(1,2))
        last=shell['full_six'];P=shell['P'];tree=cKDTree(P);parts=[]
        for lo in range(0,len(P),256):
            hi=min(lo+256,len(P))
            parts.append(paid.get('r802_full_shell_ordered_normal_pairs',sub+[lo,hi],
                         lambda:source_geometry.chords_chunk(tree,P,shell['N'],1/10.4,lo,hi)))
        hull=paid.get('r802_accepted_physical_hull',sub,lambda:shell['hull'])
        previous=[paid.get('r802_accepted_physical_hull',k+[ref],None) for k in job.s['hulls']]
        D=paid.get('r802_current_and_all_retained_diameters',sub+[job.s['hulls']],
                   lambda:float(physics.diameter(np.vstack([hull,shell['source_hull'],*previous]))))
        bad=sum(z['bad'] for z in parts);worst=max(parts,key=lambda z:z['worst'])
        passed=(shell['max_metric']<=1.e-6 and shell['max_curvature']<=10.4 and bad==0
                and max(np.max(v['hard']),np.max(v['forced']),np.max(shell['first_weld']),np.max(shell['second_weld']))<=1.e-6
                and .67>=.2*D and 1/10.4>=.03*D and (phase!=1. or shell['far']-.251>=.3*D))
        reports.append(dict(refinement=ref,finite_sample_gates=bool(passed),
                            metric=shell['max_metric'],curvature=shell['max_curvature'],diameter=D,lower_held=.67,
                            tested_radius=1./10.4,lower_full_support=shell['far']-.251 if phase==1. else None,
                            bad_pairs=bad,checked_pairs=sum(z['pairs'] for z in parts),worst_pair=worst,
                            first_weld=shell['first_weld'].tolist(),second_weld=shell['second_weld'].tolist(),
                            hard=np.asarray(v['hard']).tolist(),forced=np.asarray(v['forced']).tolist(),
                            measured_full_S_energy=sum(z['half_integral'] for z in v['energy']),
                            each_U_measured_slope=[z['U_maximum_observed_slope'] for z in v['energy']]))
    return dict(two_real_full_physical_shells=reports,same_material_refinement_differences=refdiff.tolist(),
                continuous_space_and_time=False)


def physical_data(job,phase,d,q,key,ref,report):
    values=repair.actual_material(job,phase,d,q,key,ref,report)
    shell,j,k,core,spec,sample,extra=values
    job.attach(phase,ref,sample,extra)
    return shell,j,k,core,spec,sample,extra


def label(sample,extra,point):
    i=np.array([point['r']]);j=np.array([point['s']])
    return position.cut(sample,i,j),extra[:,i[:,None],j[None,:]]


def vary(active,base,spec,sample,extra,d,q,lo,hi):
    delta={}
    for pt in active['points']:
        i=pt['pid']
        if pt['free']:
            local,ext=label(sample,extra,pt);side=pt['angular_side']
            dj=position.column_array(local,spec,d,ext,side,lo,hi)[:,0,0]
            if side==-1:dj*=position.old.AXES[None,:,None]
            if pt['left']:dj*=repair.FLIP[None,:,None]
            dn=repair.normal_derivative(*base[i],dj)
        else:
            dj=np.zeros((6,3,hi-lo));dn=np.zeros((3,hi-lo))
        delta[i]=dj,dn
    raw,J=repair.quantities(active,base,delta)
    return dict(raw=raw,rows=J,first=lo,stop=hi)


def actual_trials(active,base,spec,sample,extra,d,q,origin):
    data={}
    for pt in active['points']:
        idx=pt['pid']
        if not pt['free']:
            data[idx]=base[idx];continue
        local,ext=label(sample,extra,pt)
        side=pt['angular_side']
        j=position.evaluate(local,spec,d,q,ext,side,True)[:,0,0]
        if side==-1:
            j*=position.old.AXES;j[0,1:]+=2*origin
        if pt['left']:j*=repair.FLIP
        normal=np.cross(j[1],j[2]);length=np.linalg.norm(normal)
        if length<=1.e-14:raise ArithmeticError('singular actual perturbed active normal')
        data[idx]=j,(pt['relative_orientation']/length)*normal
    return repair.quantities(active,data)[0]


def active_operator(job,phase,d,q,key,report):
    kind='r805_all_retained_signed_geometry_rows_on_both_refinements'
    if job.p.filename(kind,key).exists():return job.p.get(kind,key,None)
    xs=[];ys=[];signs=[]
    for r,obs in enumerate(report['two_real_full_physical_shells'],1):
        shell,j,k,core,spec,sample,extra=physical_data(job,phase,d,q,key,r,obs)
        ident=key+[r]
        active=job.p.get('r805_two_principal_frames_and_both_ordered_normal_signs',ident,
                         lambda:repair.select(j,k,obs,core,shell))
        if not (active['curvature'] or active['normal_balls']):continue
        base=repair.base_data(active)
        margins=job.p.get('r805_original_signed_geometry_margins',ident,lambda:repair.quantities(active,base)[0])
        origin=job.build.target(phase).origin
        actual=job.p.get('r805_original_active_actual_material_residual',ident,
                         lambda:actual_trials(active,base,spec,sample,extra,d,q,origin))
        if np.max(abs(actual-margins))>1.e-8*max(1.,float(np.max(abs(margins)))):
            raise ArithmeticError('different physical witness and source position representative')
        cols=[]
        for lo in range(0,len(q),64):
            hi=min(len(q),lo+64)
            c=job.p.get('r805_actual_six_jet_inequality_columns',ident+[lo,hi],
                        lambda:vary(active,base,spec,sample,extra,d,q,lo,hi))
            cols.append(c['rows'])
        J=np.hstack(cols)
        direction=np.cos(.617*np.arange(1,len(q)+1))+.005;direction/=np.linalg.norm(direction)
        jd=J@direction
        for step in (1.e-5,5.e-6):
            vals=[]
            for sg in (-1.,1.):
                vals.append(job.p.get('r805_actual_active_two_sided_direction',ident+[step,sg],
                                      lambda:actual_trials(active,base,spec,sample,extra,d,q+sg*step*direction,origin)))
            fd=(vals[1]-vals[0])/(2*step)
            err=float(np.max(abs(fd-jd))/max(1.,float(np.max(abs(jd)))))
            job.p.get('r805_active_direction_comparison',ident+[step],
                      lambda:dict(direction=direction,Jd=jd,finite_difference=fd,relative_error=err))
            if err>5.e-5:raise ArithmeticError('independent physical inequality derivative failed')
        # Negative signed margins are retained in the receipt. An inequality
        # that is strictly slack does not pull toward its opposite boundary.
        selected=margins>0.
        signs.append(dict(refinement=r,all_signed=margins,real_active=selected,all_J=J))
        if np.any(selected):
            xs.append(J[selected]);ys.append(margins[selected])
    if not xs:return job.p.get(kind,key,lambda:None)
    return job.p.get(kind,key,lambda:dict(rows=np.vstack(xs),residual=np.concatenate(ys),both_refinements=signs))


def fitted_operator(job,phase,d,q,key,readings,physical):
    cached='r805_joint_untruncated_full_odd_Gram_and_true_geometry'
    if job.p.filename(cached,key).exists():return job.p.get(cached,key,None)
    allactive=active_operator(job,phase,d,q,key,physical)
    if allactive is None or not np.any(allactive['rows']):return None
    b,a,c=position.split(q,d,job.build.ring.length/2.)
    embed=not(np.any(b[-5:]) or np.any(a) or np.any(c))
    finer=not embed and (readings[2]['maximum']>2*readings[0]['maximum'] or readings[0]['maximum']<2.e-7)
    purpose,ref,base=('validation',2,readings[2]) if finer else ('train',1,readings[0])
    spec,sample,ext=job.field(phase,d,purpose,ref)
    gkey=[phase,d,job.level,purpose,ref,job.array_id(q)]
    gram=op.factor(job,gkey,sample,spec,d,q,ext,base)
    def combine():
        A=allactive['rows'];f=allactive['residual'];weight=np.sqrt(gram['rows']/len(f))
        extra=np.column_stack((A,f))*weight
        R=tree.triangular(np.vstack((gram['augmented_R'],extra)))
        res=tree.finalize(dict(columns=np.arange(len(q)),nrows=gram['rows']+len(f),R=R),len(q))
        res.update(positive_geometry_margins=f,signed_active_data=allactive['both_refinements'],
                   raw_Gram_rows=gram['rows'],geometry_row_weight=float(weight),original_Gram_key=gkey)
        return res
    return job.p.get(cached,key,combine)
