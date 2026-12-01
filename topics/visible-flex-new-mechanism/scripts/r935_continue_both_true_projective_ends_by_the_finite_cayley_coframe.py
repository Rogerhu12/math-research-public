"""Continue the two actual H88 endpoints using a full-time Cartesian fit to a free Cayley rotation."""
import json
import time
from fractions import Fraction
import numpy as np
from scipy.linalg import solve
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value
from r935_the_nonrotational_elliptic_body_and_its_exact_material_half_turn import endpoint
from r935_directed_endpoints_of_both_full_material_time_numerators import FullEndpoint
from r935_a_bounded_circular_residue_seed_on_the_projective_material import extend,bounded_circle,rigid_latitude
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r935_positive_material_time_denominator_and_true_projective_spatial_jets import observation,FullChart
from r935_fit_the_entire_finite_cayley_coframe_to_two_cartesian_legs import data,system,displacement,trial_upper


def run(world,grids,cfg,out,endpoint_type=FullEndpoint):
    started=time.monotonic_ns();io_ns=0;cost={}
    def paid(name,fn):
        t=time.monotonic_ns()
        try:return fn()
        finally:
            v=cost.setdefault(name,[0,0]);v[0]+=1;v[1]+=time.monotonic_ns()-t
    out.mkdir(parents=True,exist_ok=True)
    doc=dict(status='starting from the actual saved space-time controls on the specified frozen material',fixed_metric_sha256=world.digest,
       source_archive=cfg['source'],reuse_cost_ns=world.original['exclusive_science_ns'],qualification=False,
       descriptor=world.descriptor,branches=[],new_grids=cfg['grids'])
    def save():
        nonlocal io_ns
        total=time.monotonic_ns()-started-io_ns
        doc.update(exclusive_science_ns=total,costs={**cost,'remaining physical decisions':[1,total-sum(v[1] for v in cost.values())]})
        t=time.monotonic_ns()
        try:
            tmp=out/'summary.tmp';tmp.write_text(json.dumps(doc,default=native,allow_nan=False,separators=(',',':'))+'\n')
            tmp.replace(out/'summary.json')
        finally:io_ns+=time.monotonic_ns()-t
    def metrics(readings):
        return dict(eta=max(v['eta'] for r in readings for v in r['phases']),
            curvature=max(v['curvature_ratio'] for r in readings for v in r['phases']),
            ball=min(v['ball_gap'] for r in readings for v in r['phases']),
            material=min(r['anchor']['material_ratio_to_observed_D'] for r in readings))
    def base_loss(obs):
        return max(o['score'] for o in obs)+cfg['macro_push']*max(0.,cfg['goal_fraction']-metrics(obs)['material'])
    def read(ch,p,a,b,times):
        return observation(ch,p,a,b,times,cfg)
    def physical_read(p,a,b):
        return [paid('current full rational shell, both endpoints and marked correspondences',
                    lambda g=g:read(g,p,a,b,cfg['loads'])) for g in grids[:2]]
    save()
    try:
        world,grids=paid('only missing low Cartesian scalar modes on the already restored two leg charts',
                       lambda:extend(world,grids))
        doc.update(mode_labels=world.modes,added_low_scalar_modes=world.added_scalar_modes);save()
        circular=[]
        zeros=np.zeros((8,world.dimension))
        for scale in cfg['circular_scales']:
            a,b=paid('finite spatial numerator for the explicit bounded circular proposal',lambda:bounded_circle(world,scale))
            try:
                oo=physical_read(zeros,a,b)
                circular.append((base_loss(oo),a,b,oo,scale))
                brief=dict(scale=scale,metrics=metrics(oo),loss=base_loss(oo))
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                brief=dict(scale=scale,error=repr(exc))
            doc.setdefault('bounded_circular_proposals_before_shape_fit',[]).append(brief);save()
        latitude=[]
        for axis,sign in cfg['rigid_latitude_axes']:
            a,b=paid('integrated whole-latitude Cartesian rotation proposal',lambda:rigid_latitude(world,axis,sign))
            try:
                oo=physical_read(zeros,a,b)
                latitude.append((base_loss(oo),a,b,oo,(axis,sign)))
                brief=dict(axis=axis,sign=sign,metrics=metrics(oo),loss=base_loss(oo))
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                brief=dict(axis=axis,sign=sign,error=repr(exc))
            doc.setdefault('whole_latitude_proposals_before_shape_fit',[]).append(brief);save()
        for parent_index in world.available:
            original=world.powers(parent_index)
            N=world.dimension
            empty=np.zeros((10,N));modes=world.modes
            parent_info=world.original['branches'][parent_index]
            start=physical_read(original,empty,empty)
            slate=[('all coefficients from actual parent',original.copy(),empty.copy(),empty.copy(),start)]
            zero=original*0.;bounded=[]
            for scale in cfg['bounded_seeds']:
                a=empty.copy();b=empty.copy()
                a[1]=scale*original[1];a[2]=scale**2*original[2];b[2]=-3*a[1]
                try:
                    obs=physical_read(zero,a,b)
                    bounded.append((base_loss(obs),a,b,obs,scale))
                    brief=dict(scale=scale,metrics=metrics(obs),loss=base_loss(obs))
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                    brief=dict(scale=scale,error=repr(exc))
                doc.setdefault('independent_degree_two_proposals',[]).append(dict(parent=parent_index,**brief))
            if bounded:
                _,a,b,o,scale=min(bounded,key=lambda v:v[0])
                slate.append(('free bounded rational seed',zero.copy(),a,b,o))
                doc.setdefault('selected_bounded_scales',[]).append([parent_index,scale])
            if parent_index==world.available[0]:
                if circular:
                    _,a,b,o,scale=min(circular,key=lambda v:v[0])
                    slate.append(('bounded circular residue seed',zero.copy(),a,b,o))
                    doc['selected_circular_scale']=scale
                if latitude:
                    _,a,b,o,choice=min(latitude,key=lambda v:v[0])
                    slate.append(('bounded whole-latitude rotation seed',zero.copy(),a,b,o))
                    doc['selected_latitude_axis_and_sign']=choice
                slate.append(('protected archived five Taylor orders',original.copy(),empty.copy(),empty.copy(),start))
            save()
            for title,p,A,B,o in slate:
                initial=metrics(o)
                rec=dict(parent_index=parent_index,original_updates=parent_info['accepted'],class_name=title,
                    parent_polynomial_multiplier=int(np.any(p)),source_shape=initial,
                    formula='X+parent_displacement+(A+((3+n_z)/4) B)/(1-3((3+n_z)/4)t(1-t))',
                    A=A.tolist(),B=B.tolist(),accepted=0,steps=[])
                doc['branches'].append(rec);save()
                pairs=(cfg['protected_powers'] if title.startswith('protected') else
                       cfg['bounded_powers'] if 'bounded' in title else cfg['full_powers'])
                for it,(order,index) in enumerate(pairs):
                    # Every independent time power of each numerator is offered in the primary branch.
                    ix=np.arange(N)
                    H=None;rhs=None;HP=None;rp=None;views=[]
                    for g in grids[:2]:
                        _,h,b=paid('actual two-leg physical rows for each independently moving numerator',
                            lambda g=g:observation(g,p,A,B,cfg['loads'],cfg,ix,index))
                        HP=h if HP is None else HP+h;rp=b if rp is None else rp+b
                        for C in g[:2]:
                            cells,report=paid('whole-time numerator and complete normalized coframe of this same field',
                                      lambda C=C:data(C,p,A,B,order,cfg['cuts'],index))
                            h,b=paid('common finite affine system for both position and tangent columns',
                                     lambda C=C,y=cells:system(C,ix,y,cfg['active_weight']))
                            H=h if H is None else H+h;rhs=b if rhs is None else rhs+b
                            views.append((C,cells,report))
                    u0=max(x['peak'] for _,_,r in views for x in r['coframe'])
                    step=dict(rotation_order=order,changed_numerator_power=index,
                          previous_coframe_upper=u0,coframe_and_curl=[r for _,_,r in views],trials=[])
                    rec['steps'].append(step)
                    old=base_loss(o)+cfg['coframe_loss']*np.log1p(u0);best=None
                    for pw in cfg['physical_weights']:
                        weight=float(np.trace(H)/max(np.trace(HP),1.e-18))*pw
                        def direction():
                            G=H+weight*HP;sc=np.maximum(np.sqrt(np.maximum(np.diag(G),0.)),.015)
                            dx=solve(G/sc[:,None]/sc[None,:]+cfg['coframe_ridge']**2*np.eye(len(sc)),
                                     (rhs+weight*rp)/sc,assume_a='pos')/sc
                            return (dx*min(1.,cfg['trust']/max(np.max(abs(dx)),1.e-14))).reshape(2,-1)
                        dx=paid('regularized coupled numerator and physical spatial direction',direction)
                        if np.max(abs(dx))<1.e-14:
                            step['trials'].append(dict(weight=pw,status='zero direction'));continue
                        changes=paid('complete actual changes of both position and derivative dictionaries',
                                  lambda:[displacement(C,ix,dx) for C,_,_ in views])
                        for scale in cfg['scales']:
                            a=A.copy();b=B.copy();a[index,ix]+=scale*dx[0];b[index,ix]+=scale*dx[1]
                            try:
                                u=paid('all vertices of the true frozen-rotation coframe over all time cells',
                                    lambda:max(trial_upper(t,d,scale) for (_,t,_),d in zip(views,changes,strict=True)))
                                oo=physical_read(p,a,b);obj=base_loss(oo)+cfg['coframe_loss']*np.log1p(u)
                                result=dict(weight=pw,scale=scale,coframe_upper=u,metrics=metrics(oo),objective=obj)
                                if obj<old-1.e-9 and (best is None or obj<best[0]):
                                    best=(obj,a,b,oo,result)
                            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
                                result=dict(weight=pw,scale=scale,error=repr(err))
                            step['trials'].append(result)
                    if best is not None:
                        _,A,B,o,step['selected']=best;rec['accepted']+=1
                        rec.update(A=A.tolist(),B=B.tolist())
                    save()
                C,Bc,R=grids[-1]
                held=paid('independent complete material and physical reads on both actual legs',
                     lambda:read(grids[-1],p,A,B,cfg['held_loads']))
                ends=[FullChart(c,p,A,B,1.).X[:,0] for c in (C,Bc)]
                reg=paid('actual two-handed marked endpoint directions',
                           lambda:registration(*ends,rounds=cfg['rounds']))
                # The polynomial parent is stored separately, so its exact binary coefficients can be
                # summed alongside A one at a time. The endpoint B retains the material factor H.
                cert=paid('bilateral marked labels and whole rational endpoint diameter including H times B',
                    lambda:endpoint(endpoint_type(world,list(p)+list(A),B),C,reg,cfg))
                tau=np.nextafter(float(Fraction(cert['diameter_upper'])/10),np.inf)
                geo=paid('using the full diameter upper on ordered balls and principal curvatures of both legs',
                    lambda:[[physical(FullChart(c,p,A,B,t),None,tau,cfg) for t in cfg['held_loads']] for c in (C,Bc)])
                receipt=paid('all-time finite spatial controls on new labels and both final physical legs',
                    lambda:[[data(c,p,A,B,m,cfg['cuts'],1)[1] for c in (C,Bc)] for m in sorted(set(x[0] for x in pairs))])
                inherited=(not np.any(B[1]) and not np.any(A[1,1:]) and not np.any(p[1,1:])
                          and Fraction(float(A[1,0]))+Fraction(float(p[1,0]))!=0
                          and bool(world.original['middle']['first_moment_positive']))
                rec.update(status='returned',held=held,endpoint=cert,true_radius_finite_reads=geo,
                        all_time_at_held_material=receipt,inherited_initial_speed_image_witness=inherited)
                save()
                print(cfg.get('return_tag','ACTUAL_FULL_PROJECTIVE_NUMERATORS'),parent_index,title,rec['accepted'],metrics([held]),
                       float(Fraction(cert['lower_ratio'])),float(tau),
                       min(t['ball_gap'] for seq in geo for t in seq),doc['exclusive_science_ns'],flush=True)
        doc['status']='completed';save()
    except Exception as err:
        doc['status']='interrupted';doc['error']=repr(err);save();raise
