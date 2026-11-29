"""Complete R862 field derivative, independently signed observations and both closed-shell checks."""
import numpy as np
from r851_native_paid_book import aid,plain
from r862_analytic_synchronized_field_differential import Differential
from r862_complete_physical_observer_and_true_tail import physical_rows
from r860_full_shape_QR_and_actual_world_trials import true_read,physical_goal


def both(readers,q):
    return [true_read(r,q) for r in readers]


def checked_model(book,readers,q,active,cfg):
    w=readers[0].world
    keys=[r.key for r in readers];key=[keys,aid(q),list(active)]
    observed=[r.observe(q) for r in readers]
    sources=[r.field(q) for r in readers]
    branch=[a['branch'] for a in observed]
    b=np.concatenate([z['rows'] for z in observed]);engine=[None]
    def derivative(v):
        if engine[0] is None:engine[0]=Differential(w,q)
        op=engine[0];C=op.controls(v);allrows=[]
        for r,src,o in zip(readers,sources,observed,strict=True):
            change=op.observe(r.grid,v,C)
            delta=tuple(z[...,None] for z in change)
            rr,J,_=physical_rows(r.grid,src['physical'],src['m'],src['D'],o['selected'],delta)
            allrows.append(J[:,0])
        return np.concatenate(allrows)
    ids=np.array(active,dtype=int);cols=[]
    for i in active:
        v=np.zeros(len(q));v[i]=1.
        # One immutable receipt per expensive direction, also across wall-clock stops.
        # Resolve the direction before opening the next paid reduction.
        colkey=key+[int(i)]
        col=book.calculated('r862_one_complete_two_grid_actual_column',colkey)
        if col is None:
            if engine[0] is None:engine[0]=Differential(w,q)
            engine[0].controls(v)
            col=book.unit('r862_one_complete_two_grid_actual_column',colkey,lambda:derivative(v))
        cols.append(col)
    J=np.column_stack(cols);checks=[]
    for seed in cfg['check_seeds']:
        def make_v():
            u=np.zeros(len(q));g=np.random.default_rng(seed).standard_normal(len(ids));u[ids]=g/np.linalg.norm(g)
            return u
        v=book.unit('r862_true_full_coordinate_check_direction',key+[seed],make_v)
        ck=key+[seed]
        expected=book.calculated('r862_independent_summed_physical_direction_and_column_product',ck)
        if expected is None:
            if engine[0] is None:engine[0]=Differential(w,q)
            engine[0].controls(v)
            expected=book.unit('r862_independent_summed_physical_direction_and_column_product',ck,
                               lambda:dict(product=J@v[ids],direct=derivative(v)))
        product=expected['product']
        analytic=float(np.linalg.norm(product-expected['direct'])/max(1.,np.linalg.norm(product),np.linalg.norm(expected['direct'])))
        gaps=[]
        for h in cfg['check_sizes']:
            sides=[]
            for sign in (-1,1):
                x=q+sign*h*v;sidekey=ck+[float(h),sign]
                result=book.calculated('r862_failed_signed_material_and_geometry_read',sidekey)
                if result is None:
                    try:
                        result=book.calculated('r862_true_signed_material_and_geometry_all_rows',sidekey)
                    except (ValueError,ArithmeticError,FloatingPointError) as error:
                        reason=repr(error)
                        result=book.unit('r862_failed_signed_material_and_geometry_read',sidekey,
                                         lambda:dict(q=x,regular=False,error=reason))
                if result is None:
                    try:
                        seen=[r.field(x) for r in readers]
                        def evaluate():
                            rows=[physical_rows(r.grid,f['physical'],f['m'],f['D'],o['selected'])[0]
                                  for r,f,o in zip(readers,seen,observed,strict=True)]
                            return dict(regular=True,field_branches=[f['chart'] for f in seen],
                                        q=x,rows=np.concatenate(rows))
                        result=book.unit('r862_true_signed_material_and_geometry_all_rows',sidekey,evaluate)
                    except (ValueError,ArithmeticError,FloatingPointError) as e:
                        msg=repr(e)
                        result=book.unit('r862_failed_signed_material_and_geometry_read',sidekey,
                                         lambda:dict(q=x,regular=False,error=msg))
                sides.append(result)
            if all(s['regular'] and s['field_branches']==branch for s in sides):
                d=(sides[1]['rows']-sides[0]['rows'])/(2*h)
                error=float(np.linalg.norm(d-product)/max(1.,np.linalg.norm(d),np.linalg.norm(product)))
            else:error=None
            gaps.append(error)
        checks.append(dict(seed=seed,steps=cfg['check_sizes'],all_errors=gaps,analytic=analytic))
    width=max(cfg['leaf_rows'],len(ids)+1);Rs=[]
    for a in range(0,len(b),width):
        d=min(a+width,len(b));Rs.append(book.unit('r862_full_true_augmented_householder_leaf',key+[a,d],
            lambda:np.linalg.qr(np.column_stack((J[a:d],b[a:d])),mode='r')))
    generation=0
    while len(Rs)>1:
        tmp=[]
        for j in range(0,len(Rs),2):
            tmp.append(Rs[j] if j+1==len(Rs) else book.unit('r862_full_true_householder_merge',
                       key+[generation,j],lambda:np.linalg.qr(np.vstack(Rs[j:j+2]),mode='r')))
        generation+=1;Rs=tmp
    def spectral():
        U,S,V=np.linalg.svd(Rs[0][:,:-1],full_matrices=False)
        return dict(s=S,vt=V,projected_rhs=U.T@Rs[0][:,-1])
    return book.unit('r862_complete_world_and_material_singular_spectrum',key,spectral),checks


def iterate(book,readers,q,active,trust,cfg):
    old=both(readers,q)
    if not all(v['regular'] for v in old):
        return None,dict(reason='irregular_input',old=old)
    M,check=checked_model(book,readers,q,active,cfg);S=M['s']
    rec=dict(parent=aid(q),old=old,complete_columns=len(active),checks=check,
             spectrum_max=float(S[0]),spectrum_min=float(S[-1]),trials=[])
    if any(not any(g is not None and g<=cfg['check_tolerance'] for g in z['all_errors']) or
           z['analytic']>cfg['direct_tolerance'] for z in check):
        return None,dict(rec,reason='complete_real_field_differential_unverified')
    if S[0]<=0:return None,dict(rec,reason='complete_derivative_zero')
    oldscore=np.asarray([v['summary']['score'] for v in old]);oldmerit=np.asarray([v['summary']['merit'] for v in old])
    for ridge in cfg['relative_ridges']:
        d=-M['vt'].T@(S*M['projected_rhs']/(S*S+(ridge*S[0])**2))
        norm=np.linalg.norm(d)
        if not np.isfinite(norm) or norm==0:continue
        for factor in cfg['step_scales']:
            x=q.copy();x[active]+=factor*min(1.,trust/norm)*d
            if np.array_equal(x,q):continue
            obs=both(readers,x);trial=dict(ridge=ridge,factor=factor,q=x.tolist(),actual=obs,accepted=False)
            rec['trials'].append(trial)
            if not all(v['regular'] for v in obs):continue
            new=np.asarray([v['summary']['score'] for v in obs]);merit=np.asarray([v['summary']['merit'] for v in obs])
            if np.all(new<=oldscore+np.maximum(5.e-12,.025*oldscore)) and np.all(merit<oldmerit):
                trial['accepted']=True
                return x,dict(rec,reason='actual_both_closed_states_accepted',accepted=aid(x))
    return None,dict(rec,reason='all_lattice_and_physical_trials_exhausted')
