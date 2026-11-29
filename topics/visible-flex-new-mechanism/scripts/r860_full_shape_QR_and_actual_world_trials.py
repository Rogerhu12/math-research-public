"""R860 complete two-grid Jacobian, saved directional checks, Householder/SVD and true steps."""
import numpy as np
from r851_native_paid_book import aid
from r860_all_physical_gram_curvature_and_geometry_columns import rows

def true_read(reader,q):
    try:
        o=reader.observe(q)
    except (ValueError,FloatingPointError,ArithmeticError) as exc:
        return dict(regular=False,reason=repr(exc))
    return dict(regular=True,summary=o['summary'])

def physical_goal(pair,tol):
    for v in pair:
        if not v['regular']:return False
        a=v['summary']
        if not (a['all_marks_sampled'] and a['eta']<=tol and
                a['whole_infinite_end']['regular'] and max(a['score'][1:])<=2.e-12):
            return False
    return True

def both(reader,q):
    return [true_read(x,q) for x in reader]

def full_model(book,reader,q,active,config):
    key=[reader[0].key,reader[1].key,aid(q),active]
    orig=[r.observe(q) for r in reader];field=[r.field(q) for r in reader]
    b=np.concatenate([o['rows'] for o in orig]);blocks=[]
    width=config['column_width']
    for k in range(0,len(active),width):
        ids=active[k:k+width]
        def calc():
            return np.concatenate([rows(r.trial,q,o['selector'],ids,field=f)[1]
                                   for r,o,f in zip(reader,orig,field,strict=True)])
        blocks.append(book.unit('r860_complete_actual_geometry_and_design_columns',key+[ids],calc))
    J=np.concatenate(blocks,axis=1)
    diag=[]
    for seed in (173,2281):
        def vector():
            u=np.zeros(len(q));v=np.random.default_rng(seed).standard_normal(len(active))
            u[np.asarray(active)]=v/np.linalg.norm(v)
            return u
        direction=book.unit('r860_complete_direction_all_free_coordinates',key+[seed],vector)
        expected=book.unit('r860_actual_column_product_and_independent_assembled_field_derivative',key+[seed],
                           lambda:dict(product=J@direction[np.asarray(active)],direct=np.concatenate([
                               rows(r.trial,q,o['selector'],vector=direction,field=f)[1][:,0]
                               for r,o,f in zip(reader,orig,field,strict=True)])))
        gaps=[]
        for h in config['check_sizes']:
            out=[]
            for s in (-1,1):
                test=q+s*h*direction
                def evaluate():
                    try:
                        rr=[rows(r.trial,test,o['selector'],field=r.trial.read(test))[0] for r,o in zip(reader,orig,strict=True)]
                        return dict(regular=True,b=np.concatenate(rr),q=test)
                    except (ArithmeticError,ValueError,FloatingPointError) as e:
                        return dict(regular=False,error=repr(e),q=test)
                out.append(book.unit('r860_signed_full_residual_with_same_material_features',key+[seed,h,s],evaluate))
            if all(a['regular'] for a in out):
                derivative=(out[1]['b']-out[0]['b'])/(2*h)
                scale=max(1.,np.linalg.norm(expected['product']),np.linalg.norm(derivative))
                gap=float(np.linalg.norm(derivative-expected['product'])/scale)
            else:gap=None
            gaps.append(gap)
        direct=float(np.linalg.norm(expected['direct']-expected['product'])/max(1.,np.linalg.norm(expected['product'])))
        diag.append(dict(seed=seed,steps=config['check_sizes'],all_errors=gaps,analytic=direct))
    # All rows and all free columns enter the tall augmented factor. Keep each
    # true leaf, exact merge and full singular spectrum for partial continuation.
    leaf=max(config['leaf_rows'],len(active)+1)
    R=[]
    for k in range(0,len(b),leaf):
        R.append(book.unit('r860_complete_augmented_Householder_leaf',key+[k,min(k+leaf,len(b))],
                           lambda k=k:np.linalg.qr(np.column_stack((J[k:k+leaf],b[k:k+leaf])),mode='r')))
    step=0
    while len(R)>1:
        new=[]
        for j in range(0,len(R),2):
            if j+1<len(R):
                z=book.unit('r860_augmented_Householder_merge',key+[step,j],
                            lambda j=j:np.linalg.qr(np.vstack((R[j],R[j+1])),mode='r'))
            else:z=R[j]
            new.append(z)
        step+=1;R=new
    def spectral():
        u,v,vt=np.linalg.svd(R[0][:,:-1],full_matrices=False)
        return dict(s=v,vt=vt,projected_rhs=u.T@R[0][:,-1])
    model=book.unit('r860_all_actual_singular_values_and_step_coordinates',key,spectral)
    return model,diag

def iterate(book,readers,q,active,trust,config):
    old=both(readers,q)
    if not all(o['regular'] for o in old):return None,dict(reason='actual_input_not_regular',old=old)
    model,check=full_model(book,readers,q,active,config)
    sig=model['s']
    record=dict(parent=aid(q),old=old,complete_columns=len(active),checks=check,
                spectrum_min=float(sig[-1]),spectrum_max=float(sig[0]),trials=[])
    for d in check:
        passed=any(y is not None and y<=config['check_tolerance'] for y in d['all_errors'])
        if not passed or d['analytic']>config['direct_tolerance']:
            return None,dict(record,reason='actual_full_differential_verification_failed')
    if not sig[0]>0:return None,dict(record,reason='zero_complete_jacobian')
    oldscore=np.asarray([z['summary']['score'] for z in old])
    for ridge in config['relative_ridges']:
        d=-(model['vt'].T@((sig/(sig*sig+(ridge*sig[0])**2))*model['projected_rhs']))
        norm=np.linalg.norm(d)
        if not np.isfinite(norm) or norm==0:continue
        for scale in config['step_scales']:
            q1=q.copy();q1[active]+=d*(scale*min(1.,trust/norm))
            if np.array_equal(q1,q):continue
            new=both(readers,q1)
            case=dict(ridge=ridge,scale=scale,q=aid(q1),actual=new)
            record['trials'].append(case)
            if not all(z['regular'] for z in new):continue
            ns=np.asarray([z['summary']['score'] for z in new])
            previous=np.asarray([z['summary']['merit'] for z in old])
            next_m=np.asarray([z['summary']['merit'] for z in new])
            # Guard every component at both mesh resolutions, including ones
            # that have already closed. Only the test of interim progress has
            # slack; it does not change the target qualification inequalities.
            margin=np.maximum(5.e-12,.025*oldscore)
            guards=bool(np.all(ns<=oldscore+margin) and np.all(next_m<previous))
            case['passed_actual_stage_merit_and_physicals']=guards
            if guards:return q1,dict(record,reason='both_actual_fields_accepted',accepted=aid(q1))
    return None,dict(record,reason='all_actual_steps_exhausted')
