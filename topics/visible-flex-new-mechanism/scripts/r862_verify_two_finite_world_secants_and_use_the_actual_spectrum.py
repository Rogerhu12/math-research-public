"""Validate actual independent signed rows before applying an inherited full R862 spectrum."""
import numpy as np
from r851_native_paid_book import aid, plain
from r862_full_closed_shape_and_independent_jacobian import both, checked_model
from r862_two_real_signed_worlds_at_the_original_material_labels import clock_controls, endpoint_rows, relative


def numerical_unit(book,kind,key,fn):
    # Preserve a domain failure as an inspectable row, also on a resumed allocation.
    def wrapped():
        try:return fn()
        except (ArithmeticError,ValueError) as error:
            return dict(regular=False,exception=repr(error))
    return book.unit(kind,key,wrapped)


def signed_validation(book,readers,q,key,seed,h,product,cfg):
    ck=key+[seed];sides=[]
    for sign in (-1,1):
        sk=ck+[float(h),sign]
        fail=book.calculated('r862_failed_signed_material_and_geometry_read',sk)
        if fail is not None:return dict(eligible=False,regular=False,old_side_key=sk,error=fail.get('error'),q=aid(fail['q']))
        side=book.calculated('r862_true_signed_material_and_geometry_all_rows',sk)
        if side is None:raise FileNotFoundError('missing original signed observation')
        sides.append(side)
    if not all(x['regular'] for x in sides):
        return dict(eligible=False,regular=False,actual_sides=[s['regular'] for s in sides])
    qm,qp=(z['q'] for z in sides);w=readers[0].world
    centers=[r.observe(q) for r in readers]
    branches=[z['branch'] for z in centers]
    if any(z['field_branches']!=branches for z in sides):
        return dict(eligible=False,regular=False,actual_branches=[z['field_branches'] for z in sides],center_branches=branches)
    pairkey=ck+[float(h),aid(qm),aid(qp)]
    controls=numerical_unit(book,'r862_two_real_positive_roots_and_piecewise_speed_inverse',pairkey,
                            lambda:clock_controls(w,qm,qp,h))
    if not controls['regular']:return dict(eligible=False,regular=False,control_failure=controls)
    pos=0;images=[];parts=[];endpoint_error=0.;measured=[]
    for i,(r,obs) in enumerate(zip(readers,centers,strict=True)):
        size=len(obs['rows'])
        actual=[s['rows'][pos:pos+size] for s in sides];pos+=size
        def get_rows():
            return endpoint_rows(r,qm,qp,h,controls,obs['selected'],actual)
        unitkey=pairkey+[i]
        obj=numerical_unit(book,'r862_both_real_world_rows_and_finite_secant_at_fixed_material',unitkey,get_rows)
        if not obj['regular']:return dict(eligible=False,regular=False,grid=i,endpoint_failure=obj)
        images.append(dict(grid=i,key=unitkey,comparison=obj['endpoint_comparison']))
        parts.append(obj['secant'])
        for check in obj['endpoint_comparison']:
            endpoint_error=max(endpoint_error,check['row_relative'],*check['world_jet_relative'],*check['target_relative'])
        measured.append([relative(obj['endpoint_rows'][s],actual[s]) for s in (0,1)])
    if pos!=len(product) or any(len(s['rows'])!=pos for s in sides):raise ValueError('incomplete real physical row coverage')
    secant=np.concatenate(parts)
    gap=relative(secant,product)
    return dict(eligible=endpoint_error<=cfg['direct_tolerance'] and gap<=cfg['check_tolerance'],
                regular=True,complete_rows=len(product),endpoint_error=endpoint_error,gap=gap,
                raw_original_gap=relative((sides[1]['rows']-sides[0]['rows'])/(2*h),product),
                original_parameter_span=[aid(qm),aid(qp)],raw_row_comparison=measured,
                stable_observations=images,clock_kind='r862_two_real_positive_roots_and_piecewise_speed_inverse',
                clock_key=pairkey)


def iterate(book,readers,q,active,trust,cfg):
    old=both(readers,q)
    if not all(v['regular'] for v in old):return None,dict(reason='irregular_input',old=old)
    key=[[r.key for r in readers],aid(q),list(active)]
    donor=book.models.get(plain(key))
    if donor is None:
        spectrum,checks=checked_model(book,readers,q,active,cfg)
    else:
        spectrum=book.calculated('r862_complete_world_and_material_singular_spectrum',key)
        if spectrum is None:raise FileNotFoundError('missing complete original spectrum')
        checks=[c['literal_checks'] for c in donor['checks']]
    S=spectrum['s'];records=[]
    for original in checks:
        seed=original['seed']
        product=book.calculated('r862_independent_summed_physical_direction_and_column_product',key+[seed])
        if product is None:raise FileNotFoundError('missing retained signed model vector')
        direct=relative(product['direct'],product['product'])
        if abs(direct-original['analytic'])>1.e-12:raise ValueError('changed direct-sum discrepancy')
        zs=[]
        for h in cfg['check_sizes']:
            out=signed_validation(book,readers,q,key,seed,h,product['product'],cfg)
            zs.append(out)
        records.append(dict(seed=seed,analytic=direct,checks=zs,
                 accepted=direct<=cfg['direct_tolerance'] and any(z['eligible'] for z in zs)))
    rec=dict(parent=aid(q),old=old,complete_columns=len(active),checks=records,
             original_spectrum_reused=donor is not None,original_checks=checks,
             spectrum_max=float(S[0]),spectrum_min=float(S[-1]),trials=[])
    if not all(z['accepted'] for z in records):
        return None,dict(rec,reason='complete_physical_finite_secants_not_verified')
    if S[0]<=0:return None,dict(rec,reason='complete_derivative_zero')
    oldscore=np.asarray([v['summary']['score'] for v in old])
    oldmerit=np.asarray([v['summary']['merit'] for v in old])
    for ridge in cfg['relative_ridges']:
        d=-spectrum['vt'].T@(S*spectrum['projected_rhs']/(S*S+(ridge*S[0])**2))
        size=np.linalg.norm(d)
        if not np.isfinite(size) or size==0:continue
        for factor in cfg['step_scales']:
            x=q.copy();x[active]+=factor*min(1,trust/size)*d
            if np.array_equal(x,q):continue
            actual=both(readers,x)
            trial=dict(ridge=ridge,factor=factor,q=x.tolist(),actual=actual,accepted=False)
            rec['trials'].append(trial)
            if not all(v['regular'] for v in actual):continue
            score=np.asarray([v['summary']['score'] for v in actual])
            merit=np.asarray([v['summary']['merit'] for v in actual])
            if np.all(score<=oldscore+np.maximum(5.e-12,.025*oldscore)) and np.all(merit<oldmerit):
                trial['accepted']=True
                return x,dict(rec,reason='actual_both_closed_states_accepted',accepted=aid(x))
    return None,dict(rec,reason='all_lattice_and_physical_trials_exhausted')
