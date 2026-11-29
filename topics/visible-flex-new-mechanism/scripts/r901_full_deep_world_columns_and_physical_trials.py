"""Assemble a fresh complete R901 model, retaining only identical active rows and true controls."""
import numpy as np
from r851_native_paid_book import aid,plain
from r862_locate_original_signed_field_and_clock_discrepancies import OBS
from r862_full_closed_shape_and_independent_jacobian import both
from r862_two_real_signed_worlds_at_the_original_material_labels import relative,evaluate_table
from r876_full_linear_corrections_and_both_physical_direction_tests import measured
from r876_independent_smooth_clock_and_full_physical_secants import both_controls
from r898_gram_and_curvature_rows_in_the_observed_metric import Center,independent_rows
from r898_complete_transferred_columns_and_real_shell_trials import COLUMN,old_verdict
from r901_real_deep_world_features_and_both_finite_secants import feature_column,physical_rows,physical_secant


def full_model(book,readers,q,active,cfg):
    world=readers[0].world
    if any(r.world is not world for r in readers):raise ValueError('inconsistent shared active world')
    key=[[r.key for r in readers],aid(q),list(active)]
    original_key=[[r.active_key for r in readers],aid(q),list(active)]
    oldkey=original_key if plain(original_key) in book.original_models else None
    obs=[r.observe(q) for r in readers];fields=[r.field(q) for r in readers]
    centers=[Center(r.grid.t,r.grid.phi,f,o) for r,f,o in zip(readers,fields,obs,strict=True)]
    oldlength=[]
    if oldkey is not None:
        for r,f,c in zip(readers,fields,centers,strict=True):
            w,off,t,p,options=r.active_key
            if [w,off,t,p,options]!=[world.key,world.offset_id,aid(r.grid.t),aid(r.grid.phi),r.options]:
                raise ValueError('unmatched material clock or quadrature at proposed shared center')
            paid_field=book.original('r876_new_complete_single_material_position_and_all_jets',[w,t,p,aid(q)])
            if f['chart']!=paid_field['chart'] or any(not np.array_equal(f[n],paid_field[n]) for n in ('physical','m','D')):
                raise ValueError('different seven jets or target at inherited active center')
            oldobs=book.original(OBS,r.active_key+[aid(q)])
            n=3*c.block
            if (oldobs['selected']['t_pin']!=t or oldobs['selected']['phi_pin']!=p or
                not np.array_equal(c.base_rows[:n],oldobs['rows'][:n])):
                raise ValueError('original Gram and two signed active slabs do not match')
            oldlength.append(len(oldobs['rows']))
    residual=np.concatenate([c.base_rows for c in centers]+[c.rows for c in centers])
    ids=np.asarray(active,dtype=int);nmat=world.stage['design']+1

    def image(direction,index=None):
        transform=world.correction_derivative(q,direction)['coeff']
        parts=[]
        if oldkey is not None and index is not None:
            source=book.original(COLUMN,oldkey+[int(index)])['column']
            if source.shape!=(sum(oldlength),):raise ValueError('truncated old column')
            source=np.split(source,[oldlength[0]])
        else:source=None
        for j,(r,f,o,c) in enumerate(zip(readers,fields,obs,centers,strict=True)):
            g=r.grid;v=np.asarray(evaluate_table(world.t,transform,g),float)
            for k in np.flatnonzero(direction[:-2*nmat]):v+=direction[k]*g.linear(world.tags[k])
            if source is not None:
                fresh=feature_column(g,f['physical'],v,o['selected'])
                column=np.r_[source[j][:3*c.block],fresh]
            else:
                lm=g.dt@direction[-2*nmat:-nmat];ld=g.dt@direction[-nmat:]
                _,full,_=physical_rows(g,f['physical'],f['m'],f['D'],o['selected'],
                                      (v[...,None],lm[:,None],ld[:,None]))
                column=full[:,0]
            parts.append(column)
        return np.concatenate([*parts,*[c.column(a) for c,a in zip(centers,parts,strict=True)]])

    def unit_column(k):
        direction=np.zeros(len(q));direction[k]=1.
        return dict(column=image(direction,k),old_active_key=None if oldkey is None else oldkey+[int(k)],
                    transferred_active_rows=[] if oldkey is None else [3*c.block for c in centers],
                    transferred_stationary_or_mixed_rows=0)
    columns=[book.unit('r901_full_current_world_column_and_shared_active_source',key+[int(k)],
                       lambda k=k:unit_column(k))['column'] for k in ids]
    J=np.column_stack(columns);nc=len(ids);tests=[]
    base_n=sum(len(c.base_rows) for c in centers)
    for seed in cfg['check_seeds']:
        sk=key+[seed]
        def make_direction():
            if oldkey is not None:return book.original('r876_actual_direction_for_the_complete_material',oldkey+[seed])
            v=np.zeros(len(q));z=np.random.default_rng(seed).standard_normal(len(ids));v[ids]=z/np.linalg.norm(z);return v
        v=book.unit('r901_true_direction_at_current_complete_model',sk,make_direction)
        proof=book.unit('r901_independent_current_world_direct_image_and_all_column_image',sk,
                        lambda:dict(direct=image(v),applied=J@v[ids]))
        product=proof['applied'];analytic=float(relative(proof['direct'],product))
        direct_new=float(relative(proof['direct'][base_n:],product[base_n:]))
        direct_base=float(relative(proof['direct'][:base_n],product[:base_n]))
        signed=[]
        for step in cfg['check_sizes']:
            pk=sk+[step]
            def test():
                sides=[]
                for sign in (-1,1):
                    x=q+sign*step*v
                    def state():
                        local=[r.field(x) for r in readers]
                        rows=[physical_rows(r.grid,f['physical'],f['m'],f['D'],o['selected'])[0]
                              for r,f,o in zip(readers,local,obs,strict=True)]
                        extra=[independent_rows(r.grid.t,r.grid.phi,f) for r,f in zip(readers,local,strict=True)]
                        return dict(regular=True,q=x,rows=rows,normalized=extra,branches=[f['chart'] for f in local])
                    sides.append(measured(book,'r901_signed_pose_with_current_stationary_selectors',pk+[sign],state))
                if not all(s['regular'] and s['branches']==[o['branch'] for o in obs] for s in sides):
                    return dict(eligible=False,step=step,reason='irregular_or_branch_changing',sides=[s.get('error',s.get('branches')) for s in sides])
                minus,plus=[s['q'] for s in sides]
                def ctrl():
                    if oldkey is not None:
                        return book.original('r876_independent_full_angular_material_clock_secant',oldkey+[seed,step])
                    return both_controls(world,minus,plus,step)
                control=measured(book,'r901_common_active_clock_finite_difference',pk,ctrl)
                if not control['regular']:return dict(eligible=False,step=step,reason='independent_clock_failed')
                pieces=[];errors=[]
                for j,(r,o) in enumerate(zip(readers,obs,strict=True)):
                    u=measured(book,'r901_independent_real_endpoint_secants_with_new_geometry',pk+[j],
                               lambda:physical_secant(r,minus,plus,step,control,o['selected'],[s['rows'][j] for s in sides]))
                    if not u['regular']:return dict(eligible=False,step=step,reason='incomplete_seven_jet_secant',grid=j)
                    pieces.append(u['secant'])
                    for end in u['endpoint_comparisons']:
                        errors.extend([end['row_relative'],*end['physical_seven_relative'],*end['metric_relative']])
                norm=[(p-m)/(np.longdouble(2)*np.longdouble(step)) for p,m in zip(sides[1]['normalized'],sides[0]['normalized'],strict=True)]
                a=base_n;b=a+len(norm[0]);spans=(product[a:b],product[b:])
                pergrid=[float(relative(x,y)) for x,y in zip(norm,spans,strict=True)]
                original_rows=float(relative(np.concatenate(pieces),product[:base_n]))
                full=float(relative(np.concatenate([*pieces,*norm]),product))
                eligible=max(errors)<=cfg['direct_tolerance'] and max([original_rows,full,*pergrid])<=cfg['check_tolerance']
                return dict(step=step,eligible=bool(eligible),original_physical_secant=original_rows,
                            complete_augmented_secant=full,normalized_rows_per_grid=pergrid,
                            seven_jet_and_metric_endpoint_error=max(errors),source_minus=aid(minus),source_plus=aid(plus))
            signed.append(book.unit('r901_both_real_grids_symmetric_complete_model_test',pk,test))
        tests.append(dict(seed=seed,analytic=analytic,direct_every_original_row=direct_base,direct_normalized=direct_new,
                          signed=signed,verified=max(analytic,direct_base,direct_new)<=cfg['direct_tolerance'] and
                          any(s['eligible'] for s in signed)))
    if not all(t['verified'] for t in tests):return None,tests,oldkey is not None
    width=max(cfg['leaf_rows'],nc+1);roots=[]
    for start in range(0,len(residual),width):
        stop=min(start+width,len(residual))
        roots.append(book.unit('r901_full_augmented_householder_leaf',key+[start,stop],
                    lambda:np.linalg.qr(np.column_stack((J[start:stop],residual[start:stop])),mode='r')))
    level=0
    while len(roots)>1:
        nxt=[]
        for i in range(0,len(roots),2):
            if i+1==len(roots):nxt.append(roots[i]);continue
            nxt.append(book.unit('r901_merge_complete_householder_factors',key+[level,i],
                                  lambda:np.linalg.qr(np.vstack(roots[i:i+2]),mode='r')))
        roots=nxt;level+=1
    def factor():
        u,s,v=np.linalg.svd(roots[0][:,:-1],full_matrices=False)
        return dict(s=s,vt=v,rhs=u.T@roots[0][:,-1],residual=float(np.linalg.norm(residual)),
                    retained_active_column_slices=nc if oldkey is not None else 0,
                    prior_complete_closed_world_columns_reused=0,peaks=[c.peaks for c in centers])
    return book.unit('r901_entire_curvature_and_original_physical_spectrum',key,factor),tests,oldkey is not None


def iterate(book,readers,q,active,trust,cfg):
    initial=both(readers,q)
    if not all(x['regular'] for x in initial):return None,dict(reason='irregular_input',old=initial)
    M,checks,used=full_model(book,readers,q,active,cfg)
    report=dict(parent=aid(q),old=initial,checks=checks,original148_active_slices_transferred=bool(used),trials=[])
    if M is None:return None,dict(report,reason='deep_closure_augmented_physical_direction_not_verified')
    s=M['s']
    if not np.isfinite(s).all() or s[0]<=0:return None,dict(report,reason='zero_or_nonfinite_complete_spectrum')
    for ridge in cfg['relative_ridges']:
        direction=-M['vt'].T@(s*M['rhs']/(s*s+(ridge*s[0])**2))
        length=np.linalg.norm(direction)
        if not np.isfinite(length) or length==0:continue
        for scale in cfg['step_scales']:
            x=q.copy();x[active]+=scale*min(1.,trust/length)*direction
            if np.array_equal(x,q):continue
            physical=both(readers,x);verdict=old_verdict(initial,physical)
            report['trials'].append(dict(ridge=ridge,factor=scale,q=x.tolist(),actual=physical,**verdict))
            if verdict['accepted']:return x,dict(report,reason='both_complete_physical_states_accepted',accepted=aid(x))
    return None,dict(report,reason='all_deep_closure_augmented_physical_trials_exhausted')
